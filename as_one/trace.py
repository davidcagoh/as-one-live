"""Cross-policy decision tracing and compute accounting."""

from __future__ import annotations

import math
import statistics
from collections.abc import Mapping, Sequence
from typing import Any, cast

DECISION_TRACE_SCHEMA_VERSION = 1

TokenPrices = tuple[float, float, float]

_TRACE_FIELDS = {
    "player",
    "round",
    "policy",
    "model",
    "transport_attempt",
    "invalid_attempt",
    "action",
    "candidates",
    "validity",
    "latency_ms",
    "compute",
    "cost",
    "diagnostics",
    "error",
}


def token_compute(
    prompt_tokens: int, cached_tokens: int, completion_tokens: int
) -> dict:
    """Report provider token counts as a tagged compute variant."""
    return {
        "kind": "tokens",
        "prompt_tokens": prompt_tokens,
        "cached_tokens": cached_tokens,
        "completion_tokens": completion_tokens,
        "total_tokens": prompt_tokens + completion_tokens,
    }


def runtime_compute(
    runtime_ms: float, *, device: str, operations: int | None = None
) -> dict:
    """Report local runtime without manufacturing token fields."""
    result = {
        "kind": "runtime",
        "runtime_ms": runtime_ms,
        "device": device,
    }
    if operations is not None:
        result["operations"] = operations
    return result


def unavailable_compute(reason: str) -> dict:
    return {"kind": "unavailable", "reason": reason}


def estimate_token_cost(
    prompt_tokens: int,
    cached_tokens: int,
    completion_tokens: int,
    prices: TokenPrices,
    pricing_id: str,
) -> dict:
    input_price, cached_price, output_price = prices
    cached = min(max(cached_tokens, 0), max(prompt_tokens, 0))
    uncached = max(prompt_tokens - cached, 0)
    amount = (
        uncached * input_price
        + cached * cached_price
        + max(completion_tokens, 0) * output_price
    ) / 1_000_000
    return {
        "kind": "estimated_usd",
        "amount": amount,
        "pricing_id": pricing_id,
    }


def unpriced_cost(reason: str) -> dict:
    return {"kind": "unpriced", "reason": reason}


def decision_record(
    *,
    player: str,
    round_number: int,
    policy: str,
    model: str | None,
    transport_attempt: int,
    invalid_attempt: int | None,
    raw_action: str | None,
    word: str | None,
    candidates: Mapping[str, Any] | None,
    latency_ms: float | None,
    compute: Mapping[str, Any],
    cost: Mapping[str, Any],
    diagnostics: Mapping[str, Any] | None = None,
    error: str | None = None,
) -> dict:
    """Build one policy-attempt trace before validity is evaluated."""
    return {
        "player": player,
        "round": round_number,
        "policy": policy,
        "model": model,
        "transport_attempt": transport_attempt,
        "invalid_attempt": invalid_attempt,
        "action": {"raw": raw_action, "word": word},
        "candidates": dict(candidates) if candidates is not None else None,
        "validity": {"status": "not_evaluated", "reasons": []},
        "latency_ms": latency_ms,
        "compute": dict(compute),
        "cost": dict(cost),
        "diagnostics": dict(diagnostics or {}),
        "error": error,
    }


def decision_from_call(
    call: Mapping[str, Any],
    *,
    player: str,
    round_number: int,
    transport_attempt: int,
    policy: str,
    model: str | None,
    prices: TokenPrices,
    pricing_id: str,
) -> dict:
    """Adapt the current LLM call record into the unified trace schema."""
    prompt_value = call.get("prompt_tokens")
    completion_value = call.get("completion_tokens")
    token_values_valid = (
        type(prompt_value) is int
        and prompt_value >= 0
        and type(completion_value) is int
        and completion_value >= 0
    )
    present = (
        bool(call.get("usage_present"))
        and bool(call.get("usage_complete", True))
        and token_values_valid
    )
    prompt = cast(int, prompt_value) if present else 0
    completion = cast(int, completion_value) if present else 0
    cached_value = call.get("cached_tokens", 0)
    cached = cached_value if type(cached_value) is int and cached_value >= 0 else 0
    if present:
        compute = token_compute(prompt, cached, completion)
        cost = estimate_token_cost(
            prompt,
            cached,
            completion,
            prices,
            pricing_id,
        )
    else:
        compute = unavailable_compute("provider_usage_unavailable")
        cost = unpriced_cost("provider_usage_unavailable")
    diagnostics = {
        key: call[key]
        for key in ("finish_reason", "usage_present", "reasoning_tokens")
        if key in call
    }
    return decision_record(
        player=player,
        round_number=round_number,
        policy=policy,
        model=str(call.get("model") or model or "") or None,
        transport_attempt=transport_attempt,
        invalid_attempt=None,
        raw_action=call.get("content"),
        word=call.get("word"),
        candidates=None,
        latency_ms=call.get("latency_ms"),
        compute=compute,
        cost=cost,
        diagnostics=diagnostics,
        error=call.get("error"),
    )


def validate_decision_trace(trace: object) -> None:
    """Validate one trace without coercing missing data to zero."""
    if not isinstance(trace, dict):
        raise TypeError("Decision trace must be an object")
    _exact_fields(trace, _TRACE_FIELDS, "Decision trace")
    _validate_identity(trace)
    _validate_action(trace["action"])
    _validate_candidates(trace["candidates"])
    _validate_validity(trace["validity"])
    latency = trace["latency_ms"]
    if latency is not None:
        _finite_nonnegative(latency, "latency_ms")
    _validate_compute(trace["compute"])
    _validate_cost(trace["cost"])
    if not isinstance(trace["diagnostics"], dict):
        raise TypeError("Decision trace diagnostics must be an object")
    if trace["error"] is not None and not isinstance(trace["error"], str):
        raise TypeError("Decision trace error must be string/null")


def summarize_decisions(decisions: Sequence[Mapping[str, Any]]) -> dict:
    """Summarize tagged compute without combining unlike measurements."""
    token_rows = [
        row["compute"]
        for row in decisions
        if row.get("compute", {}).get("kind") == "tokens"
    ]
    runtime_rows = [
        row["compute"]
        for row in decisions
        if row.get("compute", {}).get("kind") == "runtime"
    ]
    estimated = [
        float(row["cost"]["amount"])
        for row in decisions
        if row.get("cost", {}).get("kind") == "estimated_usd"
    ]
    latencies = [
        float(row["latency_ms"])
        for row in decisions
        if row.get("latency_ms") is not None
    ]
    tokens = None
    if token_rows:
        tokens = {
            "prompt_tokens": sum(int(row["prompt_tokens"]) for row in token_rows),
            "cached_tokens": sum(int(row["cached_tokens"]) for row in token_rows),
            "completion_tokens": sum(
                int(row["completion_tokens"]) for row in token_rows
            ),
            "total_tokens": sum(int(row["total_tokens"]) for row in token_rows),
        }
    runtime = None
    if runtime_rows:
        runtime = {
            "runtime_ms": sum(float(row["runtime_ms"]) for row in runtime_rows),
            "devices": sorted({str(row["device"]) for row in runtime_rows}),
        }
    return {
        "attempts": len(decisions),
        "errors": sum(bool(row.get("error")) for row in decisions),
        "latency_ms_mean": statistics.mean(latencies) if latencies else None,
        "tokens": tokens,
        "runtime": runtime,
        "estimated_cost_usd": sum(estimated) if estimated else None,
        "unpriced_attempts": sum(
            row.get("cost", {}).get("kind") == "unpriced" for row in decisions
        ),
    }


def _validate_identity(trace: Mapping[str, Any]) -> None:
    if trace["player"] not in {"A", "B"}:
        raise ValueError("Decision trace player must be A or B")
    _positive_int(trace["round"], "round")
    _positive_int(trace["transport_attempt"], "transport_attempt")
    invalid_attempt = trace["invalid_attempt"]
    if invalid_attempt is not None:
        _positive_int(invalid_attempt, "invalid_attempt")
    _nonempty_string(trace["policy"], "policy")
    model = trace["model"]
    if model is not None:
        _string(model, "model")


def _validate_action(action: object) -> None:
    if not isinstance(action, dict):
        raise TypeError("Decision trace action must be an object")
    _exact_fields(action, {"raw", "word"}, "Decision trace action")
    for field in ("raw", "word"):
        value = action[field]
        if value is not None:
            _string(value, f"action.{field}")


def _validate_candidates(candidates: object) -> None:
    if candidates is None:
        return
    if not isinstance(candidates, dict):
        raise TypeError("Decision trace candidates must be object/null")
    required = {"scope", "evaluated_count", "items"}
    if not required.issubset(candidates):
        raise ValueError("Decision trace candidates is incomplete")
    _nonempty_string(candidates["scope"], "candidate scope")
    count = candidates["evaluated_count"]
    _nonnegative_int(count, "candidate evaluated_count")
    items = candidates["items"]
    if not isinstance(items, list):
        raise TypeError("Candidate items must be a list")
    for item in items:
        _validate_candidate_item(item)


def _validate_candidate_item(item: object) -> None:
    if not isinstance(item, dict):
        raise TypeError("Each candidate must be an object")
    _string(item.get("word"), "candidate word")
    if not isinstance(item.get("selected"), bool):
        raise TypeError("Each candidate selected value must be boolean")
    if item.get("score") is not None:
        _finite(item["score"], "candidate score")


def _validate_validity(validity: object) -> None:
    if not isinstance(validity, dict) or set(validity) != {"status", "reasons"}:
        raise ValueError("Decision trace validity is malformed")
    if validity["status"] not in {"valid", "invalid", "not_evaluated"}:
        raise ValueError("Decision trace validity status is invalid")
    reasons = validity["reasons"]
    if not isinstance(reasons, list) or not all(
        isinstance(reason, str) for reason in reasons
    ):
        raise ValueError("Decision trace validity reasons must be strings")


def _validate_compute(compute: object) -> None:
    if not isinstance(compute, dict):
        raise TypeError("Decision trace compute must be an object")
    kind = compute.get("kind")
    if kind == "tokens":
        _validate_token_compute(compute)
        return
    if kind == "runtime":
        _validate_runtime_compute(compute)
        return
    if kind == "unavailable":
        _validate_reason_object(
            compute,
            "Unavailable compute",
            "compute reason",
        )
        return
    raise ValueError(f"Unknown compute kind: {kind!r}")


def _validate_token_compute(compute: Mapping[str, Any]) -> None:
    fields = {
        "kind",
        "prompt_tokens",
        "cached_tokens",
        "completion_tokens",
        "total_tokens",
    }
    _exact_fields(compute, fields, "Token compute")
    for field in fields - {"kind"}:
        _nonnegative_int(compute[field], field)
    if compute["total_tokens"] != (
        compute["prompt_tokens"] + compute["completion_tokens"]
    ):
        raise ValueError("Token compute total does not reconcile")


def _validate_runtime_compute(compute: Mapping[str, Any]) -> None:
    allowed = {"kind", "runtime_ms", "device", "operations"}
    if not {"kind", "runtime_ms", "device"}.issubset(compute):
        raise ValueError("Runtime compute is incomplete")
    if set(compute) - allowed:
        raise ValueError("Runtime compute contains token fields")
    _finite_nonnegative(compute["runtime_ms"], "runtime_ms")
    _nonempty_string(compute["device"], "runtime device")
    if "operations" in compute:
        _positive_int(compute["operations"], "operations")


def _validate_cost(cost: object) -> None:
    if not isinstance(cost, dict):
        raise TypeError("Decision trace cost must be an object")
    kind = cost.get("kind")
    if kind == "estimated_usd":
        _exact_fields(
            cost,
            {"kind", "amount", "pricing_id"},
            "Estimated cost",
        )
        _finite_nonnegative(cost["amount"], "cost amount")
        _nonempty_string(cost["pricing_id"], "pricing_id")
        return
    if kind == "unpriced":
        _validate_reason_object(cost, "Unpriced cost", "cost reason")
        return
    raise ValueError(f"Unknown cost kind: {kind!r}")


def _validate_reason_object(
    value: Mapping[str, Any],
    label: str,
    reason_name: str,
) -> None:
    _exact_fields(value, {"kind", "reason"}, label)
    _nonempty_string(value["reason"], reason_name)


def _exact_fields(value: Mapping[str, Any], expected: set[str], label: str) -> None:
    if set(value) != expected:
        missing = sorted(expected - set(value))
        extra = sorted(set(value) - expected)
        raise ValueError(f"{label} fields mismatch; missing={missing}, extra={extra}")


def _string(value: object, name: str) -> None:
    if not isinstance(value, str):
        raise TypeError(f"{name} must be a string")


def _nonempty_string(value: object, name: str) -> None:
    _string(value, name)
    if not value:
        raise ValueError(f"{name} must be non-empty")


def _nonnegative_int(value: object, name: str) -> None:
    if type(value) is not int:
        raise TypeError(f"{name} must be an integer")
    if value < 0:
        raise ValueError(f"{name} must be non-negative")


def _positive_int(value: object, name: str) -> None:
    if type(value) is not int:
        raise TypeError(f"{name} must be an integer")
    if value < 1:
        raise ValueError(f"{name} must be positive")


def _finite_nonnegative(value: object, name: str) -> None:
    if _finite(value, name) < 0:
        raise ValueError(f"{name} must be non-negative")


def _finite(value: object, name: str) -> float:
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        raise TypeError(f"{name} must be numeric")
    number = float(value)
    if not math.isfinite(number):
        raise ValueError(f"{name} must be finite")
    return number
