from unittest import TestCase

from as_one.trace import (
    decision_from_call,
    decision_record,
    estimate_token_cost,
    runtime_compute,
    summarize_decisions,
    token_compute,
    unavailable_compute,
    unpriced_cost,
    validate_decision_trace,
)


class DecisionTraceTests(TestCase):
    def test_token_trace_reconciles_compute_and_cost(self) -> None:
        trace = decision_record(
            player="A",
            round_number=1,
            policy="default",
            model="test-model",
            transport_attempt=1,
            invalid_attempt=1,
            raw_action="pet",
            word="pet",
            candidates=None,
            latency_ms=5.0,
            compute=token_compute(12, 2, 3),
            cost=estimate_token_cost(
                12,
                2,
                3,
                (0.30, 0.006, 1.20),
                "test-price",
            ),
        )
        trace["validity"] = {"status": "valid", "reasons": []}

        validate_decision_trace(trace)

        self.assertEqual(trace["compute"]["total_tokens"], 15)
        self.assertNotIn("runtime_ms", trace["compute"])
        self.assertEqual(trace["cost"]["pricing_id"], "test-price")

    def test_runtime_trace_has_no_token_fields(self) -> None:
        trace = decision_record(
            player="B",
            round_number=1,
            policy="centroid",
            model=None,
            transport_attempt=1,
            invalid_attempt=1,
            raw_action="pet",
            word="pet",
            candidates={
                "scope": "top_k",
                "evaluated_count": 2,
                "items": [
                    {"word": "pet", "score": 0.9, "selected": True},
                    {"word": "animal", "score": 0.7, "selected": False},
                ],
            },
            latency_ms=2.0,
            compute=runtime_compute(2.0, device="cpu", operations=1),
            cost=unpriced_cost("local_runtime"),
        )
        trace["validity"] = {"status": "valid", "reasons": []}

        validate_decision_trace(trace)

        self.assertEqual(trace["compute"]["kind"], "runtime")
        self.assertNotIn("prompt_tokens", trace["compute"])
        self.assertNotIn("total_tokens", trace["compute"])

    def test_missing_usage_is_not_zero_tokens(self) -> None:
        trace = decision_from_call(
            {
                "model": "test-model",
                "latency_ms": 3.0,
                "word": None,
                "error": "HTTP 500",
                "usage_present": False,
            },
            player="A",
            round_number=1,
            transport_attempt=1,
            policy="default",
            model="test-model",
            prices=(0.30, 0.006, 1.20),
            pricing_id="test-price",
        )
        trace["validity"] = {
            "status": "not_evaluated",
            "reasons": [],
        }

        validate_decision_trace(trace)

        self.assertEqual(
            trace["compute"],
            {
                "kind": "unavailable",
                "reason": "provider_usage_unavailable",
            },
        )
        self.assertEqual(trace["cost"]["kind"], "unpriced")

    def test_partial_provider_usage_is_unavailable(self) -> None:
        trace = decision_from_call(
            {
                "model": "test-model",
                "latency_ms": 3.0,
                "word": "pet",
                "usage_present": True,
                "usage_complete": False,
                "prompt_tokens": 0,
                "completion_tokens": 7,
                "cached_tokens": 0,
            },
            player="A",
            round_number=1,
            transport_attempt=1,
            policy="default",
            model="test-model",
            prices=(0.30, 0.006, 1.20),
            pricing_id="test-price",
        )

        self.assertEqual(trace["compute"]["kind"], "unavailable")
        self.assertEqual(trace["cost"]["kind"], "unpriced")

        unflagged = decision_from_call(
            {
                "model": "test-model",
                "latency_ms": 3.0,
                "word": "pet",
                "usage_present": True,
                "completion_tokens": 7,
            },
            player="A",
            round_number=1,
            transport_attempt=1,
            policy="default",
            model="test-model",
            prices=(0.30, 0.006, 1.20),
            pricing_id="test-price",
        )
        self.assertEqual(unflagged["compute"]["kind"], "unavailable")

    def test_decision_diagnostics_include_reasoning_tokens(self) -> None:
        trace = decision_from_call(
            {
                "model": "test-model",
                "latency_ms": 3.0,
                "word": "pet",
                "usage_present": True,
                "prompt_tokens": 10,
                "completion_tokens": 7,
                "reasoning_tokens": 5,
            },
            player="A",
            round_number=1,
            transport_attempt=1,
            policy="default",
            model="test-model",
            prices=(0.30, 0.006, 1.20),
            pricing_id="test-price",
        )

        self.assertEqual(trace["diagnostics"]["reasoning_tokens"], 5)

    def test_summary_keeps_token_and_runtime_measurements_separate(self) -> None:
        token_trace = decision_record(
            player="A",
            round_number=1,
            policy="default",
            model="test-model",
            transport_attempt=1,
            invalid_attempt=1,
            raw_action="pet",
            word="pet",
            candidates=None,
            latency_ms=5.0,
            compute=token_compute(10, 0, 2),
            cost=estimate_token_cost(
                10,
                0,
                2,
                (0.30, 0.006, 1.20),
                "test-price",
            ),
        )
        runtime_trace = decision_record(
            player="B",
            round_number=1,
            policy="maximin",
            model=None,
            transport_attempt=1,
            invalid_attempt=1,
            raw_action="pet",
            word="pet",
            candidates=None,
            latency_ms=2.0,
            compute=runtime_compute(2.0, device="cpu"),
            cost=unpriced_cost("local_runtime"),
        )
        token_trace["validity"] = {"status": "valid", "reasons": []}
        runtime_trace["validity"] = {"status": "valid", "reasons": []}

        summary = summarize_decisions([token_trace, runtime_trace])

        self.assertEqual(summary["tokens"]["total_tokens"], 12)
        self.assertEqual(summary["runtime"]["runtime_ms"], 2.0)
        self.assertAlmostEqual(
            summary["estimated_cost_usd"],
            token_trace["cost"]["amount"],
        )
        self.assertEqual(summary["unpriced_attempts"], 1)

        runtime_only = summarize_decisions([runtime_trace])
        self.assertIsNone(runtime_only["tokens"])
        self.assertIsNone(runtime_only["estimated_cost_usd"])
        self.assertEqual(runtime_only["unpriced_attempts"], 1)

    def test_unavailable_compute_requires_reason(self) -> None:
        with self.assertRaises(ValueError):
            validate_decision_trace(
                {
                    "player": "A",
                    "round": 1,
                    "policy": "default",
                    "model": None,
                    "transport_attempt": 1,
                    "invalid_attempt": None,
                    "action": {"raw": None, "word": None},
                    "candidates": None,
                    "validity": {
                        "status": "not_evaluated",
                        "reasons": [],
                    },
                    "latency_ms": None,
                    "compute": {
                        **unavailable_compute("missing"),
                        "reason": "",
                    },
                    "cost": unpriced_cost("unknown"),
                    "diagnostics": {},
                    "error": None,
                }
            )
