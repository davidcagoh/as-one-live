# free-choice-deepseek-deepseek-v1

## Stage 1: dry

- Size: 7 units; one repetition; one worker.
- Gate: all required schema, completeness, token-usage, parse, invalid-round,
  error, and cost checks must pass.
- Measured: 7/7 complete, 7/7 matches, 30 decisions, mean 2.143 submitted
  rounds, 0 unparseable, 0 both-invalid rounds, cost `$0.001142`.
- Gate result: PASS.

Manual records read:

- `001`: `sun`/`hello` converged through `night`/`night`.
- `002`: first words already equal, source round 1 match.
- `003`: `apple`/`ocean` then `blue`/`blue`.
- `004`: `sun`/`table` then `light`/`light`.

No empty, looping, or invalid traces were observed.

## Stage 2: canary

- Size: 13 slots times 3 repetitions, 39 cumulative units; 3 workers.
- Measured: 39/39 complete, 39/39 matches, 154 decisions, mean 1.974
  submitted rounds, 0 unparseable, 0 both-invalid rounds, cost `$0.005876`.
- Gate result: PASS.
- Manual records: `009/r01` reached `juice`/`juice` in 2 rounds; `011/r01`
  followed a semantic chain to `cranberry`/`cranberry` in 5 rounds;
  `004/r02` reached `cake`/`cake` in 4 rounds.

## Stage 3: half

- Size: 44 slots times 3 repetitions, 132 cumulative units; all four arms
  ran concurrently with 3 workers per arm.
- First gate attempt: FAILED token coverage because one recovered HTTP 502
  transport attempt had no provider usage.
- Fix: `4f80760` measures token coverage over successful responses and keeps
  transport errors as a separate count. A successful response without usage
  still fails.
- Re-run gate result: PASS. 132/132 complete, 132/132 matches, 482 successful
  decisions plus 1 recovered transport error, mean 1.826 submitted rounds,
  0 unparseable, 0 both-invalid rounds, cost `$0.018367`.
- Manual records: `020/r01` reached `sky`/`sky`; `030/r02` reached
  `smoothie`/`smoothie`; `044/r03` opened equal and matched in round 1.

## Stage 4: full

- Size: 87 slots times 3 repetitions, 261 cumulative units; 3 workers.
- Measured: 261/261 complete, 261/261 matches, 968 successful decisions plus
  1 recovered transport error, mean 1.854 submitted rounds, 0 unparseable,
  0 both-invalid rounds, cost `$0.036916`.
- Gate result: PASS.
- Manual records: `045/r01` reached `blue`/`blue`; `070/r02` reached
  `acorn`/`acorn`; `087/r01` reached `sky`/`sky`.
