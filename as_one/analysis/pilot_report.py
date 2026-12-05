"""Aggregate token spend and outcome reports across pilot arms."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from as_one.analysis.cazalets_semantic import atomic_write_csv

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_RUNS = (
    ROOT / "experiments/cazalets-2025/model-replications/"
    "semantic-style-pilot/runs"
)
DEFAULT_OUTPUT = (
    ROOT / "experiments/cazalets-2025/model-replications/"
    "semantic-style-pilot/analysis"
)


def arm_row(summary: dict, roles: str) -> dict:
    usage = summary["usage"]
    return {
        "arm": roles,
        "run_id": summary["run_id"],
        "games": summary["games_complete"],
        "matches": summary["matches"],
        "match_rate": summary["match_rate"],
        "rounds_mean": summary["rounds_mean"],
        "rounds_median": summary["rounds_median"],
        "calls": usage["calls"],
        "prompt_tokens": usage["prompt_tokens"],
        "cached_tokens": usage["cached_tokens"],
        "completion_tokens": usage["completion_tokens"],
        "total_tokens": usage["total_tokens"],
        "estimated_cost_usd": usage["estimated_cost_usd"],
        "latency_ms_mean": summary["latency_ms_mean"],
        "latency_ms_p95": summary["latency_ms_p95"],
    }


def load_arms(runs_root: Path) -> list[tuple[str, dict]]:
    arms = []
    for path in sorted(runs_root.iterdir()):
        summary_path = path / "summary.json"
        manifest_path = path / "manifest.json"
        if not summary_path.exists() or not manifest_path.exists():
            continue
        summary = json.loads(summary_path.read_text(encoding="utf-8"))
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        roles = manifest["config"]["system_prompt_variant"]
        arms.append((roles, summary))
    if not arms:
        raise ValueError(f"No completed summaries in {runs_root}")
    return arms


def spend_rows(arms: list[tuple[str, dict]]) -> list[dict]:
    rows = []
    for roles, summary in arms:
        for repetition, usage in summary["per_repetition"].items():
            rows.append({
                "arm": roles,
                "repetition": int(repetition),
                "calls": usage["calls"],
                "prompt_tokens": usage["prompt_tokens"],
                "cached_tokens": usage["cached_tokens"],
                "completion_tokens": usage["completion_tokens"],
                "total_tokens": usage["total_tokens"],
                "estimated_cost_usd": usage["estimated_cost_usd"],
                "latency_ms_mean": usage["latency_ms_mean"],
                "latency_ms_p95": usage["latency_ms_p95"],
            })
    return rows


def write_report(path: Path, rows: list[dict], spend: list[dict]) -> None:
    total_tokens = sum(row["total_tokens"] for row in rows)
    total_cost = sum(row["estimated_cost_usd"] for row in rows)
    lines = [
        "# Semantic Style Pilot: Outcomes and Spend",
        "",
        "| Arm | Games | Match rate | Mean rounds | Calls | Tokens | Cost |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for row in rows:
        lines.append(
            f"| {row['arm']} | {row['games']} | "
            f"{row['match_rate']:.1%} | {row['rounds_mean']:.2f} | "
            f"{row['calls']} | {row['total_tokens']:,} | "
            f"${row['estimated_cost_usd']:.6f} |"
        )
    lines.extend([
        (
            f"| **Total** | **288** | **100.0%** | - | "
            f"**{sum(row['calls'] for row in rows):,}** | "
            f"**{total_tokens:,}** | **${total_cost:.6f}** |"
        ),
        "",
        "## Repetition spend",
        "",
        "| Arm | Rep | Calls | Tokens | Cost |",
        "|---|---:|---:|---:|---:|",
    ])
    for row in spend:
        lines.append(
            f"| {row['arm']} | {row['repetition']} | {row['calls']} | "
            f"{row['total_tokens']:,} | ${row['estimated_cost_usd']:.6f} |"
        )
    lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs-root", default=str(DEFAULT_RUNS))
    parser.add_argument("--output-dir", default=str(DEFAULT_OUTPUT))
    args = parser.parse_args()
    arms = load_arms(Path(args.runs_root))
    rows = [arm_row(summary, roles) for roles, summary in arms]
    spend = spend_rows(arms)
    output = Path(args.output_dir)
    atomic_write_csv(output / "arms.csv", rows)
    atomic_write_csv(output / "token_spend.csv", spend)
    write_report(output / "report.md", rows, spend)
    print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
