# As One Run: glm53-fixed-start-glm-deepseek-v1

Generated: `2026-12-06T22:25:11.842342+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 261 | 261 |
| Wins/matches | 261 | 234 |
| Wins within 16 rounds | 261 | 195 |
| Match rate within 16 rounds | 100.0% | 74.7% |
| Match rate | 100.0% | 89.7% |
| Mean rounds | 4.28 | - |

Human baseline uses the source status as recorded. 27 source games remain in progress.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 1738 |
| Prompt tokens | 228,825 |
| Cached prompt tokens | 124 |
| Completion tokens | 28,825 |
| Reasoning tokens | 0 |
| Total tokens | 257,650 |
| Estimated cost | $0.315642 |
| Mean latency | 725.8 ms |
| p95 latency | 1226.6 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Reasoning | Cost |
|---|---:|---:|---:|---:|---:|---:|
| A | 861 | 115,621 | 0 | 26,643 | 0 | $0.279099 |
| B | 877 | 113,204 | 124 | 2,182 | 0 | $0.036543 |

## Repetition spend

| Repetition | Calls | Tokens | Reasoning | Cost |
|---|---:|---:|---:|---:|
| 1 | 571 | 84,481 | 0 | $0.102750 |
| 2 | 619 | 92,093 | 0 | $0.113728 |
| 3 | 548 | 81,076 | 0 | $0.099163 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `b5c3df59-4f57-4a95-bbc8-998e04170198` | chair / potato | 13 | 4,266 | $0.006543 |
| `08637c26-01ec-4bdc-b3fe-f3c8465fd900` | robot / star | 14 | 5,312 | $0.006330 |
| `fdc6f6ed-f8d3-4639-b2e1-72801e8c1ac7` | sushi / magic | 14 | 4,177 | $0.004856 |
| `7ffc5e8a-6bab-4f08-a9eb-6876c49ed777` | happy / one | 14 | 4,338 | $0.004800 |
| `7c1007d1-1ccc-4c91-92db-1213ab809f91` | leg / shoes | 13 | 3,903 | $0.004767 |

## Pricing

- Player A: ollama-glm-5.3-2026-12-06: $1.400/M input, $0.260/M cached, $4.40/M output
- Player B: ollama-deepseek-v4.1-flash-2026-12-06: $0.300/M input, $0.006/M cached, $1.20/M output
