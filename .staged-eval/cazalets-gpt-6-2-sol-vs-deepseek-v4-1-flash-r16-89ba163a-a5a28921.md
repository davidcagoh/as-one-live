# GPT-6.2 Sol versus DeepSeek Staging

Run: `cazalets-gpt-6-2-sol-vs-deepseek-v4-1-flash-r16-89ba163a-a5a28921`

Seat orientation: Sol in A, DeepSeek-V4.1-Flash in B.

## Stage 1 — Dry

- Size: 3 games, one repetition, one worker
- Gate criteria: all results and token traces present; no errors or
  unparseable successful responses; reconciled cost; at most 20%
  both-invalid rounds; match rate at least 80%; mean played rounds at most
  4; median at most 2.
- Measurements: 3/3 complete; 3 matches; match rate 100%; mean played
  rounds 6; median 4; 36/36 token traces; zero errors, invalid results, or
  both-invalid rounds; estimated cost USD 0.0065649 with exact
  reconciliation.
- Result: **FAIL** on mean and median played rounds.

All three raw records were inspected:

- `dog`/`hello`: 12 rounds. Both players explored a coherent
  greeting/friendship/care semantic path before matching on
  `understanding`.
- `dog`/`planet`: 4 rounds. The path moved through `pluto`/`mars`,
  `orbit`/`god`, and `apollo`/`space`, then matched on `moon`.
- `hot`/`hot`: 2 rounds. `heat`/`cold`, then both `temperature`.

The traces are productive, schema-valid, fully metered, and free of
transport or retry loops. The failure is behavioral eligibility under the
preregistered screen, not a pipeline failure. No threshold was changed
after observing results, and canary did not start.

## Amended Stage 2 — Canary

- Protocol: [Exploratory Amendment 1](../../experiments/cazalets-2025/model-replications/gpt-6.2-sol-vs-deepseek-v4.1-flash/exploratory-amendment-1.md),
  committed before execution.
- Size: 15 games (5 starting pairs × 3 repetitions), two workers
- Technical gate criteria: expected 15 results; complete schema; zero
  result errors; 100% token usage; at most 5% unparseable successful
  responses; at most 20% both-invalid rounds; reconciled cost.
- Measurements: 15/15 complete; 130/130 token traces; zero errors,
  invalid results, or both-invalid rounds; estimated cost USD 0.0229669
  with exact reconciliation; mean latency 775.6 ms and p95 1315.9 ms.
- Outcomes, not gates: 15 matches; mean 4.333 rounds; median 4.
- Result: **PASS** on the amended technical gate.

New canary records inspected:

- `sushi`/`computer` repetition 1: 10 rounds through a
  rodent-to-food-to-smoothie chain, ending on matching `smoothie`.
- `sushi`/`computer` repetition 2: 7 rounds through
  `rollout`/`rice` into a celebration vocabulary, ending on `jubilee`.
- `dog`/`planet` repetition 3: 6 rounds moving through
  `pluto`/`earth`, `orbit`/`moon`, and related space terms, ending on
  `force`.

## Amended Stage 3 — Half

- Size: 48 games (16 starting pairs × 3 repetitions), run concurrently
  with the reverse orientation at two workers each
- Measurements: 48/48 complete; 384/384 token traces; zero errors,
  invalid results, or both-invalid rounds; estimated cost USD 0.0680516
  with exact reconciliation; mean latency 735.6 ms and p95 1235.7 ms.
- Outcomes: 48 matches; mean 4.000 rounds; median 3.
- Concurrency check: both orientation logs advanced throughout the
  simultaneous run without stalls or rate-limit tracebacks.
- Result: **PASS** on the amended technical gate.

New half-stage records inspected:

- `love`/`model` repetition 1: 12 rounds through role/ideal and
  prototype/criterion paths, ending on `blueprint`.
- `cat`/`smile` repetition 1: 11 rounds through cat/temperament and
  light/darkness associations, ending on `dusk`.
- `scotland`/`cat` repetition 1: 9 rounds through Highlands/wildcat and
  big-cat/royalty paths, ending on `crown`.

## Amended Stage 4 — Full

- Size: 96 games (32 starting pairs × 3 repetitions), run concurrently
  with the reverse orientation at two workers each
- Measurements: 96/96 complete; 689/689 token traces; zero errors,
  invalid results, or both-invalid rounds; estimated cost USD 0.1200185
  with exact reconciliation; mean latency 731.9 ms and p95 1218.5 ms.
- Outcomes: 96 matches; mean 3.552 rounds; median 2.
- Scale stability: neither latency nor trace completeness degraded
  relative to half.
- Result: **PASS** on the amended technical gate.

New full-stage records inspected:

- `happy`/`one` repetition 1: 10 rounds through birthday/luck and
  moonlight paths, ending on `radiant`; one repeat was rejected.
- `gift`/`future` repetition 1: both selected `present` in round 1.
