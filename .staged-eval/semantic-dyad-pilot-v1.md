# Stage Evidence: Semantic Dyad Pilot v1

Status: gates declared before paid execution.

## Runs

- `bridge/bridge`:
  `cazalets-deepseek-v4-1-flash-r16-t1.0-c8093f70-7a06bd27`
- `mirror/bridge`:
  `cazalets-deepseek-v4-1-flash-r16-t1.0-c8093f70-40493869`
- `bridge/mirror`:
  `cazalets-deepseek-v4-1-flash-r16-t1.0-c8093f70-aa8e7b42`

Data:
`experiments/cazalets-2025/model-replications/semantic-style-pilot/data/pilot-pairs.json`

## Frozen Configuration

- `deepseek-v4.1-flash`
- temperature `1.0`
- reasoning `none`
- 16 rounds
- 2,048 maximum completion tokens
- three transport retries
- three invalid-word retries
- three stochastic repetitions
- aggregate estimated-spend ceiling: USD 10

## Stages

| Stage | Starting pairs | Execution repetitions | Total games |
|---|---:|---:|---:|
| Dry | 2 | 1 | 6 |
| Canary | 10 | 1 | 30 |
| Half | 16 | 3 | 144 |
| Full | 32 | 3 | 288 |

All arms run sequentially with four workers. The frozen target remains
three repetitions in every stage; `--repetition-limit 1` restricts dry
and canary execution without changing run identity.

## Deterministic Gate

Every stage requires:

- 100% complete schema-valid records;
- 100% model usage records;
- zero unrecovered transport/API errors;
- at most 5% empty or unparseable successful responses;
- at most 20% played rounds with both moves invalid;
- exact token/cost reconciliation;
- manifest roles, prompt hashes, starting pairs, and repetition target
  match the preregistration;
- manual inspection of raw records from every arm.

## Semantic Gate

At full completion, each arm must have at least 16 exact matches with
at least three transitions before aggregate trajectory promotion.

## Hand-Read Log

### Stage 1: Dry

- Games: 6 complete, 0 errors
- Calls: 14, all with usage
- Empty/unparseable successful responses: 0
- Both-invalid rounds: 0
- Prompt/completion/total tokens: 2,096 / 30 / 2,126
- Estimated cost: USD 0.0006648
- Manifest role variants: `bridge/bridge`, `mirror/bridge`,
  `bridge/mirror`

Raw records read:

- `296c0cc6-450f-4d05-9f85-6bc06880be26`: all three arms matched on
  `fruit` in round 1.
- `d5b6ee45-00b1-4ef0-b16a-0862b1ada68a`: `bridge/bridge` and
  `mirror/bridge` matched on `star` in round 1; `bridge/mirror`
  produced `star` / `stars`, then matched on `galaxy` in round 2.

Gate result: **PASSED**. The dry sample is short but the content shows
the intended role-specific prompts, valid usage recording, and
simultaneous no-leakage behavior. It is not used to estimate final
effect size.

### Stage 2: Canary

- Games: 30 complete, 0 errors
- Calls: 118, all with usage
- Empty/unparseable committed moves: 0
- Both-invalid rounds: 0
- Total tokens: 18,336
- Estimated cost: USD 0.0057582
- Round distributions:
  - `bridge/bridge`: `{1: 6, 2: 3, 6: 1}`
  - `mirror/bridge`: `{1: 3, 2: 4, 3: 1, 4: 1, 5: 1}`
  - `bridge/mirror`: `{1: 3, 2: 6, 3: 1}`

Long new records read:

- `bridge/bridge`, `0b10761f...`: hybrid/ghost, phantom/spirit,
  soul/specter, essence/wraith, shadow/core, center/center. This shows
  gradual semantic narrowing and a round-6 terminal match.
- `mirror/bridge`, `8d080dfa...`: ocean/point, wave/water, beach/surf,
  sand/sand. The mirrored side tracks local associations while the
  bridge side moves toward the common endpoint.
- `mirror/bridge`, `0b10761f...`: myth/palm, tree/legend,
  map/folklore, story/atlas, book/book. This is the longest asymmetric
  canary trajectory and matches the intended role contrast.
- `bridge/mirror`, `15edfde5...`: chip/hot, spicy/fries, sauce/sauce.
- `mirror/bridge`, `6dc78f91...`: prodigy/racket, genius/sports,
  athlete/athlete.

Gate result: **PASSED**. Concurrency preserved correctness and token
reconciliation. The canary produced longer trajectories than dry, but
it remains too small for the semantic promotion gate.

### Stage 3: Half

- Games: 144 complete, 0 errors
- Calls: 698, all with usage
- Empty/unparseable committed moves: 0
- Both-invalid rounds: 0
- Total tokens: 110,436
- Estimated cost: USD 0.0346131
- Games lasting at least three transitions:
  - `bridge/bridge`: 7/48
  - `mirror/bridge`: 15/48
  - `bridge/mirror`: 21/48

Longest records read:

- `bridge/bridge`, `0b10761f...`: hybrid/ghost through center/center,
  matched in round 6.
- `mirror/bridge`, `5f0d3565...`: bear/cat through stem/stem, matched
  in round 9.
- `mirror/bridge`, `910ecf64...`: pie/bow through lemon/lemon, matched
  in round 7.
- `bridge/mirror`, `0b10761f...`: arm/finger through frame/frame,
  matched in round 9.
- `bridge/mirror`, `def6b8fd...`: cloud/earth through core/core,
  matched in round 9.

Gate result: **PASSED**. The long-game sample improved materially under
asymmetry, but `bridge/bridge` still has only seven games beyond two
transitions. The final semantic threshold remains pending the full
stage.

### Stage 4: Full

- Games: 288 complete, 0 errors
- Calls: 1,365, all with usage
- Empty/unparseable committed moves: 0
- Both-invalid rounds: 0
- Prompt/completion/total tokens: 212,358 / 3,169 / 215,527
- Estimated cost: USD 0.0675102
- Games lasting at least three transitions:
  - `bridge/bridge`: 16/96
  - `mirror/bridge`: 35/96
  - `bridge/mirror`: 41/96

Longest records read:

- `mirror/bridge`, `165e462e...`: star/night through
  shimmer/shimmer, matched in round 10.
- `mirror/bridge`, `5f0d3565...`: bear/cat through stem/stem,
  matched in round 9.
- `bridge/bridge`, `0b10761f...`: hybrid/ghost through center/center,
  matched in round 6.
- `bridge/bridge`, `8d0b34c0...`: bear/bar through earth/earth,
  matched in round 5.
- `bridge/mirror`, `0b10761f...`: arm/finger through frame/frame,
  matched in round 9.
- `bridge/mirror`, `def6b8fd...`: cloud/earth through core/core,
  matched in round 9.

Gate result: **PASSED** for deterministic checks and the minimum
long-game sample. Estimated spend is USD 0.0675, well below the USD 10
ceiling.
