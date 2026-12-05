# Stage Evidence: Dry Run v3 (Failed)

- Run: `cazalets-deepseek-v4-1-flash-r16-t1.0-89ba163a-cb34405b`
- Stage: 1, dry rerun after raising the reasoning budget
- Games: 7
- Workers: 1
- Configuration: `deepseek-v4.1-flash`, temperature 1.0, 16 rounds, 2048 max tokens

## Gate Criteria

- Complete schema-valid results: 100%
- API errors after retries: 0
- LLM calls with usage data: 100%
- Empty or unparseable successful responses: at most 5%
- Rounds with both invalid moves: at most 20%
- Token totals reconcile with per-game records: 100%

## Measurements

- Complete schema-valid results: 6/7 (85.7%)
- Error checkpoints: 1
- Calls with usage: 23/23 (100%)
- Empty/unparseable responses: 5/23 (21.7%)
- Token totals reconcile from raw call records: yes
- Estimated cost for complete games: $0.01204308

## Gate Result

**FAILED.**

The `hot`/`rap` game exhausted 2,048 output tokens three times
without producing final content. Raising the token cap would keep
increasing spend without a reliability guarantee.

Ollama's `/api/show` reports thinking levels `[false, "low", "high",
"max"]` with `"high"` as the default. A direct test showed
`reasoning_effort: "none"` disabled reasoning output and returned a
final word using two completion tokens, while `think: false` and
`thinking: disabled` were not honored by the OpenAI-compatible
endpoint.

## Records Read

- `b00d6863-d05e-43bc-9082-c7275886090c`: matched in round 2.
- `c1502148-bf5f-4fab-90d0-374bd72e4f3b`: matched in round 1.
- `df75d9ee-38ee-40b1-a9de-543032a62790`: matched in round 1.
- `5b1ca263-3e3e-4551-8eaf-65838c06b255`: error; three consecutive
  2,048-token empty responses in round 2.
- `9087a2c3-b7d8-4c38-b3ab-933efa0d66a0`: matched in round 2.
- `a8c260e9-d742-4c09-a0fc-7fe84f41c262`: matched in round 1.
- `77a319ec-f198-4d3c-8c11-d0f2d07be788`: matched in round 1.
