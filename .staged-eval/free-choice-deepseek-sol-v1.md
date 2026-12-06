# free-choice-deepseek-sol-v1

## Stage 1: dry

- Size: 7 units; one repetition; one worker.
- Gate: all required schema, completeness, token-usage, parse, invalid-round,
  error, and cost checks must pass.
- Measured: 7/7 complete, 7/7 matches, 56 decisions, mean 4.000 submitted
  rounds, 0 unparseable, 0 both-invalid rounds, cost `$0.009449`.
- Gate result: PASS.

Manual records read:

- `001`: `apple`/`ocean` then `blue`/`blue`.
- `002`: `apple`/`ocean`, `blue`/`saltwater`, then `sea`/`sea`.
- `003`: `apple`/`sunshine`, `orange`/`orchard`, `citrus`/`grove`, then
  `lemon`/`lemon`.
- `004`: `apple`/`ocean`, `blue`/`crisp`, then `sky`/`sky`.

No empty, looping, or invalid traces were observed.

## Stage 2: canary

- Size: 13 slots times 3 repetitions, 39 cumulative units; 3 workers.
- Measured: 39/39 complete, 39/39 matches, 264 decisions, mean 3.385
  submitted rounds, 0 unparseable, 0 both-invalid rounds, cost `$0.045253`.
- Gate result: PASS.
- Manual records: `007/r03` converged after 13 rounds to `shade`/`shade`;
  `006/r02` reached `park`/`park` after 8 rounds; `013/r01` reached
  `freeze`/`freeze` after 7 rounds. Traces stayed valid and non-looping.

## Stage 3: half

- Size: 44 slots times 3 repetitions, 132 cumulative units; all four arms
  ran concurrently with 3 workers per arm.
- Measured: 132/132 complete, 132/132 matches, 919 decisions, mean 3.470
  submitted rounds, 0 unparseable, 0 both-invalid rounds, cost `$0.156463`.
- Gate result: PASS.
- Manual records: `018/r03` reached `combustion`/`combustion` after 10
  rounds; `020/r02` reached `compass`/`compass` after 9 rounds; `042/r03`
  reached `time`/`time` after 8 rounds.

## Stage 4: full

- Size: 87 slots times 3 repetitions, 261 cumulative units; 3 workers.
- Measured: 261/261 complete, 261/261 matches, 1885 decisions, mean 3.598
  submitted rounds, 0 unparseable, 0 both-invalid rounds, cost `$0.321705`.
- Gate result: PASS.
- Manual records: `047/r01` reached `brackish`/`brackish` after 10 rounds;
  `052/r02` reached `scallop`/`scallop` after 9 rounds; `087/r02` reached
  `physics`/`physics` after 5 rounds.
