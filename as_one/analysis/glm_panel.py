"""Aggregate the frozen GLM-5.3 cross-pairing panel."""

from __future__ import annotations

import argparse
import csv
import json
import math
import random
import statistics
from collections import Counter, defaultdict
from pathlib import Path

from as_one.batch import (
    atomic_write_json,
    compatible_result,
    load_run_results,
    summarize_calls,
)

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_PANEL = (
    ROOT / "experiments/cazalets-2025/model-replications/"
    "glm-5.3-panel/panel.json"
)
DEFAULT_OUTPUT = ROOT / "experiments/cazalets-2025/analysis/glm-5.3-panel"
FREE_BASELINE = (
    ROOT / "experiments/cazalets-2025/analysis/"
    "free-choice-comparison/summary.json"
)
FIXED_BASELINE = (
    ROOT / "experiments/cazalets-2025/analysis/"
    "fixed-start-corrected-83/summary.json"
)
CORRECTED_PACKET = (
    ROOT / "experiments/cazalets-2025/human-baseline/data/derived/"
    "fixed-start-nonidentical-83.json"
)
DEEPSEEK_SELF_RUN = (
    ROOT / "experiments/cazalets-2025/model-replications/"
    "deepseek-v4.1-flash-r16-t1-reasoning-none/runs/"
    "cazalets-deepseek-v4-1-flash-r16-t1.0-89ba163a-ae0fc9a6"
)
ROUND_CAP = 16
BOOTSTRAP_REPETITIONS = 10_000
BOOTSTRAP_SEED = 20251206


def _wilson_interval(successes: int,
                     total: int,
                     z: float = 1.959963984540054) -> tuple[float, float]:
    if total <= 0:
        return float("nan"), float("nan")
    proportion = successes / total
    denominator = 1 + z * z / total
    center = (proportion + z * z / (2 * total)) / denominator
    margin = (
        z
        * math.sqrt(
            proportion * (1 - proportion) / total
            + z * z / (4 * total * total)
        )
        / denominator
    )
    return max(0.0, center - margin), min(1.0, center + margin)


def _bootstrap_difference(left: list[float],
                          right: list[float]) -> tuple[float, float, float]:
    rng = random.Random(BOOTSTRAP_SEED)
    estimates = []
    for _ in range(BOOTSTRAP_REPETITIONS):
        left_mean = statistics.fmean(
            rng.choice(left) for _ in left
        )
        right_mean = statistics.fmean(
            rng.choice(right) for _ in right
        )
        estimates.append(left_mean - right_mean)
    estimates.sort()
    low = estimates[int(0.025 * (len(estimates) - 1))]
    high = estimates[int(0.975 * (len(estimates) - 1))]
    return statistics.fmean(left) - statistics.fmean(right), low, high


def _load_json(path: Path) -> dict:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise TypeError(f"{path} must contain an object")
    return value


def _capped_rounds(result: dict) -> int:
    if result["compatible_status"] not in {"matched", "draw"}:
        return ROUND_CAP
    return min(int(result["compatible_total_rounds"]), ROUND_CAP)


def summarize_results(results: list[dict],
                      allowed_game_ids: set[str] | None = None) -> dict:
    rows = [compatible_result(result) for result in results]
    if allowed_game_ids is not None:
        rows = [row for row in rows if row["game_id"] in allowed_game_ids]
    valid = [
        row for row in rows
        if row["compatible_status"] in {"matched", "draw"}
    ]
    matches = sum(
        row["compatible_status"] == "matched" for row in rows
    )
    valid_matches = sum(
        row["compatible_status"] == "matched" for row in valid
    )
    valid_rounds = [_capped_rounds(row) for row in valid]
    all_rounds = [_capped_rounds(row) for row in rows]
    match_low, match_high = _wilson_interval(matches, len(rows))
    valid_low, valid_high = _wilson_interval(valid_matches, len(valid))
    calls = [call for row in rows for call in row.get("calls", [])]
    return {
        "units": len(rows),
        "valid_units": len(valid),
        "errors": len(rows) - len(valid),
        "matches_within_16": matches,
        "match_rate": matches / len(rows) if rows else None,
        "match_rate_ci_low": match_low,
        "match_rate_ci_high": match_high,
        "capped_mean_rounds": statistics.fmean(all_rounds) if rows else None,
        "capped_median_rounds": statistics.median(all_rounds) if rows else None,
        "round_1_matches": sum(
            row["compatible_status"] == "matched"
            and int(row["compatible_total_rounds"]) == 1
            for row in rows
        ),
        "round_1_match_rate": (
            sum(
                row["compatible_status"] == "matched"
                and int(row["compatible_total_rounds"]) == 1
                for row in rows
            ) / len(rows)
            if rows else None
        ),
        "complete_case": {
            "units": len(valid),
            "matches": valid_matches,
            "match_rate": valid_matches / len(valid) if valid else None,
            "match_rate_ci_low": valid_low,
            "match_rate_ci_high": valid_high,
            "capped_mean_rounds": (
                statistics.fmean(valid_rounds) if valid_rounds else None
            ),
            "capped_median_rounds": (
                statistics.median(valid_rounds) if valid_rounds else None
            ),
        },
        "usage": summarize_calls(calls),
        "per_player": {
            player: summarize_calls([
                call for call in calls if call.get("player") == player
            ])
            for player in ("A", "B")
        },
    }


def first_word_distribution(results: list[dict]) -> dict:
    all_words = Counter()
    seat_a = Counter()
    seat_b = Counter()
    opening_pairs = Counter()
    for result in results:
        words = result.get("initial_words")
        if not isinstance(words, list) or len(words) != 2:
            continue
        pair = tuple(str(word).strip().lower() for word in words)
        opening_pairs[" / ".join(pair)] += 1
        all_words.update(pair)
        seat_a[pair[0]] += 1
        seat_b[pair[1]] += 1

    def top(counter: Counter) -> list[dict]:
        return [
            {"word": word, "count": count}
            for word, count in sorted(
                counter.items(), key=lambda item: (-item[1], item[0]),
            )[:10]
        ]

    return {
        "openings": sum(all_words.values()),
        "distinct_words": len(all_words),
        "distinct_opening_pairs": len(opening_pairs),
        "top_words": top(all_words),
        "top_seat_a_words": top(seat_a),
        "top_seat_b_words": top(seat_b),
        "top_opening_pairs": top(opening_pairs),
    }


def _fixed_start_metadata(results: list[dict]) -> dict:
    pairs = [
        tuple(str(word).strip().lower() for word in result["starting_pair"])
        for result in results
        if isinstance(result.get("starting_pair"), list)
        and len(result["starting_pair"]) == 2
    ]
    distinct = Counter(" / ".join(pair) for pair in pairs)
    return {
        "units": len(pairs),
        "distinct_starts": len(distinct),
        "identical_start_units": sum(pair[0] == pair[1] for pair in pairs),
    }


def _human_contrast(results: list[dict], human_rounds: list[int]) -> dict:
    model_rounds = [
        _capped_rounds(compatible_result(result))
        for result in results
    ]
    mean, low, high = _bootstrap_difference(model_rounds, human_rounds)
    return {
        "mean_difference": mean,
        "ci_low": low,
        "ci_high": high,
    }


def _human_rounds() -> list[int]:
    packet = _load_json(
        ROOT / "experiments/cazalets-2025/human-baseline/data/"
        "human-first-word-pairs.json"
    )
    return [
        min(int(game["roundCount"]), ROUND_CAP)
        if game["status"] == "won"
        and int(game["roundCount"]) <= ROUND_CAP
        else ROUND_CAP
        for game in packet["pairs"]
    ]


def _baseline_context() -> dict:
    free = _load_json(FREE_BASELINE)
    fixed = _load_json(FIXED_BASELINE)
    packet = _load_json(CORRECTED_PACKET)
    corrected_ids = {game["gameId"] for game in packet["pairs"]}
    human_wins = [
        int(game["roundCount"])
        for game in packet["pairs"]
        if game["status"] == "won"
        and int(game["roundCount"]) <= ROUND_CAP
    ]
    return {
        "human": free["human"],
        "human_fixed_nonidentical": {
            "games": len(packet["pairs"]),
            "won_within_16": len(human_wins),
            "won_within_16_rate": len(human_wins) / len(packet["pairs"]),
            "mean_rounds_won": statistics.fmean(human_wins),
        },
        "free_choice": free["free_choice_arms"],
        "fixed_start_corrected_83": fixed["arms"],
        "deepseek_fixed_corrected_83": summarize_results(
            load_run_results(DEEPSEEK_SELF_RUN, None), corrected_ids,
        ),
    }


def build_panel_analysis(panel_path: Path = DEFAULT_PANEL) -> dict:
    panel = _load_json(panel_path)
    corrected_ids = {
        game["gameId"]
        for game in _load_json(CORRECTED_PACKET)["pairs"]
    }
    human_rounds = _human_rounds()
    arms = {}
    panel_calls = []
    for arm in panel["arms"]:
        run_dir = ROOT / arm["results_root"] / arm["run_id"]
        results = load_run_results(run_dir, None)
        expected = int(panel["units_per_arm"])
        if len(results) != expected:
            raise RuntimeError(
                f"{arm['arm_id']} has {len(results)} results; "
                f"expected {expected}"
            )
        panel_calls.extend(
            call for result in results for call in result.get("calls", [])
        )
        entry = {
            "arm_id": arm["arm_id"],
            "dyad": arm["dyad"],
            "initialization": arm["initialization"],
            "run_id": arm["run_id"],
            "raw_87": summarize_results(results),
        }
        if arm["initialization"] == "free_choice":
            entry["first_words"] = first_word_distribution(results)
            entry["human_contrast"] = (
                _human_contrast(results, human_rounds)
                if human_rounds else None
            )
        else:
            entry["corrected_83"] = summarize_results(
                results, corrected_ids,
            )
            entry["supplied_starts"] = _fixed_start_metadata(results)
        arms[arm["arm_id"]] = entry

    total_usage = summarize_calls(panel_calls)
    calls_by_model = defaultdict(list)
    for call in panel_calls:
        calls_by_model[str(call.get("model") or "unknown")].append(call)
    return {
        "analysis": "glm-5.3-cross-pairing-panel",
        "status": "exploratory",
        "panel": panel,
        "baselines": _baseline_context(),
        "arms": arms,
        "panel_totals": {
            "arms": len(arms),
            "units": sum(
                arm["raw_87"]["units"] for arm in arms.values()
            ),
            "matches_within_16": sum(
                arm["raw_87"]["matches_within_16"] for arm in arms.values()
            ),
            "errors": sum(arm["raw_87"]["errors"] for arm in arms.values()),
            "usage": total_usage,
            "per_model": {
                model: summarize_calls(calls)
                for model, calls in sorted(calls_by_model.items())
            },
        },
    }


def _outcome_rows(analysis: dict) -> list[dict]:
    rows = []
    for arm in analysis["arms"].values():
        raw = arm["raw_87"]
        corrected = arm.get("corrected_83")
        row = {
            "arm_id": arm["arm_id"],
            "dyad": arm["dyad"],
            "initialization": arm["initialization"],
            "raw_units": raw["units"],
            "raw_errors": raw["errors"],
            "raw_matches": raw["matches_within_16"],
            "raw_match_rate": raw["match_rate"],
            "raw_match_ci_low": raw["match_rate_ci_low"],
            "raw_match_ci_high": raw["match_rate_ci_high"],
            "raw_rounds_mean": raw["capped_mean_rounds"],
            "raw_rounds_median": raw["capped_median_rounds"],
            "round_1_matches": raw["round_1_matches"],
            "round_1_match_rate": raw["round_1_match_rate"],
            "corrected_units": "",
            "corrected_matches": "",
            "corrected_match_rate": "",
            "corrected_rounds_mean": "",
            "corrected_rounds_median": "",
            "estimated_cost_usd": raw["usage"]["estimated_cost_usd"],
        }
        if corrected is not None:
            row.update({
                "corrected_units": corrected["units"],
                "corrected_matches": corrected["matches_within_16"],
                "corrected_match_rate": corrected["match_rate"],
                "corrected_rounds_mean": corrected["capped_mean_rounds"],
                "corrected_rounds_median": corrected["capped_median_rounds"],
            })
        rows.append(row)
    return rows


def _spend_rows(analysis: dict) -> list[dict]:
    return [
        {
            "arm_id": arm["arm_id"],
            "calls": usage["calls"],
            "prompt_tokens": usage["prompt_tokens"],
            "cached_tokens": usage["cached_tokens"],
            "completion_tokens": usage["completion_tokens"],
            "reasoning_tokens": usage["reasoning_tokens"],
            "total_tokens": usage["total_tokens"],
            "estimated_cost_usd": usage["estimated_cost_usd"],
            "player_a_tokens": arm["raw_87"]["per_player"]["A"]["total_tokens"],
            "player_a_cost_usd": (
                arm["raw_87"]["per_player"]["A"]["estimated_cost_usd"]
            ),
            "player_b_tokens": arm["raw_87"]["per_player"]["B"]["total_tokens"],
            "player_b_cost_usd": (
                arm["raw_87"]["per_player"]["B"]["estimated_cost_usd"]
            ),
        }
        for arm in analysis["arms"].values()
        for usage in [arm["raw_87"]["usage"]]
    ]


def _write_csv(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as target:
        writer = csv.DictWriter(
            target, fieldnames=list(rows[0]), lineterminator="\n",
        )
        writer.writeheader()
        writer.writerows(rows)


def _outcome_table(analysis: dict) -> list[str]:
    lines = [
        "## Panel outcomes",
        "",
        (
            "Rates and timing use all 261 units per arm; errors are "
            "censored at 16 rounds. Complete-case rates are in `summary.json`."
        ),
        "",
        (
            "| Arm | Units | Errors | Matches | Match rate "
            "(95% Wilson) | Capped mean | Median | Round-1 |"
        ),
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for arm in analysis["arms"].values():
        raw = arm["raw_87"]
        lines.append(
            f"| {arm['arm_id']} | {raw['units']} | {raw['errors']} | "
            f"{raw['matches_within_16']} | {raw['match_rate']:.1%} "
            f"({raw['match_rate_ci_low']:.1%}, "
            f"{raw['match_rate_ci_high']:.1%}) | "
            f"{raw['capped_mean_rounds']:.2f} | "
            f"{raw['capped_median_rounds']:.1f} | "
            f"{raw['round_1_matches']} "
            f"({raw['round_1_match_rate']:.1%}) |"
        )
    return lines


def _corrected_table(analysis: dict) -> list[str]:
    lines = [
        "## Corrected fixed-start context",
        "",
        (
            "These rows exclude the four identical supplied starts and "
            "retain 83 games per repetition (249 units per arm)."
        ),
        "",
        "| Arm | Units | Matches | Match rate | Mean rounds | Median |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for arm in analysis["arms"].values():
        corrected = arm.get("corrected_83")
        if corrected is None:
            continue
        lines.append(
            f"| {arm['arm_id']} | {corrected['units']} | "
            f"{corrected['matches_within_16']} | "
            f"{corrected['match_rate']:.1%} | "
            f"{corrected['capped_mean_rounds']:.2f} | "
            f"{corrected['capped_median_rounds']:.1f} |"
        )
    return lines


def _baseline_table(analysis: dict) -> list[str]:
    context = analysis["baselines"]
    human = context["human"]
    human_fixed = context["human_fixed_nonidentical"]
    free = context["free_choice"]
    fixed = context["fixed_start_corrected_83"]
    deepseek_fixed = context["deepseek_fixed_corrected_83"]
    lines = [
        "## Existing baselines",
        "",
        "| Population | Units | Match rate | Rounds summary |",
        "|---|---:|---:|---:|",
        (
            f"| Human free choice | {human['games']} | "
            f"{human['match_rate']:.1%} | "
            f"{human['capped_mean_rounds']:.2f} |"
        ),
        (
            f"| Sol / Sol free choice | {free['sol_self']['valid_units']} | "
            f"{free['sol_self']['match_rate']:.1%} | "
            f"{free['sol_self']['capped_mean_rounds']:.2f} |"
        ),
        (
            f"| DeepSeek / DeepSeek free choice | "
            f"{free['deepseek_self']['valid_units']} | "
            f"{free['deepseek_self']['match_rate']:.1%} | "
            f"{free['deepseek_self']['capped_mean_rounds']:.2f} |"
        ),
        (
            f"| Sol / DeepSeek free choice | "
            f"{free['sol_deepseek']['valid_units']} | "
            f"{free['sol_deepseek']['match_rate']:.1%} | "
            f"{free['sol_deepseek']['capped_mean_rounds']:.2f} |"
        ),
        (
            f"| DeepSeek / Sol free choice | "
            f"{free['deepseek_sol']['valid_units']} | "
            f"{free['deepseek_sol']['match_rate']:.1%} | "
            f"{free['deepseek_sol']['capped_mean_rounds']:.2f} |"
        ),
        (
            f"| Sol / Sol corrected fixed start | "
            f"{fixed['sol_self']['units']} | "
            f"{fixed['sol_self']['compatible_matches'] / fixed['sol_self']['units']:.1%} | "
            f"{fixed['sol_self']['compatible_mean_rounds']:.2f} |"
        ),
        (
            f"| DeepSeek / DeepSeek corrected fixed start | "
            f"{deepseek_fixed['units']} | "
            f"{deepseek_fixed['match_rate']:.1%} | "
            f"{deepseek_fixed['capped_mean_rounds']:.2f} |"
        ),
        (
            f"| Sol / DeepSeek corrected fixed start | "
            f"{fixed['sol_a_mixed']['units']} | "
            f"{fixed['sol_a_mixed']['compatible_matches'] / fixed['sol_a_mixed']['units']:.1%} | "
            f"{fixed['sol_a_mixed']['compatible_mean_rounds']:.2f} |"
        ),
        (
            f"| DeepSeek / Sol corrected fixed start | "
            f"{fixed['deepseek_a_mixed']['units']} | "
            f"{fixed['deepseek_a_mixed']['compatible_matches'] / fixed['deepseek_a_mixed']['units']:.1%} | "
            f"{fixed['deepseek_a_mixed']['compatible_mean_rounds']:.2f} |"
        ),
        (
            f"| Human fixed start | {human_fixed['games']} | "
            f"{human_fixed['won_within_16_rate']:.1%} | "
            f"{human_fixed['mean_rounds_won']:.2f} among wins |"
        ),
    ]
    return lines


def _contrast_table(analysis: dict) -> list[str]:
    lines = [
        "## Free-choice timing versus human",
        "",
        (
            "Positive differences mean more capped rounds than the human "
            "baseline. Intervals are fixed-seed percentile bootstrap "
            "intervals and remain exploratory."
        ),
        "",
        "| Arm | Difference | 95% bootstrap CI |",
        "|---|---:|---:|",
    ]
    for arm in analysis["arms"].values():
        contrast = arm.get("human_contrast")
        if contrast is None:
            continue
        lines.append(
            f"| {arm['arm_id']} | {contrast['mean_difference']:.2f} | "
            f"[{contrast['ci_low']:.2f}, {contrast['ci_high']:.2f}] |"
        )
    return lines


def _first_word_table(analysis: dict) -> list[str]:
    lines = [
        "## Free-choice first words",
        "",
        (
            "Counts pool both seats across 261 games. The pair and "
            "seat-specific distributions are in `summary.json`."
        ),
        "",
        "| Arm | Distinct words | Distinct pairs | Most common words |",
        "|---|---:|---:|---|",
    ]
    for arm in analysis["arms"].values():
        distribution = arm.get("first_words")
        if distribution is None:
            continue
        common = ", ".join(
            f"{row['word']} ({row['count']})"
            for row in distribution["top_words"][:5]
        )
        lines.append(
            f"| {arm['arm_id']} | {distribution['distinct_words']} | "
            f"{distribution['distinct_opening_pairs']} | {common} |"
        )
    return lines


def _spend_table(analysis: dict) -> list[str]:
    totals = analysis["panel_totals"]
    usage = totals["usage"]
    lines = [
        "## Token spend",
        "",
        (
            f"The panel made **{usage['calls']:,} calls**, used "
            f"**{usage['total_tokens']:,} tokens**, and cost "
            f"**${usage['estimated_cost_usd']:.6f}**."
        ),
        "",
        (
            "| Arm | Calls | Prompt | Cached | Completion | Tokens | Cost |"
        ),
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for arm in analysis["arms"].values():
        arm_usage = arm["raw_87"]["usage"]
        lines.append(
            f"| {arm['arm_id']} | {arm_usage['calls']} | "
            f"{arm_usage['prompt_tokens']:,} | "
            f"{arm_usage['cached_tokens']:,} | "
            f"{arm_usage['completion_tokens']:,} | "
            f"{arm_usage['total_tokens']:,} | "
            f"${arm_usage['estimated_cost_usd']:.6f} |"
        )
    lines.extend([
        "",
        "## Spend by model",
        "",
        "| Model | Calls | Prompt | Cached | Completion | Tokens | Cost |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ])
    for model, model_usage in totals["per_model"].items():
        lines.append(
            f"| {model} | {model_usage['calls']} | "
            f"{model_usage['prompt_tokens']:,} | "
            f"{model_usage['cached_tokens']:,} | "
            f"{model_usage['completion_tokens']:,} | "
            f"{model_usage['total_tokens']:,} | "
            f"${model_usage['estimated_cost_usd']:.6f} |"
        )
    return lines


def _exceptions(analysis: dict) -> list[str]:
    failed = [
        arm for arm in analysis["arms"].values()
        if arm["raw_87"]["errors"]
    ]
    lines = ["## Preserved exceptions", ""]
    if not failed:
        lines.append("- No error records were present.")
    for arm in failed:
        lines.append(
            f"- `{arm['arm_id']}` has {arm['raw_87']['errors']} preserved "
            "error record; it remains a strict-gate failure and is censored "
            "at 16 rounds in the all-unit estimate."
        )
    lines.extend([
        "",
        "## Limits",
        "",
        (
            "- This panel is exploratory and was not a preregistered "
            "confirmatory comparison."
        ),
        "- Free choice and fixed start answer different protocol questions.",
        (
            "- The historical human interface and source population differ "
            "from the LLM harness."
        ),
        (
            "- Three repetitions estimate stochasticity but are not "
            "independent source pairs."
        ),
        "",
    ])
    return lines


def _report(analysis: dict) -> str:
    return "\n".join([
        "# GLM-5.3 As One Panel",
        "",
        (
            "Status: exploratory. This report is not evidence of general "
            "LLM superiority or a universal model ranking."
        ),
        "",
        (
            "Ten arms cover five GLM-containing dyads under free choice and "
            "fixed start. Each arm contains 87 units times three repetitions. "
            "The source cap is 16 total rounds including starting words."
        ),
        "",
        *_outcome_table(analysis),
        "",
        *_corrected_table(analysis),
        "",
        *_baseline_table(analysis),
        "",
        *_contrast_table(analysis),
        "",
        *_first_word_table(analysis),
        "",
        *_spend_table(analysis),
        "",
        *_exceptions(analysis),
    ])


def write_panel_report(
    output_dir: Path = DEFAULT_OUTPUT,
    panel_path: Path = DEFAULT_PANEL,
) -> list[Path]:
    analysis = build_panel_analysis(panel_path)
    output_dir.mkdir(parents=True, exist_ok=True)
    summary_path = output_dir / "summary.json"
    arms_path = output_dir / "arms.csv"
    spend_path = output_dir / "token_spend.csv"
    report_path = output_dir / "report.md"
    atomic_write_json(summary_path, analysis)
    _write_csv(arms_path, _outcome_rows(analysis))
    _write_csv(spend_path, _spend_rows(analysis))
    report_path.write_text(_report(analysis), encoding="utf-8")
    return [report_path, arms_path, spend_path, summary_path]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--panel", default=str(DEFAULT_PANEL))
    parser.add_argument("--output-dir", default=str(DEFAULT_OUTPUT))
    return parser


def main() -> int:
    args = build_parser().parse_args()
    for path in write_panel_report(Path(args.output_dir), Path(args.panel)):
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
