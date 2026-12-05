# Stage Evidence: Dry Run v2 (Failed)

- Run: `cazalets-deepseek-v4-1-flash-r16-t1.0-89ba163a-7356b602`
- Stage: 1, dry rerun after invalid-move feedback fix
- Games: 7
- Workers: 1
- Configuration: `deepseek-v4.1-flash`, temperature 1.0, 16 rounds, 512 max tokens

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
- Calls with usage: 25/25 (100%)
- Empty/unparseable model responses: 12/25 (48%)
- Prompt tokens: 3,811
- Cached prompt tokens: 368
- Completion tokens: 9,106
- Total tokens: 12,917
- Estimated cost: $0.011962308

## Gate Result

**FAILED.**

The invalid-move feedback prevents fixed-point play, but 512 tokens is
still insufficient for this model's reasoning budget. The failing
`sushi`/`computer` game produced three empty `length`-limited
responses. A standalone repro required 612 tokens, failed again at
1,024 in one sample, and completed at 1,536 with 502 tokens and at
2,048 with 1,009 tokens.

## Records Read

- `b00d6863-d05e-43bc-9082-c7275886090c`: matched on `greeting`; two
  initial empty responses were retried successfully.
- `c1502148-bf5f-4fab-90d0-374bd72e4f3b`: matched on `pluto` in one
  round.
- `df75d9ee-38ee-40b1-a9de-543032a62790`: one empty response, then
  matched on `cold`.
- `5b1ca263-3e3e-4551-8eaf-65838c06b255`: several empty responses,
  then matched on `grill` in round 2.
- `9087a2c3-b7d8-4c38-b3ab-933efa0d66a0`: error after three
  consecutive 512-token `length` responses with empty content.
- `a8c260e9-d742-4c09-a0fc-7fe84f41c262`: one empty response, then
  matched on `shampoo`.
- `77a319ec-f198-4d3c-8c11-d0f2d07be788`: one empty response, then
  matched on `vapor` in round 2.
