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
