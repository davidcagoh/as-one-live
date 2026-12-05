# Model Replication: Cazalets Starting Pairs

## Evidence Status

This completed run is a **harness sanity baseline**, not evidence of
general LLM As One ability. See
[the audit](../../../../docs/evidence/2026-12-05-cazalets-deepseek-sanity-baseline.md)
for limitations and the conditions required for substantive inference.

## Configuration

- Input: `../../human-baseline/data/human-first-word-pairs.json`
- Games: all 87 source records, keyed by `gameId`
- Players: two identical `deepseek-v4.1-flash` LLM players
- Provider: Ollama Cloud, `https://ollama.com/v1`
- Temperature: `1.0`
- Reasoning effort: `none`
- Round cap: 16
- Max tokens per move: 2048
- Retries: 3 for transient API failures
- Invalid-word retries: 3, with the rejected response supplied as feedback
- Estimated spend guard: $5
- Selection order: SHA-256 of `gameId`, ascending

Ollama reports thinking levels `false`, `low`, `high`, and `max` for
this model. The replication sends `reasoning_effort: "none"` so every
move returns a final word without spending an unbounded reasoning
budget. Temperature `1.0` is still sent explicitly.

## Run

The `.env` file in the project root supplies `OLLAMA_API_KEY`.

```bash
# Stage 1
python3 -m as_one.batch run --limit 7 --workers 1 --stage-label dry

# Stage 2
python3 -m as_one.batch run --limit 11 --workers 4 --stage-label canary

# Stage 3
python3 -m as_one.batch run --limit 44 --workers 4 --stage-label half

# Stage 4
python3 -m as_one.batch run --limit 87 --workers 4 --stage-label full
```

Each stage resumes the same run id and skips complete per-game JSON
records. The dataset hash and configuration are recorded in the
manifest; changing either requires a new run id.

## Outputs

Results are written under `runs/<run-id>/`:

- `results/`: one atomic JSON record per game
- `manifest.json`: dataset, configuration, and stable game ordering
- `run.log`: progressive execution log
- `per_game.csv`: game-level moves, rounds, tokens, cost, and latency
- `summary.json`: aggregate outcomes and token analytics
- `report.md`: human-readable final report

Estimated cost uses the current Ollama Cloud list prices:
$0.30/M input, $0.006/M cached input, and $1.20/M output tokens.

## Latest Completed Run

[`cazalets-deepseek-v4-1-flash-r16-t1.0-89ba163a-ae0fc9a6`](runs/cazalets-deepseek-v4-1-flash-r16-t1.0-89ba163a-ae0fc9a6/report.md)

- 87/87 games matched; no draws or errors
- 289 LLM calls
- 36,096 total tokens
- Estimated spend: $0.0114489
- Mean/p95 latency: 607.6 ms / 1,027.2 ms
