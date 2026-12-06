# As One Run: free-choice-sol-sol-v1

Generated: `2026-12-06T19:16:53.663887+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 261 | - |
| Wins/matches | 261 | - |
| Wins within 16 rounds | 261 | - |
| Match rate within 16 rounds | 100.0% | - |
| Match rate | 100.0% | - |
| Mean rounds | 1.79 | - |

Human baseline: not applicable.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 936 |
| Prompt tokens | 114,976 |
| Cached prompt tokens | 0 |
| Completion tokens | 4,185 |
| Reasoning tokens | 0 |
| Total tokens | 119,161 |
| Estimated cost | $0.271802 |
| Mean latency | 913.7 ms |
| p95 latency | 1165.0 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Reasoning | Cost |
|---|---:|---:|---:|---:|---:|---:|
| A | 468 | 57,488 | 0 | 2,096 | 0 | $0.135936 |
| B | 468 | 57,488 | 0 | 2,089 | 0 | $0.135866 |

## Repetition spend

| Repetition | Calls | Tokens | Reasoning | Cost |
|---|---:|---:|---:|---:|
| 1 | 328 | 41,805 | 0 | $0.095362 |
| 2 | 288 | 36,586 | 0 | $0.083396 |
| 3 | 320 | 40,770 | 0 | $0.093044 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `free-0083` | sunflower / ocean | 5 | 1,354 | $0.003108 |
| `free-0014` | sunflower / ocean | 4 | 1,049 | $0.002394 |
| `free-0041` | ocean / sunflower | 4 | 1,049 | $0.002394 |
| `free-0031` | ocean / moon | 4 | 1,031 | $0.002342 |
| `free-0053` | ocean / moon | 4 | 1,031 | $0.002342 |

## Pricing

- Player A: openai-gpt-6.2-sol-standard-2026-12-06: $2.000/M input, $0.100/M cached, $10.00/M output
- Player B: openai-gpt-6.2-sol-standard-2026-12-06: $2.000/M input, $0.100/M cached, $10.00/M output
