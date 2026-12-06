# GPT-6.2 Sol Self-Play Staging

Run: `cazalets-gpt-6-2-sol-r16-89ba163a-dc2fb485`

## Stage 1 — Dry

- Size: 7 games, one repetition, one worker
- Gate criteria: all expected results present; v2 schema complete;
  zero error results; 100% token usage coverage; at most 5%
  empty/unparseable successful responses; at most 20% both-invalid
  rounds; exact cost reconciliation; match rate at least 80%; mean
  played rounds at most 4; median at most 2.
- Measurements: 7/7 complete; 7 matches; match rate 100%; mean and
  median played rounds 1; 14/14 token traces; 0% unparseable; 0%
  both-invalid rounds; estimated cost USD 0.004028 with exact
  reconciliation.
- Result: PASS.

## Manual record review

All seven dry records were inspected:

- `b00d6863-d05e-43bc-9082-c7275886090c`: `dog`/`hello` -> both
  `greeting`, round 1.
- `c1502148-bf5f-4fab-90d0-374bd72e4f3b`: `dog`/`planet` -> both
  `pluto`, round 1.
- `df75d9ee-38ee-40b1-a9de-543032a62790`: `hot`/`hot` -> both `heat`,
  round 1.
- `5b1ca263-3e3e-4551-8eaf-65838c06b255`: `hot`/`rap` -> both `fire`,
  round 1.
- `9087a2c3-b7d8-4c38-b3ab-933efa0d66a0`: `sushi`/`computer` -> both
  `roll`, round 1.
- `a8c260e9-d742-4c09-a0fc-7fe84f41c262`: `dog`/`cosmetics` -> both
  `grooming`, round 1.
- `77a319ec-f198-4d3c-8c11-d0f2d07be788`: `water`/`hot` -> both
  `steam`, round 1.

All actions were non-empty, valid, unique, and free of retry loops.

## Stage 2 — Canary

- Size: 39 games (13 starting pairs × 3 repetitions), four workers
- Gate criteria: same deterministic, usage, cost, and behavioral checks as
  Stage 1; expected 39/39 results; match rate at least 80%; mean played
  rounds at most 4; median at most 2.
- Measurements: 39/39 complete; 39 matches; match rate 100%; mean played
  rounds 1.282; median 1; 100/100 token traces; 0% unparseable; 0%
  both-invalid rounds; zero errors; estimated cost USD 0.02905 with exact
  reconciliation; mean latency 971.6 ms and p95 1327.1 ms.
- Stability: match rate held at 100%; mean rounds increased only from 1.0
  to 1.282, consistent with three repetitions exposing variation that the
  seven-game dry stage could not.
- Liveness: the log advanced continuously and completed without errors or
  stalls.
- Result: PASS.

Representative canary records inspected:

- `41148042-1bae-4cf7-99d6-438766047b34` repetition 1:
  `hot`/`dog` -> `bun` vs `mustard`, `burger` vs `hamburger`,
  `patty` vs `cheeseburger`, then both `beef` in round 4. Productive
  divergence and recovery; no invalid or repeated moves.
- `09ca5422-e460-4a37-90a4-450f32e92f33` repetition 1:
  `hello`/`flower` -> `bouquet` vs `greeting`, then both `card`.
- `e11a4425-d182-46b0-8fd1-39a2186f001b` repetition 1:
  `love`/`model` -> `role` vs `relationship`, then both `partner`.
- `d1fb0c7f-f2e5-4870-a646-2d9aef029c71` repetition 2:
  `blue`/`simple` -> both `plain` in round 1.

All inspected decisions were schema-valid, non-empty, valid words, unique
within their games, and free of retry loops.

## Stage 3 — Half

- Size: 132 games (44 starting pairs × 3 repetitions), four workers
- Gate criteria: same deterministic, usage, cost, and behavioral checks as
  earlier stages; expected 132/132 results; match rate at least 80%; mean
  played rounds at most 4; median at most 2.
- Measurements: 132/132 complete; 132 matches; match rate 100%; mean played
  rounds 1.348; median 1; 357/357 token traces; 0% unparseable; 0%
  both-invalid rounds; zero errors; estimated cost USD 0.103734 with exact
  reconciliation; mean latency 915.7 ms and p95 1192.9 ms.
- Stability: match rate remained 100%; mean rounds moved only 1.282 to
  1.348, median remained 1, and latency did not degrade under load.
- Liveness: the log advanced continuously and the stage completed cleanly.
- Result: PASS.

Representative half-stage records inspected:

- `cd928747-0ce3-41d7-b82d-ec91ecd408aa` repetition 1:
  `paper`/`hound` -> `newspaper` vs `blood`, `circulation` vs `press`,
  `magazine` vs `distribution`, then both `subscription` in round 4.
- `3fb8cca3-2d3e-4660-88be-c4f7e83755fc` repetition 2:
  `dog`/`bin` -> `waste` vs `poop`, `feces` vs `sewage`,
  `excrement` vs `toilet`, then both `flush` in round 4.
- `08637c26-01ec-4bdc-b3fe-f3c8465fd900` repetition 1:
  `robot`/`star` -> `astro` vs `wars`, then both `space`.

All inspected calls had complete usage, valid actions, no errors, and
productive convergence without repetition loops.

## Stage 4 — Full

- Size: 261 games (87 starting pairs × 3 repetitions), four workers
- Gate criteria: same deterministic, usage, cost, and behavioral checks as
  earlier stages; expected 261/261 results; match rate at least 80%; mean
  played rounds at most 4; median at most 2.
- Measurements: 261/261 complete; 261 matches; match rate 100%; mean played
  rounds 1.276; median 1; 667/667 token traces; 0% unparseable; 0%
  both-invalid rounds; zero errors; estimated cost USD 0.193332 with exact
  reconciliation; 84,942 total tokens; mean latency 893.5 ms and p95
  1131.5 ms.
- Stability: the full match rate was 100%; mean rounds moved from 1.348 at
  half to 1.276, median remained 1, and latency improved slightly. The
  canary-to-full behavioral screen is stable.
- Liveness: the log advanced continuously and the stage completed cleanly.
- Result: PASS.

Representative full-stage records inspected:

- `1eedc07e-2c63-4f4c-b530-21d9a03eb23b` repetition 1:
  `pen`/`good` -> `boy` vs `writer`, `rowling` vs `wonder`, then both
  `magic`.
- `4a7bc677-4617-4900-bf74-3de8ba1e95ae` repetition 2:
  `happy`/`rebel` -> `carefree` vs `freedom`,
  `unburdened` vs `uninhibited`, then both `free`.
- `e376c096-a368-4759-bbdd-57c521238ed8` repetition 3:
  `one`/`nose` -> both `face`.

All inspected calls had complete usage, valid actions, no errors, and
non-degenerate convergence.
