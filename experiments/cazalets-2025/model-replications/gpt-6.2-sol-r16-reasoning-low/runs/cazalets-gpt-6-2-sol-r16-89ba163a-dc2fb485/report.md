# As One Run: cazalets-gpt-6-2-sol-r16-89ba163a-dc2fb485

Generated: `2026-12-06T07:18:34.835685+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 39 | 39 |
| Wins/matches | 39 | 36 |
| Wins within 16 rounds | 39 | 27 |
| Match rate | 100.0% | 92.3% |
| Mean rounds | 1.28 | - |

Human baseline uses the source status as recorded. 3 source games remain in progress.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 100 |
| Prompt tokens | 12,230 |
| Cached prompt tokens | 0 |
| Completion tokens | 459 |
| Total tokens | 12,689 |
| Estimated cost | $0.029050 |
| Mean latency | 971.6 ms |
| p95 latency | 1327.1 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Cost |
|---|---:|---:|---:|---:|---:|
| A | 50 | 6,115 | 0 | 228 | $0.014510 |
| B | 50 | 6,115 | 0 | 231 | $0.014540 |

## Repetition spend

| Repetition | Calls | Tokens | Cost |
|---|---:|---:|---:|
| 1 | 36 | 4,605 | $0.010546 |
| 2 | 32 | 4,041 | $0.009242 |
| 3 | 32 | 4,043 | $0.009262 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `41148042-1bae-4cf7-99d6-438766047b34` | hot / dog | 4 | 1,074 | $0.002468 |
| `df75d9ee-38ee-40b1-a9de-543032a62790` | hot / hot | 2 | 510 | $0.001164 |
| `df75d9ee-38ee-40b1-a9de-543032a62790` | hot / hot | 2 | 510 | $0.001164 |
| `09ca5422-e460-4a37-90a4-450f32e92f33` | hello / flower | 2 | 510 | $0.001164 |
| `09ca5422-e460-4a37-90a4-450f32e92f33` | hello / flower | 2 | 510 | $0.001164 |

## Pricing

- Player A: openai-gpt-6.2-sol-standard-2026-12-06: $2.000/M input, $0.100/M cached, $10.00/M output
- Player B: openai-gpt-6.2-sol-standard-2026-12-06: $2.000/M input, $0.100/M cached, $10.00/M output
