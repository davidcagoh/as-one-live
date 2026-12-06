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
