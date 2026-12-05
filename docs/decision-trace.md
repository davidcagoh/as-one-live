# Unified Decision Trace

Decision-trace schema version: `1`

Every policy invocation produces one trace. Transport retries and
invalid-word retries are separate traces; committed game rounds remain
the authoritative board history.

## Record

```json
{
  "player": "A",
  "round": 1,
  "policy": "default",
  "model": "deepseek-v4.1-flash",
  "transport_attempt": 1,
  "invalid_attempt": 1,
  "action": {"raw": "pet", "word": "pet"},
  "candidates": null,
  "validity": {"status": "valid", "reasons": []},
  "latency_ms": 509.447,
  "compute": {
    "kind": "tokens",
    "prompt_tokens": 155,
    "cached_tokens": 0,
    "completion_tokens": 2,
    "total_tokens": 157
  },
  "cost": {
    "kind": "estimated_usd",
    "amount": 0.0000489,
    "pricing_id": "ollama-cloud-list-2026-12-05"
  },
  "diagnostics": {"finish_reason": "stop"},
  "error": null
}
```

`candidates` is `null` when a policy exposes no candidate set. A policy
that does expose one records:

```json
{
  "scope": "top_k",
  "evaluated_count": 20,
  "items": [
    {"word": "pet", "score": 0.91, "selected": true}
  ]
}
```

The scope must describe the retained set. A top-k set must not be
represented as exhaustive.

## Compute and Cost

Compute and cost are tagged unions. This keeps unlike policies
comparable without inventing token counts or zero-dollar costs.

Token policy:

```json
{
  "compute": {
    "kind": "tokens",
    "prompt_tokens": 10,
    "cached_tokens": 0,
    "completion_tokens": 2,
    "total_tokens": 12
  },
  "cost": {
    "kind": "estimated_usd",
    "amount": 0.0000054,
    "pricing_id": "ollama-cloud-list-2026-12-05"
  }
}
```

Local embedding or JEPA policy:

```json
{
  "compute": {
    "kind": "runtime",
    "runtime_ms": 7.2,
    "device": "cpu",
    "operations": 1
  },
  "cost": {"kind": "unpriced", "reason": "local_runtime"}
}
```

Missing provider usage:

```json
{
  "compute": {
    "kind": "unavailable",
    "reason": "provider_usage_unavailable"
  },
  "cost": {"kind": "unpriced", "reason": "provider_usage_unavailable"}
}
```

Missing usage is not zero usage. Legacy `calls` and `usage` fields remain
as compatibility projections for archived schema-v1 results. New batch
results include schema version `2`, `decision_trace_schema_version: 1`,
raw `decisions`, and a tagged `decision_compute` summary.

## Validity

- `not_evaluated`: no word reached deterministic validation, such as a
  transport failure.
- `valid`: the submitted word passed validation.
- `invalid`: the submitted word failed; reasons include `already used`
  or `empty or unparseable`.

The runner owns `player`, `round`, `transport_attempt`,
`invalid_attempt`, and validity annotation. Players may expose
`decision_history` and use `as_one.trace.decision_record` for policy
specific action, candidates, compute, cost, and diagnostics.
