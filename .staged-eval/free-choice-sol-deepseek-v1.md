# free-choice-sol-deepseek-v1

## Stage 1: dry

- Size: 7 units; one repetition; one worker.
- Gate: all required schema, completeness, token-usage, parse, invalid-round,
  error, and cost checks must pass.
- Measured: 7/7 complete, 7/7 matches, 74 decisions, mean 5.143 submitted
  rounds, 0 unparseable, 0 both-invalid rounds, cost `$0.012568`.
- Gate result: PASS.

Manual records read:

- `001`: `ocean`/`hello` then `wave`/`wave`.
- `002`: 10 total rounds; B retried two already-used `banana` responses and
  then continued to `blanket`/`blanket`.
- `003`: `ocean`/`sun` converged through a 7-step semantic chain to
  `well`/`well`.
- `004`: `lantern`/`ocean` then `lighthouse`/`light`, then
  `beacon`/`beacon`.

The invalid-word retry path was exercised and preserved in the trace.

## Stage 2: canary

- Size: 13 slots times 3 repetitions, 39 cumulative units; 3 workers.
- Measured: 39/39 complete, 39/39 matches, 308 decisions, mean 3.923
  submitted rounds, 0 unparseable, 0 both-invalid rounds, cost `$0.052669`.
- Gate result: PASS.
- Manual records: `004/r02` converged after 11 rounds to `froth`/`froth`;
  `003/r03` reached `seasoning`/`seasoning` after 9 rounds; `006/r03`
  reached `signal`/`signal` after 8 rounds. Traces stayed valid and
  non-looping.

## Stage 3: half

- Size: 44 slots times 3 repetitions, 132 cumulative units; all four arms
  ran concurrently with 3 workers per arm.
- Measured: 132/132 complete, 131/132 matches, 1208 decisions, mean 4.561
  submitted rounds, 0 unparseable, 0 both-invalid rounds, cost `$0.209358`.
- Gate result: PASS.
- Manual records: `016/r03` reached 16 total rounds without a match;
  `025/r02` reached `ice`/`ice` after 11 rounds; `041/r01` reached
  `coconut`/`coconut` after 11 rounds.

## Stage 4: full

- Size: 87 slots times 3 repetitions, 261 cumulative units; 3 workers.
- Measured: 260/261 complete; 258 matches and 2 draws among complete records;
  one error; 2307 successful decisions, mean 4.392 submitted rounds, cost
  `$0.399655`.
- Gate result: FAIL, frozen failure preserved. `free-0063/r01` returned
  `jack` from `Jack-o'-lantern` after the word was already used, then repeated
  the same parsed word for all three invalid retries. No harness fix applies;
  the protocol stopped that unit.
- Manual records: `052/r02` matched at the round cap; `077/r02` reached
  `beach`/`beach` after 14 rounds; `063/r01` is the preserved invalid-retry
  failure described above.
