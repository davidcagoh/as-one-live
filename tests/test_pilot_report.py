from unittest import TestCase

from as_one.analysis.pilot_report import arm_row, spend_rows


def summary(roles: str) -> dict:
    usage = {
        "calls": 4,
        "prompt_tokens": 100,
        "cached_tokens": 0,
        "completion_tokens": 10,
        "total_tokens": 110,
        "estimated_cost_usd": 0.001,
        "latency_ms_mean": 10.0,
        "latency_ms_p95": 20.0,
    }
    return {
        "run_id": f"run-{roles}",
        "games_complete": 2,
        "matches": 2,
        "match_rate": 1.0,
        "rounds_mean": 2.0,
        "rounds_median": 2.0,
        "latency_ms_mean": 10.0,
        "latency_ms_p95": 20.0,
        "usage": usage,
        "per_repetition": {
            "1": usage,
            "2": {**usage, "calls": 6, "total_tokens": 160},
        },
    }


class PilotReportTests(TestCase):
    def test_reports_outcomes_and_repetition_spend(self) -> None:
        arms = [("bridge/bridge", summary("bridge/bridge"))]
        row = arm_row(arms[0][1], arms[0][0])
        spend = spend_rows(arms)
        self.assertEqual(row["total_tokens"], 110)
        self.assertEqual(len(spend), 2)
        self.assertEqual(spend[1]["total_tokens"], 160)
