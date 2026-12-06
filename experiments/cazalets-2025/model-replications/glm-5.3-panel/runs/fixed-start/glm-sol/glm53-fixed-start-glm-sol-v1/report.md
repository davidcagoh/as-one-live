# As One Run: glm53-fixed-start-glm-sol-v1

Generated: `2026-12-06T22:17:52.551417+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 261 | 261 |
| Wins/matches | 258 | 234 |
| Wins within 16 rounds | 258 | 195 |
| Match rate within 16 rounds | 98.9% | 74.7% |
| Match rate | 98.9% | 89.7% |
| Mean rounds | 3.87 | - |

Human baseline uses the source status as recorded. 27 source games remain in progress.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 1502 |
| Prompt tokens | 198,788 |
| Cached prompt tokens | 0 |
| Completion tokens | 26,738 |
| Reasoning tokens | 0 |
| Total tokens | 225,526 |
| Estimated cost | $0.473753 |
| Mean latency | 976.3 ms |
| p95 latency | 1324.0 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Reasoning | Cost |
|---|---:|---:|---:|---:|---:|---:|
| A | 753 | 100,990 | 0 | 23,323 | 0 | $0.244007 |
| B | 749 | 97,798 | 0 | 3,415 | 0 | $0.229746 |

## Repetition spend

| Repetition | Calls | Tokens | Reasoning | Cost |
|---|---:|---:|---:|---:|
| 1 | 481 | 72,211 | 0 | $0.152443 |
| 2 | 534 | 80,355 | 0 | $0.168549 |
| 3 | 487 | 72,960 | 0 | $0.152761 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `44260898-b476-49bc-b78a-0a6270cda90f` | hi / hot | 16 | 5,128 | $0.010633 |
| `1eedc07e-2c63-4f4c-b530-21d9a03eb23b` | pen / good | 16 | 5,172 | $0.010203 |
| `6f258f82-b8b4-4bf8-818b-8013c4fb38dd` | people / free | 16 | 4,960 | $0.010011 |
| `fdc6f6ed-f8d3-4639-b2e1-72801e8c1ac7` | sushi / magic | 13 | 4,108 | $0.008771 |
| `1c2e3821-63b1-4f67-995d-6b11ae60340d` | fire / garden | 13 | 4,029 | $0.008412 |

## Pricing

- Player A: ollama-glm-5.3-2026-12-06: $1.400/M input, $0.260/M cached, $4.40/M output
- Player B: openai-gpt-6.2-sol-standard-2026-12-06: $2.000/M input, $0.100/M cached, $10.00/M output
