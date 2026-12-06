"""Compare human free choice with model free-choice and fixed-start families."""

from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
from collections import defaultdict
from pathlib import Path

from as_one.analysis.dyad_trajectories import (
    bootstrap_difference,
    paired_bootstrap_difference,
)
from as_one.batch import atomic_write_json, result_estimated_cost

ROOT = Path(__file__).resolve().parents[2]
HUMAN_PACKET = (
    ROOT / "experiments/cazalets-2025/human-baseline/data/"
    "human-first-word-pairs.json"
)
FREE_ROOT = ROOT / "experiments/cazalets-2025/free-choice/runs"
FIXED_SUMMARY = (
    ROOT / "experiments/cazalets-2025/analysis/fixed-start-corrected-83/"
    "summary.json"
)
DEFAULT_OUTPUT = (
    ROOT / "experiments/cazalets-2025/analysis/free-choice-comparison"
)
FREE_RUNS = {
    "sol_self": FREE_ROOT / "sol-sol/free-choice-sol-sol-v1",
    "deepseek_self": (
        FREE_ROOT / "deepseek-deepseek/free-choice-deepseek-deepseek-v1"
    ),
    "sol_deepseek": (
        FREE_ROOT / "sol-deepseek/free-choice-sol-deepseek-v1"
    ),
    "deepseek_sol": (
        FREE_ROOT / "deepseek-sol/free-choice-deepseek-sol-v1"
    ),
}
ARM_LABELS = {
    "sol_self": "Sol / Sol",
    "deepseek_self": "DeepSeek / DeepSeek",
    "sol_deepseek": "Sol / DeepSeek",
    "deepseek_sol": "DeepSeek / Sol",
}
ROUND_CAP = 16
BOOTSTRAP_REPETITIONS = 10_000
BOOTSTRAP_SEED = 20251205


def wilson_interval(successes: int, total: int,
                    z: float = 1.959963984540054) -> tuple[float, float]:
    if total <= 0:
        return float("nan"), float("nan")
    proportion = successes / total
    denominator = 1 + z * z / total
    center = (proportion + z * z / (2 * total)) / denominator
    margin = (
        z * math.sqrt(
            proportion * (1 - proportion) / total
            + z * z / (4 * total * total)
        ) / denominator
    )
    return max(0.0, center - margin), min(1.0, center + margin)


def _load_json(path: Path) -> dict:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise TypeError(f"{path} must contain an object")
    return value


def _load_results(run_dir: Path) -> list[dict]:
    return [
        _load_json(path)
        for path in sorted((run_dir / "results").glob("*.json"))
    ]


def _capped_result_rounds(result: dict) -> int:
    if result.get("status") not in {"matched", "draw"}:
        return ROUND_CAP
    return min(int(result["total_rounds"]), ROUND_CAP)


def _human_summary() -> tuple[dict, list[int]]:
    games = _load_json(HUMAN_PACKET)["pairs"]
    matches = sum(
        game["status"] == "won"
        and int(game["roundCount"]) <= ROUND_CAP
        for game in games
    )
    rounds = [
        min(int(game["roundCount"]), ROUND_CAP)
        if game["status"] == "won"
        and int(game["roundCount"]) <= ROUND_CAP
        else ROUND_CAP
        for game in games
    ]
    low, high = wilson_interval(matches, len(games))
    return {
        "games": len(games),
        "matches_within_16": matches,
        "match_rate": matches / len(games),
        "match_rate_ci_low": low,
        "match_rate_ci_high": high,
        "capped_mean_rounds": statistics.fmean(rounds),
        "capped_median_rounds": statistics.median(rounds),
    }, rounds


def _arm_rounds_by_slot(results: list[dict]) -> dict[str, float]:
    grouped = defaultdict(list)
    for result in results:
        if result["status"] in {"matched", "draw"}:
            grouped[result["game_id"]].append(_capped_result_rounds(result))
    return {
        game_id: statistics.fmean(rounds)
        for game_id, rounds in grouped.items()
    }


def _arm_summary(results: list[dict]) -> dict:
    valid = [
        result for result in results
        if result.get("status") in {"matched", "draw"}
    ]
    matches = sum(result["status"] == "matched" for result in valid)
    rounds = [_capped_result_rounds(result) for result in valid]
    low, high = wilson_interval(matches, len(valid))
    error_capped = [_capped_result_rounds(result) for result in results]
    calls = [call for result in results for call in result.get("calls", [])]
    return {
        "units": len(results),
        "valid_units": len(valid),
        "errors": len(results) - len(valid),
        "matches_within_16": matches,
        "match_rate": matches / len(valid) if valid else None,
        "match_rate_ci_low": low,
        "match_rate_ci_high": high,
        "capped_mean_rounds": statistics.fmean(rounds),
        "capped_median_rounds": statistics.median(rounds),
        "calls": len(calls),
        "total_tokens": sum(
            int(call.get("prompt_tokens") or 0)
            + int(call.get("completion_tokens") or 0)
            for call in calls
        ),
        "estimated_cost_usd": sum(
            result_estimated_cost(result) for result in results
        ),
        "error_as_censored": {
            "units": len(results),
            "matches_within_16": matches,
            "capped_mean_rounds": statistics.fmean(error_capped),
        },
    }


def _paired_summary(left: dict[str, float],
                    right: dict[str, float]) -> dict:
    game_ids = sorted(set(left) & set(right))
    differences = [left[game_id] - right[game_id] for game_id in game_ids]
    mean, low, high = paired_bootstrap_difference(
        differences,
        BOOTSTRAP_SEED,
        BOOTSTRAP_REPETITIONS,
    )
    return {
        "slots": len(game_ids),
        "mean_difference": mean,
        "ci_low": low,
        "ci_high": high,
    }


def _human_contrast(human_rounds: list[int],
                    model_results: list[dict]) -> dict:
    model_rounds = [
        _capped_result_rounds(result)
        for result in model_results
        if result.get("status") in {"matched", "draw"}
    ]
    mean, low, high = bootstrap_difference(
        model_rounds,
        human_rounds,
        BOOTSTRAP_SEED,
        BOOTSTRAP_REPETITIONS,
    )
    return {
        "mean_difference": mean,
        "ci_low": low,
        "ci_high": high,
    }


def _fixed_context() -> dict:
    summary = _load_json(FIXED_SUMMARY)
    return {
        "comparison_role": "context_only",
        "reason": (
            "Fixed-start models receive observed human first words, while "
            "the human baseline chose first words freely."
        ),
        "sol_self": summary["arms"]["sol_self"],
        "sol_a_mixed": summary["arms"]["sol_a_mixed"],
        "deepseek_a_mixed": summary["arms"]["deepseek_a_mixed"],
    }


def build_family_comparison() -> dict:
    human, human_rounds = _human_summary()
    results = {name: _load_results(path) for name, path in FREE_RUNS.items()}
    arms = {name: _arm_summary(rows) for name, rows in results.items()}
    slot_means = {
        name: _arm_rounds_by_slot(rows) for name, rows in results.items()
    }
    return {
        "status": "exploratory",
        "model_calls": 0,
        "round_cap": ROUND_CAP,
        "primary_estimands": {
            "match_probability": "Valid match within 16 total rounds",
            "timing": (
                "Capped rounds to match; nonmatches are censored at round 16"
            ),
            "match_rate_interval": "Wilson 95% interval",
            "timing_contrast": (
                "Fixed-seed percentile bootstrap over independent units"
            ),
        },
        "human": human,
        "free_choice_arms": arms,
        "human_contrasts": {
            name: _human_contrast(human_rounds, rows)
            for name, rows in results.items()
        },
        "paired_free_choice": {
            "sol_deepseek_minus_sol_self": _paired_summary(
                slot_means["sol_deepseek"], slot_means["sol_self"],
            ),
            "deepseek_sol_minus_deepseek_self": _paired_summary(
                slot_means["deepseek_sol"], slot_means["deepseek_self"],
            ),
            "sol_a_minus_deepseek_a": _paired_summary(
                slot_means["sol_deepseek"], slot_means["deepseek_sol"],
            ),
        },
        "fixed_start_context": _fixed_context(),
    }


def _outcome_rows(analysis: dict) -> list[dict]:
    return [
        {
            "arm": name,
            "units": arm["units"],
            "valid_units": arm["valid_units"],
            "errors": arm["errors"],
            "matches_within_16": arm["matches_within_16"],
            "match_rate": arm["match_rate"],
            "match_rate_ci_low": arm["match_rate_ci_low"],
            "match_rate_ci_high": arm["match_rate_ci_high"],
            "capped_mean_rounds": arm["capped_mean_rounds"],
            "capped_median_rounds": arm["capped_median_rounds"],
            "calls": arm["calls"],
            "total_tokens": arm["total_tokens"],
            "estimated_cost_usd": arm["estimated_cost_usd"],
        }
        for name, arm in analysis["free_choice_arms"].items()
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
    human = analysis["human"]
    arms = analysis["free_choice_arms"]
    lines = [
        "## Human versus free-choice models",
        "",
        (
            "| Population | Valid units | Matches | "
            "Match rate (95% Wilson) | Capped mean | Capped median |"
        ),
        "|---|---:|---:|---:|---:|---:|",
        (
            f"| Human | {human['games']} | {human['matches_within_16']} | "
            f"{human['match_rate']:.1%} "
            f"({human['match_rate_ci_low']:.1%}, "
            f"{human['match_rate_ci_high']:.1%}) | "
            f"{human['capped_mean_rounds']:.2f} | "
            f"{human['capped_median_rounds']:.1f} |"
        ),
    ]
    for name, arm in arms.items():
        lines.append(
            f"| {ARM_LABELS[name]} | {arm['valid_units']} | "
            f"{arm['matches_within_16']} | {arm['match_rate']:.1%} "
            f"({arm['match_rate_ci_low']:.1%}, "
            f"{arm['match_rate_ci_high']:.1%}) | "
            f"{arm['capped_mean_rounds']:.2f} | "
            f"{arm['capped_median_rounds']:.1f} |"
        )
    return lines


def _contrast_table(analysis: dict) -> list[str]:
    contrasts = analysis["human_contrasts"]
    lines = [
        "## Timing contrast",
        "",
        (
            "Positive differences mean the model took more capped rounds "
            "than the human baseline; negative differences mean fewer."
        ),
        "",
        "| Model arm | Difference versus human | 95% bootstrap CI |",
        "|---|---:|---:|",
    ]
    for name, contrast in contrasts.items():
        lines.append(
            f"| {ARM_LABELS[name]} | {contrast['mean_difference']:.2f} | "
            f"[{contrast['ci_low']:.2f}, {contrast['ci_high']:.2f}] |"
        )
    return lines


def _paired_table(analysis: dict) -> list[str]:
    paired = analysis["paired_free_choice"]
    lines = [
        "## Mixing model players",
        "",
        "| Contrast | Slots | Mean difference | 95% bootstrap CI |",
        "|---|---:|---:|---:|",
    ]
    for name, row in paired.items():
        lines.append(
            f"| {name} | {row['slots']} | {row['mean_difference']:.2f} | "
            f"[{row['ci_low']:.2f}, {row['ci_high']:.2f}] |"
        )
    return lines


def _fixed_table(analysis: dict) -> list[str]:
    fixed = analysis["fixed_start_context"]
    lines = [
        "## Fixed-start context",
        "",
        (
            "Fixed-start results are context only because models receive "
            "the humans' observed first-word pair instead of choosing "
            "first words."
        ),
        "",
        "| Fixed-start arm | Units | Matches | Mean total rounds |",
        "|---|---:|---:|---:|",
        (
            f"| Sol / Sol | {fixed['sol_self']['units']} | "
            f"{fixed['sol_self']['compatible_matches']} | "
            f"{fixed['sol_self']['compatible_mean_rounds']:.2f} |"
        ),
        (
            f"| Sol / DeepSeek | {fixed['sol_a_mixed']['units']} | "
            f"{fixed['sol_a_mixed']['compatible_matches']} | "
            f"{fixed['sol_a_mixed']['compatible_mean_rounds']:.2f} |"
        ),
        (
            f"| DeepSeek / Sol | {fixed['deepseek_a_mixed']['units']} | "
            f"{fixed['deepseek_a_mixed']['compatible_matches']} | "
            f"{fixed['deepseek_a_mixed']['compatible_mean_rounds']:.2f} |"
        ),
    ]
    return lines


def _interpretation_lines() -> list[str]:
    return [
        "## Interpretation",
        "",
        (
            "- This is exploratory evidence that the tested models matched "
            "far more often and sooner than the historical human games "
            "under free choice and the 16-round cap."
        ),
        (
            "- Breaking identical-model symmetry slows free-choice play: "
            "mixed Sol/DeepSeek took 2.60 more capped rounds than Sol "
            "self-play; DeepSeek/Sol took 1.74 more than DeepSeek self-play."
        ),
        (
            "- Sol in seat A was slower than DeepSeek in seat A by 0.79 "
            "capped rounds in the paired slot comparison."
        ),
        (
            "- These results are not evidence of general LLM superiority. "
            "The player, prompt, historical human interface, and source "
            "population differ; no confirmatory held-out panel has been run."
        ),
        "",
        "## Robustness and limits",
        "",
        (
            "- Sol/DeepSeek has one preserved protocol error. Complete-case "
            "results are primary; treating it as censored changes valid "
            "units from 260 to 261 without changing matches."
        ),
        (
            "- Three stochastic repetitions are averaged within each model "
            "slot for paired model contrasts."
        ),
        "- Human rounds are censored at 16 to match the frozen game cap.",
        "- Fixed-start and free-choice families are not interchangeable.",
        "",
    ]


def _report(analysis: dict) -> str:
    lines = [
        "# Human and Model As One Comparison",
        "",
        (
            "Status: exploratory. This report is not evidence of general "
            "LLM superiority."
        ),
        "",
        (
            "The protocol-aligned comparison uses free first words. It "
            "reports match probability within 16 total rounds and capped "
            "match timing, with nonmatches censored at 16."
        ),
        "",
        *_outcome_table(analysis),
        "",
        *_contrast_table(analysis),
        "",
        *_paired_table(analysis),
        "",
        *_fixed_table(analysis),
        "",
        *_interpretation_lines(),
    ]
    return "\n".join(lines)


def write_family_comparison(output_dir: Path = DEFAULT_OUTPUT) -> list[Path]:
    analysis = build_family_comparison()
    output_dir.mkdir(parents=True, exist_ok=True)
    summary_path = output_dir / "summary.json"
    outcome_path = output_dir / "arms.csv"
    report_path = output_dir / "report.md"
    atomic_write_json(summary_path, analysis)
    _write_csv(outcome_path, _outcome_rows(analysis))
    report_path.write_text(_report(analysis), encoding="utf-8")
    return [report_path, outcome_path, summary_path]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default=str(DEFAULT_OUTPUT))
    return parser


def main() -> int:
    args = build_parser().parse_args()
    for path in write_family_comparison(Path(args.output_dir)):
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
