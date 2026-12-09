"""Derive the nonidentical fixed-start sample and correct archived reports."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import statistics
import tempfile
from collections import defaultdict
from pathlib import Path

from as_one.batch import (
    atomic_write_json,
    compatible_result,
    sha256_file,
    summarize_calls,
)

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_PACKET = (
    ROOT / "experiments/cazalets-2025/human-baseline/data/"
    "human-first-word-pairs.json"
)
DEFAULT_DERIVED = (
    ROOT / "experiments/cazalets-2025/human-baseline/data/derived/"
    "fixed-start-nonidentical-83.json"
)
DEFAULT_DERIVED_MANIFEST = (
    ROOT / "experiments/cazalets-2025/human-baseline/data/derived/"
    "fixed-start-nonidentical-83.manifest.json"
)
SOL_RUN = (
    ROOT / "experiments/cazalets-2025/model-replications/"
    "gpt-6.2-sol-r16-reasoning-low/runs/"
    "cazalets-gpt-6-2-sol-r16-89ba163a-dc2fb485"
)
SOL_A_RUN = (
    ROOT / "experiments/cazalets-2025/model-replications/"
    "gpt-6.2-sol-vs-deepseek-v4.1-flash/runs/"
    "cazalets-gpt-6-2-sol-vs-deepseek-v4-1-flash-r16-"
    "89ba163a-a5a28921"
)
DEEPSEEK_A_RUN = (
    ROOT / "experiments/cazalets-2025/model-replications/"
    "gpt-6.2-sol-vs-deepseek-v4.1-flash/runs/"
    "cazalets-deepseek-v4-1-flash-vs-gpt-6-2-sol-r16-"
    "89ba163a-49b8b52b"
)
TOPUP_SOL_A_RUN = (
    ROOT / "experiments/cazalets-2025/model-replications/"
    "gpt-6.2-sol-vs-deepseek-v4.1-flash/runs/"
    "cazalets-gpt-6-2-sol-vs-deepseek-v4-1-flash-r16-"
    "ddb6307b-4d1df4c8"
)
TOPUP_DEEPSEEK_A_RUN = (
    ROOT / "experiments/cazalets-2025/model-replications/"
    "gpt-6.2-sol-vs-deepseek-v4.1-flash/runs/"
    "cazalets-deepseek-v4-1-flash-vs-gpt-6-2-sol-r16-"
    "ddb6307b-a94c8ecd"
)
SOL_A_RUNS = (SOL_A_RUN, TOPUP_SOL_A_RUN)
DEEPSEEK_A_RUNS = (DEEPSEEK_A_RUN, TOPUP_DEEPSEEK_A_RUN)
DEFAULT_OUTPUT = (
    ROOT / "experiments/cazalets-2025/analysis/fixed-start-corrected-83"
)
BOOTSTRAP_REPETITIONS = 10_000
BOOTSTRAP_SEED = 22


def _display_path(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(ROOT))
    except ValueError:
        return str(path.resolve())


def _json_bytes(value: dict) -> bytes:
    return (json.dumps(value, indent=2, sort_keys=True) + "\n").encode()


def _atomic_write_bytes(path: Path, value: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(dir=path.parent, suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as target:
            target.write(value)
        os.replace(temporary, path)
    except BaseException:
        try:
            os.unlink(temporary)
        except OSError:
            pass
        raise


def _normalized_pair(game: dict) -> tuple[str, str]:
    return (
        game["player1_first"].strip().lower(),
        game["player2_first"].strip().lower(),
    )


def build_corrected_packet(
    source_path: Path = DEFAULT_PACKET,
) -> tuple[dict, dict]:
    source_bytes = source_path.read_bytes()
    source = json.loads(source_bytes)
    excluded = [
        {
            "game_id": game["gameId"],
            "starting_pair": "|".join(_normalized_pair(game)),
            "source_status": game["status"],
            "source_round_count": game["roundCount"],
        }
        for game in source["pairs"]
        if _normalized_pair(game)[0] == _normalized_pair(game)[1]
    ]
    if len(excluded) != 4:
        raise RuntimeError(
            f"Expected 4 identical starts, found {len(excluded)}"
        )
    pairs = [
        game for game in source["pairs"]
        if _normalized_pair(game)[0] != _normalized_pair(game)[1]
    ]
    derived = {
        **source,
        "note": (
            f"{source['note']} Derived for fixed-start comparisons by "
            "excluding identical observed starts."
        ),
        "n_games": len(pairs),
        "n_matched": sum(game["status"] == "won" for game in pairs),
        "pairs": pairs,
    }
    derived_bytes = _json_bytes(derived)
    manifest = {
        "schema_version": 1,
        "source_path": _display_path(source_path),
        "source_sha256": hashlib.sha256(source_bytes).hexdigest(),
        "derived_path": _display_path(DEFAULT_DERIVED),
        "derived_sha256": hashlib.sha256(derived_bytes).hexdigest(),
        "source_games": len(source["pairs"]),
        "derived_games": len(pairs),
        "excluded_games": len(excluded),
        "selection_rule": (
            "Exclude fixed starts whose normalized first words are equal; "
            "preserve all other source records and order."
        ),
        "excluded_identical_starts": excluded,
        "round_convention": (
            "Source roundCount includes the starting words."
        ),
    }
    return derived, manifest


def write_corrected_packet(
    output: Path = DEFAULT_DERIVED,
    manifest_path: Path = DEFAULT_DERIVED_MANIFEST,
) -> dict:
    derived, manifest = build_corrected_packet()
    derived_bytes = _json_bytes(derived)
    if hashlib.sha256(derived_bytes).hexdigest() != manifest["derived_sha256"]:
        raise RuntimeError("Derived packet serialization changed")
    manifest["derived_path"] = _display_path(output)
    _atomic_write_bytes(output, derived_bytes)
    atomic_write_json(manifest_path, manifest)
    return manifest


def _load_json(path: Path) -> dict:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise TypeError(f"{path} must contain an object")
    return value


def _load_arm(
    run_dirs: tuple[Path, ...],
    allowed_ids: set[str],
) -> tuple[list[dict], list[dict]]:
    all_rows = []
    rows = []
    seen: set[tuple[str, int]] = set()
    for run_dir in run_dirs:
        for path in sorted((run_dir / "results").glob("*.json")):
            raw = _load_json(path)
            projected = compatible_result(raw)
            key = (projected["game_id"], int(raw.get("repetition") or 1))
            if key in seen:
                raise ValueError(
                    f"Duplicate game/repetition across run shards: {key}"
                )
            seen.add(key)
            all_rows.append(raw)
            if projected["game_id"] in allowed_ids:
                rows.append(projected)
    return all_rows, rows


def _arm_summary(all_rows: list[dict], rows: list[dict]) -> dict:
    calls = [call for row in rows for call in row.get("calls", [])]
    rounds = [row["compatible_total_rounds"] for row in rows]
    return {
        "games": len({row["game_id"] for row in rows}),
        "units": len(rows),
        "raw_full_panel_units": len(all_rows),
        "raw_full_panel_matches": sum(
            row.get("status") == "matched" for row in all_rows
        ),
        "raw_full_panel_draws": sum(
            row.get("status") == "draw" for row in all_rows
        ),
        "compatible_matches": sum(
            row["compatible_status"] == "matched" for row in rows
        ),
        "compatible_draws": sum(
            row["compatible_status"] == "draw" for row in rows
        ),
        "raw_mean_played_rounds": statistics.fmean(
            row["played_rounds"] for row in rows
        ),
        "compatible_mean_rounds": statistics.fmean(rounds),
        "compatible_median_rounds": statistics.median(rounds),
        "usage": summarize_calls(calls),
    }


def _game_means(rows: list[dict]) -> dict[str, float]:
    grouped = defaultdict(list)
    for row in rows:
        grouped[row["game_id"]].append(row["compatible_total_rounds"])
    return {
        game_id: statistics.fmean(values)
        for game_id, values in grouped.items()
    }


def _bootstrap_interval(values: list[float]) -> tuple[float, float]:
    import numpy as np  # noqa: PLC0415 - optional analysis dependency

    rng = np.random.default_rng(BOOTSTRAP_SEED)
    boot = np.array([
        np.mean(rng.choice(values, size=len(values), replace=True))
        for _ in range(BOOTSTRAP_REPETITIONS)
    ])
    low, high = np.quantile(boot, [0.025, 0.975])
    return float(low), float(high)


def _paired_summary(rows: list[dict], game_ids: list[str]) -> dict:
    low, high = _bootstrap_interval(rows)
    tolerance = 1e-9
    return {
        "pairs": len(game_ids),
        "mean_difference": statistics.fmean(rows),
        "ci_low": low,
        "ci_high": high,
        "bootstrap_repetitions": BOOTSTRAP_REPETITIONS,
        "bootstrap_seed": BOOTSTRAP_SEED,
        "direction": {
            "slower": sum(value > tolerance for value in rows),
            "equal": sum(abs(value) <= tolerance for value in rows),
            "faster": sum(value < -tolerance for value in rows),
        },
    }


def _input_hashes() -> dict:
    return {
        "sol_self_manifest_sha256": sha256_file(
            SOL_RUN / "manifest.json"
        ),
        "sol_a_mixed_manifest_sha256": [
            sha256_file(run_dir / "manifest.json")
            for run_dir in SOL_A_RUNS
        ],
        "deepseek_a_mixed_manifest_sha256": [
            sha256_file(run_dir / "manifest.json")
            for run_dir in DEEPSEEK_A_RUNS
        ],
    }


def build_corrected_analysis(packet_path: Path = DEFAULT_DERIVED) -> dict:
    packet = _load_json(packet_path)
    allowed_ids = {game["gameId"] for game in packet["pairs"]}
    runs = {
        "sol_self": (SOL_RUN,),
        "sol_a_mixed": SOL_A_RUNS,
        "deepseek_a_mixed": DEEPSEEK_A_RUNS,
    }
    loaded = {
        name: _load_arm(run_dirs, allowed_ids)
        for name, run_dirs in runs.items()
    }
    arms = {
        name: _arm_summary(all_rows, rows)
        for name, (all_rows, rows) in loaded.items()
    }
    self_means = _game_means(loaded["sol_self"][1])
    sol_a_means = _game_means(loaded["sol_a_mixed"][1])
    deepseek_a_means = _game_means(loaded["deepseek_a_mixed"][1])
    common_ids = sorted(set(sol_a_means) & set(deepseek_a_means))
    if not set(common_ids).issubset(self_means):
        raise ValueError("Mixed-model pairs are missing from Sol self-play")
    mixed_differences = [
        statistics.fmean([sol_a_means[game_id], deepseek_a_means[game_id]])
        - self_means[game_id]
        for game_id in common_ids
    ]
    seat_differences = [
        sol_a_means[game_id] - deepseek_a_means[game_id]
        for game_id in common_ids
    ]
    pair_rows = [
        {
            "game_id": game_id,
            "sol_self_rounds": self_means[game_id],
            "sol_a_mixed_rounds": sol_a_means[game_id],
            "deepseek_a_mixed_rounds": deepseek_a_means[game_id],
            "mixed_minus_self": round(mixed_difference, 10),
            "sol_a_minus_deepseek_a": round(seat_difference, 10),
        }
        for game_id, mixed_difference, seat_difference in zip(
            common_ids, mixed_differences, seat_differences, strict=True,
        )
    ]
    won_within_16 = sum(
        game["status"] == "won" and int(game["roundCount"]) <= 16
        for game in packet["pairs"]
    )
    return {
        "analysis": "fixed_start_noninidentical_83",
        "status": "exploratory",
        "model_calls": 0,
        "input_packet": _display_path(packet_path),
        "input_packet_sha256": sha256_file(packet_path),
        "input_runs": _input_hashes(),
        "human": {
            "nonidentical_games": len(allowed_ids),
            "won_within_16": won_within_16,
            "won_within_16_rate": won_within_16 / len(allowed_ids),
        },
        "arms": arms,
        "paired": {
            "mixed_minus_self": _paired_summary(
                mixed_differences, common_ids,
            ),
            "sol_a_minus_deepseek_a": _paired_summary(
                seat_differences, common_ids,
            ),
        },
        "pair_rows": pair_rows,
    }


def _write_csv(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as target:
        writer = csv.DictWriter(
            target, fieldnames=list(rows[0]), lineterminator="\n",
        )
        writer.writeheader()
        writer.writerows(rows)


def _outcome_rows(arms: dict) -> list[dict]:
    return [
        {
            "arm": name,
            "games": arm["games"],
            "units": arm["units"],
            "raw_full_panel_units": arm["raw_full_panel_units"],
            "raw_full_panel_matches": arm["raw_full_panel_matches"],
            "raw_full_panel_draws": arm["raw_full_panel_draws"],
            "compatible_matches": arm["compatible_matches"],
            "compatible_draws": arm["compatible_draws"],
            "raw_mean_played_rounds": arm["raw_mean_played_rounds"],
            "compatible_mean_rounds": arm["compatible_mean_rounds"],
            "compatible_median_rounds": arm["compatible_median_rounds"],
            "calls": arm["usage"]["calls"],
            "total_tokens": arm["usage"]["total_tokens"],
            "estimated_cost_usd": arm["usage"]["estimated_cost_usd"],
        }
        for name, arm in arms.items()
    ]


def _report(analysis: dict) -> str:
    arms = analysis["arms"]
    paired = analysis["paired"]
    mixed = paired["mixed_minus_self"]
    seat = paired["sol_a_minus_deepseek_a"]
    human = analysis["human"]
    return "\n".join([
        "# Corrected Fixed-Start Analysis",
        "",
        (
            "Status: exploratory. This report reuses archived checkpoints "
            "and makes no model calls."
        ),
        "",
        (
            "The fixed-start comparison excludes all four identical observed "
            "starts. The original 87-game source file remains unchanged."
        ),
        "",
        "## Outcomes",
        "",
        (
            "| Arm | Games | Units | Raw full-panel matches | "
            "Compatible matches | Mean total rounds |"
        ),
        "|---|---:|---:|---:|---:|---:|",
        *[
            f"| {name} | {arm['games']} | {arm['units']} | "
            f"{arm['raw_full_panel_matches']}/{arm['raw_full_panel_units']} | "
            f"{arm['compatible_matches']} | "
            f"{arm['compatible_mean_rounds']:.4f} |"
            for name, arm in arms.items()
        ],
        "",
        "## Paired comparisons",
        "",
        "| Comparison | Pairs | Mean difference | 95% bootstrap CI |",
        "|---|---:|---:|---:|",
        (
            f"| Mixed minus Sol self | {mixed['pairs']} | "
            f"{mixed['mean_difference']:.4f} | "
            f"[{mixed['ci_low']:.4f}, {mixed['ci_high']:.4f}] |"
        ),
        (
            f"| Sol-A minus DeepSeek-A | {seat['pairs']} | "
            f"{seat['mean_difference']:.4f} | "
            f"[{seat['ci_low']:.4f}, {seat['ci_high']:.4f}] |"
        ),
        "",
        (
            "Mixed play was slower on "
            f"{mixed['direction']['slower']} pairs, equal on "
            f"{mixed['direction']['equal']}, and faster on "
            f"{mixed['direction']['faster']}."
        ),
        "",
        "## Human context",
        "",
        (
            f"Among {human['nonidentical_games']} nonidentical human starts, "
            f"{human['won_within_16']} reached the source win condition "
            f"within 16 total rounds ({human['won_within_16_rate']:.1%})."
        ),
        "",
        "## Limits",
        "",
        (
            "- Archived records originally allowed 16 submitted moves; "
            "corrected totals project a match at submission 16 to a draw "
            "at the source cap."
        ),
        (
            "- Three repetitions estimate stochasticity but are not "
            "independent source pairs."
        ),
        "- The cross-model panel remains exploratory.",
        "",
    ])


def write_corrected_analysis(
    output_dir: Path = DEFAULT_OUTPUT,
) -> list[Path]:
    analysis = build_corrected_analysis()
    output_dir.mkdir(parents=True, exist_ok=True)
    outcome_path = output_dir / "arm_outcomes.csv"
    pair_path = output_dir / "pair_differences.csv"
    summary_path = output_dir / "summary.json"
    report_path = output_dir / "report.md"
    _write_csv(outcome_path, _outcome_rows(analysis["arms"]))
    _write_csv(pair_path, analysis["pair_rows"])
    summary = {
        key: value for key, value in analysis.items() if key != "pair_rows"
    }
    atomic_write_json(summary_path, summary)
    report_path.write_text(_report(analysis), encoding="utf-8")
    return [report_path, outcome_path, pair_path, summary_path]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    derive = subparsers.add_parser("derive")
    derive.add_argument("--output", default=str(DEFAULT_DERIVED))
    derive.add_argument("--manifest", default=str(DEFAULT_DERIVED_MANIFEST))
    report = subparsers.add_parser("report")
    report.add_argument("--output-dir", default=str(DEFAULT_OUTPUT))
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if args.command == "derive":
        print(json.dumps(
            write_corrected_packet(Path(args.output), Path(args.manifest)),
            indent=2,
        ))
    else:
        for path in write_corrected_analysis(Path(args.output_dir)):
            print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
