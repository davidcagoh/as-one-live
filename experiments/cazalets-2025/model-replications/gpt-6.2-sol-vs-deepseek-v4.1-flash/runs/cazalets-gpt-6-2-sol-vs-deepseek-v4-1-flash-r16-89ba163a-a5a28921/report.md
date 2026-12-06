# As One Run: cazalets-gpt-6-2-sol-vs-deepseek-v4-1-flash-r16-89ba163a-a5a28921

Generated: `2026-12-06T14:37:31.934233+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 48 | 48 |
| Wins/matches | 48 | 42 |
| Wins within 16 rounds | 48 | 33 |
| Match rate within 16 rounds | 100.0% | 68.8% |
| Match rate | 100.0% | 87.5% |
| Mean rounds | 4.00 | - |

Human baseline uses the source status as recorded. 6 source games remain in progress.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 384 |
| Prompt tokens | 50,484 |
| Cached prompt tokens | 0 |
| Completion tokens | 1,358 |
| Reasoning tokens | 0 |
| Total tokens | 51,842 |
| Estimated cost | $0.068052 |
| Mean latency | 735.6 ms |
| p95 latency | 1235.7 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Reasoning | Cost |
|---|---:|---:|---:|---:|---:|---:|
| A | 192 | 25,592 | 0 | 883 | 0 | $0.060014 |
| B | 192 | 24,892 | 0 | 475 | 0 | $0.008038 |

## Repetition spend

| Repetition | Calls | Tokens | Reasoning | Cost |
|---|---:|---:|---:|---:|
| 1 | 176 | 24,635 | 0 | $0.032230 |
| 2 | 108 | 14,138 | 0 | $0.018628 |
| 3 | 100 | 13,069 | 0 | $0.017194 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `e11a4425-d182-46b0-8fd1-39a2186f001b` | love / model | 12 | 3,586 | $0.004678 |
| `b00d6863-d05e-43bc-9082-c7275886090c` | dog / hello | 12 | 3,504 | $0.004554 |
| `5e8c5288-e18f-435f-9e41-979b71936764` | cat / smile | 11 | 3,207 | $0.004205 |
| `9087a2c3-b7d8-4c38-b3ab-933efa0d66a0` | sushi / computer | 10 | 2,842 | $0.003707 |
| `9fc2af40-7b6e-495e-a77c-649a79906d76` | scotland / cat | 9 | 2,661 | $0.003475 |

## Pricing

- Player A: openai-gpt-6.2-sol-standard-2026-12-06: $2.000/M input, $0.100/M cached, $10.00/M output
- Player B: ollama-deepseek-v4.1-flash-2026-12-06: $0.300/M input, $0.006/M cached, $1.20/M output
