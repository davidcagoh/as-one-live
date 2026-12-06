# DeepSeek versus GPT-6.2 Sol Staging

Run: `cazalets-deepseek-v4-1-flash-vs-gpt-6-2-sol-r16-89ba163a-49b8b52b`

Seat orientation: DeepSeek-V4.1-Flash in A, Sol in B.

## Stage 1 — Dry

- Size: 3 games, one repetition, one worker
- Gate criteria: all results and token traces present; no errors or
  unparseable successful responses; reconciled cost; at most 20%
  both-invalid rounds; match rate at least 80%; mean played rounds at most
  4; median at most 2.
- Measurements: 3/3 complete; 2 matches and 1 draw; match rate 66.7%;
  mean played rounds 7.333; median 5; 46/46 token traces; zero errors and
  zero invalid results; estimated cost USD 0.0085296 with exact
  reconciliation.
- Result: **FAIL** on match rate, mean played rounds, and median played
  rounds.

All three raw records were inspected:

- `dog`/`hello`: 1 round. Both players selected `greeting`.
- `dog`/`planet`: 5 rounds. The path moved through
  `earth`/`pluto`, `moon`/`orbit`, `gravity`/`satellite`, and
  `space`/`orbital`, then matched on `station`.
- `hot`/`hot`: draw at the 16-round cap. The players explored a coherent
  temperature/stability path. Two invalid repeats occurred:
  A attempted `mild` in round 5 and `uniform` in round 16; both were
  rejected as already used and successfully retried.

The draw is a valid game outcome, not a schema, transport, or accounting
failure. It demonstrates that breaking identical-model symmetry changes
convergence behavior. No threshold was changed after observing results,
and canary did not start.

## Amended Stage 2 — Canary

- Protocol: [Exploratory Amendment 1](../../experiments/cazalets-2025/model-replications/gpt-6.2-sol-vs-deepseek-v4.1-flash/exploratory-amendment-1.md),
  committed before execution.
- Size: 15 games (5 starting pairs × 3 repetitions), two workers
- Technical gate criteria: expected 15 results; complete schema; zero
  result errors; 100% token usage; at most 5% unparseable successful
  responses; at most 20% both-invalid rounds; reconciled cost.
- Measurements: 15/15 complete; 123/123 token traces; zero errors and
  zero invalid results; estimated cost USD 0.0216835 with exact
  reconciliation; mean latency 723.6 ms and p95 1134.8 ms.
- Outcomes, not gates: 14 matches, 1 draw; mean 4.000 rounds; median 3.
- Result: **PASS** on the amended technical gate.

New canary records inspected:

- `hot`/`hot` repetition 1: valid 16-round draw following divergent
  temperature and stability vocabularies.
- `dog`/`planet` repetition 2: 9 rounds through a space/Saturn path,
  ending on matching `probe`.
- `sushi`/`computer` repetition 2: 6 rounds through table/stone
  associations, ending on matching `marble`.

## Amended Stage 3 — Half

- Size: 48 games (16 starting pairs × 3 repetitions), run concurrently
  with the reverse orientation at two workers each
- Measurements: 48/48 complete; 334/334 token traces; zero errors and
  zero invalid results; estimated cost USD 0.0577666 with exact
  reconciliation; mean latency 715.1 ms and p95 1144.7 ms.
- Outcomes: 47 matches, 1 draw; mean 3.375 rounds; median 2.
- Concurrency check: both orientation logs advanced throughout the
  simultaneous run without stalls or rate-limit tracebacks.
- Result: **PASS** on the amended technical gate.

New half-stage records inspected:

- `hello`/`flower` repetition 1: 11 rounds through tropical/flower
  associations into ocean vocabulary, ending on `ocean`; three repeats
  were rejected and retried.
- `dog`/`star` repetition 2: 9 rounds through night/sky into a
  fairy-tale phrase, ending on `before`; two repeats were rejected.
- `love`/`model` repetition 2: 5 rounds through beauty/role and royalty
  associations, ending on `king`.

## Amended Stage 4 — Full

- Size: 96 games (32 starting pairs × 3 repetitions), run concurrently
  with the reverse orientation at two workers each
- Measurements: 96/96 complete; 681/681 token traces; zero errors and
  zero invalid results; estimated cost USD 0.1183329 with exact
  reconciliation; mean latency 719.1 ms and p95 1154.9 ms.
- Outcomes: 95 matches, 1 draw; mean 3.448 rounds; median 2.
- Scale stability: neither latency nor trace completeness degraded
  relative to half.
- Result: **PASS** on the amended technical gate.

New full-stage records inspected:

- `hop`/`dog` repetition 3: 14 rounds through jump/elastic and
  wheel/vehicle associations, ending on `vehicle`; one repeat was
  rejected.
- `hello`/`cold` repetition 1: 12 rounds from ice/snowflake to
  design/diagram, ending on `diagram`.
- `dog`/`tired` repetition 1: 11 rounds from sleepy/nap through
  vacation/break, ending on `continue`; one repeat was rejected.
