# As One Run: glm53-free-choice-glm-glm-v1

Generated: `2026-12-06T22:17:48.686901+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 261 | - |
| Wins/matches | 261 | - |
| Wins within 16 rounds | 261 | - |
| Match rate within 16 rounds | 100.0% | - |
| Match rate | 100.0% | - |
| Mean rounds | 2.59 | - |

Human baseline: not applicable.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 1354 |
| Prompt tokens | 172,643 |
| Cached prompt tokens | 0 |
| Completion tokens | 32,262 |
| Reasoning tokens | 0 |
| Total tokens | 204,905 |
| Estimated cost | $0.383653 |
| Mean latency | 899.2 ms |
| p95 latency | 1198.6 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Reasoning | Cost |
|---|---:|---:|---:|---:|---:|---:|
| A | 677 | 86,322 | 0 | 16,003 | 0 | $0.191264 |
| B | 677 | 86,321 | 0 | 16,259 | 0 | $0.192389 |

## Repetition spend

| Repetition | Calls | Tokens | Reasoning | Cost |
|---|---:|---:|---:|---:|
| 1 | 456 | 69,423 | 0 | $0.130921 |
| 2 | 444 | 66,981 | 0 | $0.125222 |
| 3 | 454 | 68,501 | 0 | $0.127509 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `free-0082` | ball / sun | 11 | 3,747 | $0.007175 |
| `free-0068` | sun / pizza | 9 | 3,218 | $0.006725 |
| `free-0085` | banana / love | 8 | 2,640 | $0.005064 |
| `free-0063` | sun / apple | 7 | 2,384 | $0.004910 |
| `free-0014` | love / hello | 8 | 2,561 | $0.004782 |

## Pricing

- Player A: ollama-glm-5.3-2026-12-06: $1.400/M input, $0.260/M cached, $4.40/M output
- Player B: ollama-glm-5.3-2026-12-06: $1.400/M input, $0.260/M cached, $4.40/M output
