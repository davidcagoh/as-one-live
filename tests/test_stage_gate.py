from copy import deepcopy
from unittest import TestCase

from as_one.analysis.stage_gate import (
    expected_result_count,
    gate_checks,
    stage_metrics,
)
from as_one.batch import run_game_unit
from as_one.trace import unavailable_compute, unpriced_cost


class FakePlayer:
    def __init__(self, word: str) -> None:
        self.word = word
        self.call_history: list[dict] = []

    def __call__(self, snapshot: dict) -> str:
        self.call_history.append(
            {
                "usage_present": True,
                "usage_complete": True,
                "prompt_tokens": 10,
                "cached_tokens": 0,
                "completion_tokens": 1,
                "latency_ms": 1.0,
            }
        )
        return self.word


class StageGateTests(TestCase):
    def test_expected_count_uses_frozen_repetitions(self) -> None:
        manifest = {
            "dataset": {"count": 87},
            "config": {"repetitions": 3},
        }
        self.assertEqual(expected_result_count(manifest, 7, 1), 7)
        self.assertEqual(expected_result_count(manifest, 13, None), 39)

    def test_complete_behavioral_stage_passes(self) -> None:
        result = run_game_unit(
            {
                "gameId": "gate-game",
                "player1_first": "dog",
                "player2_first": "cat",
                "roundCount": 1,
                "status": "won",
            },
            "gate-run",
            1,
            1,
            {"rounds": 16, "retries": 1, "invalid_retries": 1},
            lambda: (FakePlayer("pet"), FakePlayer("pet")),
        )
        metrics = stage_metrics([result], 1)
        checks = gate_checks(metrics, behavioral=True)
        self.assertTrue(all(checks.values()))

    def test_missing_result_blocks_gate(self) -> None:
        metrics = stage_metrics([], 1)
        checks = gate_checks(metrics, behavioral=False)
        self.assertFalse(checks["all_results_present"])

    def test_recovered_transport_error_does_not_break_token_coverage(
        self,
    ) -> None:
        result = run_game_unit(
            {
                "gameId": "gate-game",
                "player1_first": "dog",
                "player2_first": "cat",
                "roundCount": 1,
                "status": "won",
            },
            "gate-run",
            1,
            1,
            {"rounds": 16, "retries": 1, "invalid_retries": 1},
            lambda: (FakePlayer("pet"), FakePlayer("pet")),
        )
        failed = deepcopy(result["decisions"][0])
        failed["error"] = "RuntimeError: recovered 502"
        failed["compute"] = unavailable_compute("provider_usage_unavailable")
        failed["cost"] = unpriced_cost("provider_usage_unavailable")
        result["decisions"].append(failed)

        metrics = stage_metrics([result], 1)

        self.assertEqual(metrics["transport_error_decisions"], 1)
        self.assertEqual(metrics["token_usage_coverage"], 1.0)
        self.assertTrue(gate_checks(metrics, behavioral=False)["token_usage_complete"])

    def test_successful_call_without_usage_still_fails(self) -> None:
        result = run_game_unit(
            {
                "gameId": "gate-game",
                "player1_first": "dog",
                "player2_first": "cat",
                "roundCount": 1,
                "status": "won",
            },
            "gate-run",
            1,
            1,
            {"rounds": 16, "retries": 1, "invalid_retries": 1},
            lambda: (FakePlayer("pet"), FakePlayer("pet")),
        )
        result["decisions"][0]["compute"] = unavailable_compute(
            "provider_usage_missing"
        )

        metrics = stage_metrics([result], 1)

        self.assertEqual(metrics["token_usage_coverage"], 0.5)
        self.assertFalse(
            gate_checks(metrics, behavioral=False)["token_usage_complete"]
        )
