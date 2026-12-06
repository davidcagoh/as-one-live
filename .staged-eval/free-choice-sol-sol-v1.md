# free-choice-sol-sol-v1

## Stage 1: dry

- Size: 7 units; one repetition; one worker.
- Gate: all required schema, completeness, token-usage, parse, invalid-round,
  error, and cost checks must pass.
- Measured: 7/7 complete, 7/7 matches, 24 decisions, mean 1.714 submitted
  rounds, 0 unparseable, 0 both-invalid rounds, cost `$0.006982`.
- Gate result: PASS.

Manual records read:

- `001`: `ocean`/`sunflower` then `starfish`/`starfish`.
- `002`: `moon`/`river` then `tide`/`tide`.
- `003`: `ocean`/`sunflower`, `starfish`/`sun`, then `star`/`star`.
- `004`: `ocean`/`moon` then `tide`/`tide`.
- `005`: first words already equal, source round 1 match.

No empty, looping, or invalid traces were observed.

## Stage 2: canary

- Size: 13 slots times 3 repetitions, 39 cumulative units; 3 workers.
- Measured: 39/39 complete, 39/39 matches, 138 decisions, mean 1.769
  submitted rounds, 0 unparseable, 0 both-invalid rounds, cost `$0.040072`.
- Gate result: PASS.
- Manual records: `009/r01`, `010/r01`, and `012/r03` all opened with equal
  `ocean`/`ocean` first words and matched in source round 1.

## Stage 3: half

- Size: 44 slots times 3 repetitions, 132 cumulative units; all four arms
  ran concurrently with 3 workers per arm.
- Measured: 132/132 complete, 132/132 matches, 500 decisions, mean 1.894
  submitted rounds, 0 unparseable, 0 both-invalid rounds, cost `$0.145278`.
- Gate result: PASS.
- Manual records: `020/r01` reached `marine`/`marine`; `031/r03` reached
  `flow`/`flow`; `044/r03` reached `floating`/`floating`.

## Stage 4: full

- Size: 87 slots times 3 repetitions, 261 cumulative units; 3 workers.
- Measured: 261/261 complete, 261/261 matches, 936 decisions, mean 1.793
  submitted rounds, 0 unparseable, 0 both-invalid rounds, cost `$0.271802`.
- Gate result: PASS.
- Manual records: `045/r01` and `070/r01` opened with equal
  `ocean`/`ocean`; `087/r01` reached `beach`/`beach` in 2 rounds.
