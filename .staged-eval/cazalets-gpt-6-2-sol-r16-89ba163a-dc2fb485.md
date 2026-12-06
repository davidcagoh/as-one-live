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
