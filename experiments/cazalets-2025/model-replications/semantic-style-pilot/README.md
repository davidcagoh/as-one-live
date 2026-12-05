# Semantic Style Pilot

This study tests whether mirror/bridge role asymmetry changes semantic
convergence style under the frozen
[semantic-dyad preregistration](../../../../docs/preregistration-semantic-dyad.md).

## Allocation

- Input: 193 validated human-GPT-4o sequences
- Deduplicated held-out pairs: 190
- Selected: 32, stratified 16 each by visibility
- Reserved: 158

Files:

- `data/pilot-pairs.json`
- `data/pilot-pairs.manifest.json`

## Arms

- `bridge/bridge`
- `mirror/bridge`
- `bridge/mirror`

Each arm uses three stochastic repetitions per starting pair.

## Staged Execution

The exact run IDs and predeclared gates are in
[the staged evidence record](../../../../.staged-eval/semantic-dyad-pilot-v1.md).
Run each arm sequentially. Dry and canary use `--repetition-limit 1`;
later stages omit it so the same run resumes the remaining repetitions.

```bash
python3 -m as_one.batch run \
  --pairs-file experiments/cazalets-2025/model-replications/semantic-style-pilot/data/pilot-pairs.json \
  --results-root experiments/cazalets-2025/model-replications/semantic-style-pilot/runs \
  --limit 2 --repetitions 3 --repetition-limit 1 --workers 1 \
  --player-a-policy bridge --player-b-policy bridge \
  --stage-label dry
```

Repeat the command for `mirror/bridge` and `bridge/mirror`. Increase
`--limit` to 10 for canary, 16 with all repetitions for half, and 32
with all repetitions for full.

## Outputs

- `runs/<run-id>/manifest.json`
- `runs/<run-id>/results/`
- `runs/<run-id>/summary.json`
- `runs/<run-id>/per_game.csv`
- `runs/<run-id>/report.md`

## Completed Pilot

All 288 games matched. The staged checks found no API errors, no missing
usage records, and no both-invalid rounds.

| Arm | Mean rounds | Tokens | Estimated cost |
|---|---:|---:|---:|
| `bridge/bridge` | 1.68 | 49,951 | $0.015670 |
| `mirror/bridge` | 2.49 | 77,314 | $0.024207 |
| `bridge/mirror` | 2.84 | 88,262 | $0.027633 |

Total estimated spend: **$0.067510** for 1,365 calls and 215,527
tokens.

Cross-embedding analysis is under
[`../../../analysis/semantic-dyads/`](../../../analysis/semantic-dyads/).
Outcome and spend aggregation is under
[`analysis/report.md`](analysis/report.md).

The frozen promotion rule did not pass. C2 remains exploratory and
weakened; see the
[pilot decision](../../../../docs/evidence/2026-12-05-semantic-dyad-pilot-decision.md).
