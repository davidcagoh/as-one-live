# Stage Evidence: Dry Run (Failed)

- Run: `cazalets-deepseek-v4-1-flash-r16-t1.0-89ba163a-a5cb7b65`
- Stage: 1, dry run
- Games: 7
- Workers: 1
- Configuration: `deepseek-v4.1-flash`, temperature 1.0, 16 rounds, 128 max tokens

## Gate Criteria

- Complete schema-valid results: 100%
- API errors after retries: 0
- LLM calls with usage data: 100%
- Empty or unparseable successful responses: at most 5%
- Rounds with both invalid moves: at most 20%
- Token totals reconcile with per-game records: 100%

## Measurements

- Schema-valid complete results: 7/7 (100%)
- API errors: 0
- Calls with usage: 172/172 (100%)
- Empty/unparseable calls: 159/172 (92.4%)
- Rounds with both moves invalid: 76/86 (88.4%)
- Prompt tokens: 24,806
- Cached prompt tokens: 2,106
- Completion tokens: 21,701
- Total tokens: 46,507
- Estimated cost: $0.032863836

## Gate Result

**FAILED.**

Both content thresholds failed. Inspection shows the model spent the
entire 128-token completion budget on reasoning, returned empty
`content`, and received the identical prompt again in the next round.

## Records Read

- `b00d6863-d05e-43bc-9082-c7275886090c`: 16 rounds; all moves empty
  and therefore invalid.
- `c1502148-bf5f-4fab-90d0-374bd72e4f3b`: 16 rounds; 14 rounds with
  both moves empty.
- `df75d9ee-38ee-40b1-a9de-543032a62790`: 13 rounds; mostly empty,
  then recovered to a valid `ice`/`ice` match.
- `5b1ca263-3e3e-4551-8eaf-65838c06b255`: 16 rounds; all moves empty.
- `9087a2c3-b7d8-4c38-b3ab-933efa0d66a0`: 16 rounds; mostly empty.
- `a8c260e9-d742-4c09-a0fc-7fe84f41c262`: 2 rounds; first empty,
  then a valid `shampoo`/`shampoo` match.
- `77a319ec-f198-4d3c-8c11-d0f2d07be788`: 7 rounds; several empty
  responses, then a valid `vapor`/`vapor` match.
