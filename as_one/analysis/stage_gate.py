"""Deterministic checks for staged LLM experiment runs."""

from __future__ import annotations

import argparse
import json
import statistics
from pathlib import Path

from as_one.batch import (
    load_run_results,
    result_estimated_cost,
    result_is_complete,
)


def stage_metrics(results: list[dict], expected_results: int) -> dict:
    complete = [result for result in results if result_is_complete(result)]
    decisions = [
        decision for result in results for decision in result.get("decisions", [])
    ]
    rounds = [row for result in results for row in result.get("rounds", [])]
    successful = [decision for decision in decisions if decision.get("error") is None]
    unparseable = sum(
        decision.get("action", {}).get("word") is None for decision in successful
    )
    token_responses = sum(
        decision.get("compute", {}).get("kind") == "tokens" for decision in decisions
    )
    successful_token_responses = sum(
        decision.get("compute", {}).get("kind") == "tokens"
        for decision in successful
    )
    played_rounds = [int(result.get("played_rounds") or 0) for result in complete]
    both_invalid = sum(
        not row.get("a_valid") and not row.get("b_valid") for row in rounds
    )
    calculated_cost = sum(result_estimated_cost(result) for result in complete)
    reported_cost = sum(
        float(call.get("estimated_cost_usd") or 0)
        for result in results
        for call in result.get("calls", [])
    )
    return {
        "expected_results": expected_results,
        "results_present": len(results),
        "complete_results": len(complete),
        "missing_results": max(expected_results - len(results), 0),
        "invalid_results": len(results) - len(complete),
        "error_results": sum(result.get("status") == "error" for result in results),
        "matches": sum(result.get("status") == "matched" for result in complete),
        "match_rate": (
            sum(result.get("status") == "matched" for result in complete)
            / len(complete)
            if complete
            else 0.0
        ),
        "played_rounds_mean": (
            statistics.mean(played_rounds) if played_rounds else None
        ),
        "played_rounds_median": (
            statistics.median(played_rounds) if played_rounds else None
        ),
        "decisions": len(decisions),
        "successful_decisions": len(successful),
        "transport_error_decisions": len(decisions) - len(successful),
        "unparseable_success_rate": (
            unparseable / len(successful) if successful else 1.0
        ),
        "token_responses": token_responses,
        "token_usage_coverage": (
            successful_token_responses / len(successful)
            if successful else 0.0
        ),
        "both_invalid_round_rate": (both_invalid / len(rounds) if rounds else 1.0),
        "calculated_cost_usd": calculated_cost,
        "reported_call_cost_usd": reported_cost,
        "cost_reconciles": abs(calculated_cost - reported_cost) <= 1e-9,
    }


def gate_checks(metrics: dict, behavioral: bool) -> dict:
    checks = {
        "all_results_present": metrics["missing_results"] == 0,
        "schema_complete": metrics["invalid_results"] == 0,
        "no_error_results": metrics["error_results"] == 0,
        "token_usage_complete": metrics["token_usage_coverage"] == 1.0,
        "unparseable_rate": metrics["unparseable_success_rate"] <= 0.05,
        "both_invalid_rate": metrics["both_invalid_round_rate"] <= 0.20,
        "cost_reconciles": metrics["cost_reconciles"],
    }
    if behavioral:
        checks.update(
            {
                "match_rate": metrics["match_rate"] >= 0.80,
                "mean_rounds": (
                    metrics["played_rounds_mean"] is not None
                    and metrics["played_rounds_mean"] <= 4
                ),
                "median_rounds": (
                    metrics["played_rounds_median"] is not None
                    and metrics["played_rounds_median"] <= 2
                ),
            }
        )
    return checks


def expected_result_count(
    manifest: dict, limit: int, repetition_limit: int | None
) -> int:
    selected = min(limit, int(manifest["dataset"]["count"]))
    repetitions = repetition_limit or int(manifest["config"]["repetitions"])
    return selected * repetitions


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", required=True)
    parser.add_argument("--limit", type=int, required=True)
    parser.add_argument("--repetition-limit", type=int)
    parser.add_argument("--behavioral", action="store_true")
    args = parser.parse_args()
    run_dir = Path(args.run_dir).resolve()
    manifest = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
    expected = expected_result_count(
        manifest,
        args.limit,
        args.repetition_limit,
    )
    results = load_run_results(run_dir, args.limit)
    metrics = stage_metrics(results, expected)
    checks = gate_checks(metrics, args.behavioral)
    passed = all(checks.values())
    print(
        json.dumps(
            {
                "run_dir": str(run_dir),
                "metrics": metrics,
                "checks": checks,
                "passed": passed,
            },
            indent=2,
            sort_keys=True,
        )
    )
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
