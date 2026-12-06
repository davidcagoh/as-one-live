# GPT-6.2 Sol versus DeepSeek Pilot

This study breaks identical-model symmetry using the first 32 pairs in
the frozen SHA-256 `gameId` ordering.

- Arms: `gpt-6.2-sol`/`deepseek-v4.1-flash` and the reverse seat order
- Repetitions: three per starting pair and orientation
- Combined stage targets: 6, 30, 96, and 192 games
- Spend cap: USD 10 total

Each orientation has its own run ID because player order is part of run
identity. Use `players-gpt-deepseek.json` and
`players-deepseek-gpt.json`; do not merge the run directories.

For each orientation, run these pair limits and repetition limits:

| Stage | `--limit` | `--repetition-limit` | Games this orientation |
|---|---:|---:|---:|
| Dry | 3 | 1 | 3 |
| Canary | 5 | 3 | 15 |
| Half | 16 | 3 | 48 |
| Full | 32 | 3 | 96 |

Use a USD 5 cap on each orientation run; the combined two-orientation
cap is USD 10. The harness cap applies per run, so the operator must
check both run summaries before advancing. Every invocation must
include `--max-estimated-cost-usd 5`.

The analysis compares paired starting-pair outcomes by orientation and
asks whether fast convergence survives breaking identical-model
symmetry. GLM is not run until the post-pilot human decision.
