# GPT-6.2 Sol Self-Play Pilot

Staged behavioral replication of the DeepSeek self-play sanity baseline.

- Dataset: Cazalets human-generated first-word pairs
- Initialization: fixed source pair, 16-round cap
- Players: `gpt-6.2-sol` in both seats
- Prompt: identical/default As One prompt
- Decoding: reasoning `low`; temperature omitted; 2,048 maximum
  completion tokens; storage disabled
- Repetitions: three per starting pair
- Stage targets: 7, 39, 132, and 261 games
- Spend cap: USD 15

Progression requires complete v2 decision traces, full provider-usage
coverage, reconciled cost, at most 5% empty/unparseable successful
responses, at most 20% both-invalid played rounds, no unrecovered API
errors, and manual review of raw records. The behavioral replication
screen requires at least 80% matches, mean played rounds no greater
than 4, and median played rounds no greater than 2.

Run with `--players-config players.json`. Preserve the same run ID
across all four stages.

| Stage | `--limit` | `--repetition-limit` | Games |
|---|---:|---:|---:|
| Dry | 7 | 1 | 7 |
| Canary | 13 | 3 | 39 |
| Half | 44 | 3 | 132 |
| Full | 87 | 3 | 261 |

Every invocation must also include `--max-estimated-cost-usd 15`.

## Latest Completed Run

[`cazalets-gpt-6-2-sol-r16-89ba163a-dc2fb485`](runs/cazalets-gpt-6-2-sol-r16-89ba163a-dc2fb485/report.md)

- 261/261 games matched; no draws, invalid actions, retries, or errors
- 667 provider calls and 84,942 total tokens
- Provider-reported reasoning tokens: 0
- Estimated spend: USD 0.193332
- Mean/p95 latency: 893.5 ms / 1,131.5 ms
- Replication screen: PASS; see the
  [gate record](replication-gate.md)
