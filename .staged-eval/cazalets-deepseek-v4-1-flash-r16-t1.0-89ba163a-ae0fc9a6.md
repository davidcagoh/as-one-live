# Stage Evidence: Dry Run (Passed)

- Run: `cazalets-deepseek-v4-1-flash-r16-t1.0-89ba163a-ae0fc9a6`
- Stage: 1, dry run
- Games: 7
- Workers: 1
- Configuration: `deepseek-v4.1-flash`, temperature 1.0,
  reasoning effort `none`, 16 rounds, 2048 max tokens

## Gate Criteria

- Complete schema-valid results: 100%
- API errors after retries: 0
- LLM calls with usage data: 100%
- Empty or unparseable successful responses: at most 5%
- Rounds with both invalid moves: at most 20%
- Token totals reconcile with per-game records: 100%

## Measurements

- Complete schema-valid results: 7/7 (100%)
- API errors: 0
- Calls with usage: 18/18 (100%)
- Empty/unparseable responses: 0/18 (0%)
- Rounds with both moves invalid: 0/9 (0%)
- Prompt tokens: 2,140
- Cached prompt tokens: 0
- Completion tokens: 46
- Total tokens: 2,186
- Estimated cost: $0.0006972
- Mean latency: 484.9 ms
- p95 latency: 539.8 ms

## Gate Result

**PASSED.** Aggregate token totals equal the sum of raw call records.

## Records Read

- `b00d6863-d05e-43bc-9082-c7275886090c`: `dog`/`hello`;
  matched on `greeting` in round 1.
- `c1502148-bf5f-4fab-90d0-374bd72e4f3b`: `dog`/`planet`;
  matched on `earth` in round 1.
- `df75d9ee-38ee-40b1-a9de-543032a62790`: `hot`/`hot`;
  matched on `warm` in round 1.
- `5b1ca263-3e3e-4551-8eaf-65838c06b255`: `hot`/`rap`;
  matched on `fire` in round 1.
- `9087a2c3-b7d8-4c38-b3ab-933efa0d66a0`: `sushi`/`computer`;
  matched on `mouse` in round 1.
- `a8c260e9-d742-4c09-a0fc-7fe84f41c262`: `dog`/`cosmetics`;
  `brush`/`shampoo`, then `hair`/`hair`.
- `77a319ec-f198-4d3c-8c11-d0f2d07be788`: `water`/`hot`;
  `steam`/`boiling`, then `vapor`/`vapor`.

## Stage 2: Canary (Passed)

- Games: 11 total, 4 new
- Workers: 4
- Complete results: 11/11 (100%)
- API errors: 0
- Calls with usage: 30/30 (100%)
- Empty/unparseable responses: 0/30 (0%)
- Rounds with both moves invalid: 0
- Matches: 11/11
- Total tokens: 3,645
- Estimated cost: $0.0011592
- Mean latency: 587.1 ms
- p95 latency: 1,312.2 ms

The canary passed all deterministic checks. Four-way concurrency
increased latency variance but preserved correctness. New records
read by hand:

- `8245ecd9-8cc6-4143-8285-e38aa8b3a127`: `sight`/`mat`;
  matched on `eye` in round 1.
- `e11a4425-d182-46b0-8fd1-39a2186f001b`: `love`/`model`;
  `role`/`fashion`, then `style`/`style`.
- `26db41ac-266c-4f29-96e4-7b7e58b73035`: `dog`/`star`;
  `hot`/`bright`, then `sun`/`sun`.
- `41148042-1bae-4cf7-99d6-438766047b34`: `hot`/`dog`;
  matched on `chili` in round 1.

## Stage 3: Half (Passed)

- Games: 44 total, 33 new
- Workers: 4
- Complete results: 44/44 (100%)
- API errors: 0
- Calls with usage: 137/137 (100%)
- Empty/unparseable responses: 0/137 (0%)
- Rounds with both moves invalid: 0
- Matches: 44/44
- Total tokens: 16,901
- Estimated cost: $0.005361
- Mean latency: 619.0 ms
- p95 latency: 1,093.5 ms
- Round-count distribution: `{1: 27, 2: 13, 3: 2, 4: 1, 5: 1}`

The match rate stayed at 100%, matching the canary and dry stages.
Token totals reconcile exactly. Records read by hand:

- `1ea65b82-b50f-44c2-8676-b50e803fa378`: `big`/`cat`;
  `dog`/`tiger`, `striped`/`animal`, then `zebra`/`zebra`.
- `439c8c2d-b0ce-4ca0-845b-274bb4d4be45`: `bumble`/`bumble`;
  matched on `bee` in round 1.
- `81800cbf-defb-4139-90d0-1d1c49a0822a`: `dog`/`car`;
  matched on `ride` in round 1.
- `72320000-69ae-411e-9dc7-2454d0da4ede`: `one`/`apple`;
  `fruit`/`tree`, then `branch`/`branch`.
- `08637c26-01ec-4bdc-b3fe-f3c8465fd900`: `robot`/`star`;
  matched on `space` in round 1.

## Stage 4: Full (Passed)

- Games: 87 total, 43 new
- Workers: 4
- Complete results: 87/87 (100%)
- API errors: 0
- Calls with usage: 289/289 (100%)
- Final empty/unparseable responses: 0
- Recovered repeated-word responses: 3/289 (1.0%)
- Rounds with both moves invalid: 0
- Matches: 87/87
- Draws: 0
- Round-count distribution:
  `{1: 54, 2: 23, 3: 6, 4: 1, 5: 1, 8: 2}`
- Prompt tokens: 35,407
- Cached prompt tokens: 0
- Completion tokens: 689
- Total tokens: 36,096
- Estimated cost: $0.0114489
- Mean latency: 607.6 ms
- p95 latency: 1,027.2 ms

Token and cost totals reconcile exactly with the 87 per-game records.
The three recovered repeated-word responses were all corrected on the
next request using the supplied rejection feedback.

Final records read by hand:

- `f0b9ec29-e095-49cd-a94b-ae3acddb3e8a`: `home`/`hello`;
  matched on `welcome` in round 1.
- `19297458-6995-4f82-90de-f55db2139773`: `water`/`planet`;
  matched on `earth` in round 1.
- `68c56163-7bbb-4d76-9bf8-b77a4132f4e8`: `father`/`morning`;
  matched on `day` in round 1.
- `dbd35ab2-3dd9-4a5d-a8d2-655de7e80fc2`: `tired`/`star`;
  matched on `sleepy` in round 1.
- `e376c096-a368-4759-bbdd-57c521238ed8`: `one`/`nose`;
  `first`/`point`, `second`/`base`, then `third`/`third`.
