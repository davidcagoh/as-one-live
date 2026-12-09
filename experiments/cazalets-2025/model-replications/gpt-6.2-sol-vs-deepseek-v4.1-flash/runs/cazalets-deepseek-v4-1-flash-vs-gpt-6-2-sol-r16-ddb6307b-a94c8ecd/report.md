# As One Run: cazalets-deepseek-v4-1-flash-vs-gpt-6-2-sol-r16-ddb6307b-a94c8ecd

Generated: `2026-12-09T04:16:53.433000+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 159 | 159 |
| Wins/matches | 159 | 141 |
| Wins within 16 rounds | 159 | 123 |
| Match rate within 16 rounds | 100.0% | 77.4% |
| Match rate | 100.0% | 88.7% |
| Mean rounds | 4.40 | - |

Human baseline uses the source status as recorded. 18 source games remain in progress.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 1090 |
| Prompt tokens | 141,136 |
| Cached prompt tokens | 0 |
| Completion tokens | 3,787 |
| Reasoning tokens | 0 |
| Total tokens | 144,923 |
| Estimated cost | $0.188727 |
| Mean latency | 786.4 ms |
| p95 latency | 1214.6 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Reasoning | Cost |
|---|---:|---:|---:|---:|---:|---:|
| A | 550 | 70,361 | 0 | 1,341 | 0 | $0.022717 |
| B | 540 | 70,775 | 0 | 2,446 | 0 | $0.166010 |

## Repetition spend

| Repetition | Calls | Tokens | Reasoning | Cost |
|---|---:|---:|---:|---:|
| 1 | 353 | 47,187 | 0 | $0.061560 |
| 2 | 341 | 44,944 | 0 | $0.058591 |
| 3 | 396 | 52,792 | 0 | $0.068576 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `1c2e3821-63b1-4f67-995d-6b11ae60340d` | fire / garden | 14 | 3,926 | $0.005133 |
| `4a7bc677-4617-4900-bf74-3de8ba1e95ae` | happy / rebel | 14 | 3,822 | $0.004954 |
| `b8fd482b-e3c3-45f0-8188-52ee2a9599bf` | sushi / movie | 11 | 2,912 | $0.003840 |
| `87c3d560-e9ae-4f81-ad67-d142d086a9bc` | dog / blue | 11 | 3,057 | $0.003817 |
| `08637c26-01ec-4bdc-b3fe-f3c8465fd900` | robot / star | 11 | 3,028 | $0.003783 |

## Pricing

- Player A: ollama-deepseek-v4.1-flash-2026-12-06: $0.300/M input, $0.006/M cached, $1.20/M output
- Player B: openai-gpt-6.2-sol-standard-2026-12-06: $2.000/M input, $0.100/M cached, $10.00/M output
