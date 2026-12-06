# As One Run: free-choice-deepseek-deepseek-v1

Generated: `2026-12-06T19:16:54.259058+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 261 | - |
| Wins/matches | 261 | - |
| Wins within 16 rounds | 261 | - |
| Match rate within 16 rounds | 100.0% | - |
| Match rate | 100.0% | - |
| Mean rounds | 1.85 | - |

Human baseline: not applicable.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 969 |
| Prompt tokens | 114,994 |
| Cached prompt tokens | 0 |
| Completion tokens | 2,015 |
| Reasoning tokens | 0 |
| Total tokens | 117,009 |
| Estimated cost | $0.036916 |
| Mean latency | 924.8 ms |
| p95 latency | 1383.9 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Reasoning | Cost |
|---|---:|---:|---:|---:|---:|---:|
| A | 485 | 57,497 | 0 | 1,006 | 0 | $0.018456 |
| B | 484 | 57,497 | 0 | 1,009 | 0 | $0.018460 |

## Repetition spend

| Repetition | Calls | Tokens | Reasoning | Cost |
|---|---:|---:|---:|---:|
| 1 | 299 | 35,972 | 0 | $0.011344 |
| 2 | 356 | 43,137 | 0 | $0.013619 |
| 3 | 314 | 37,900 | 0 | $0.011953 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `free-0011` | moon / apple | 5 | 1,249 | $0.000399 |
| `free-0061` | ocean / apple | 5 | 1,247 | $0.000397 |
| `free-0084` | apple / sun | 5 | 1,246 | $0.000395 |
| `free-0030` | ocean / apple | 4 | 986 | $0.000316 |
| `free-0021` | apple / hello | 4 | 985 | $0.000314 |

## Pricing

- Player A: ollama-deepseek-v4.1-flash-2026-12-06: $0.300/M input, $0.006/M cached, $1.20/M output
- Player B: ollama-deepseek-v4.1-flash-2026-12-06: $0.300/M input, $0.006/M cached, $1.20/M output
