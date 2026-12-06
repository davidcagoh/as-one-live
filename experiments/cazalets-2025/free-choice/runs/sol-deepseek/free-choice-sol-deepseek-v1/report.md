# As One Run: free-choice-sol-deepseek-v1

Generated: `2026-12-06T19:16:54.721803+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 260 | - |
| Wins/matches | 258 | - |
| Wins within 16 rounds | 258 | - |
| Match rate within 16 rounds | 99.2% | - |
| Match rate | 99.2% | - |
| Mean rounds | 4.39 | - |

Human baseline: not applicable.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 2298 |
| Prompt tokens | 297,684 |
| Cached prompt tokens | 0 |
| Completion tokens | 7,944 |
| Reasoning tokens | 0 |
| Total tokens | 305,628 |
| Estimated cost | $0.399655 |
| Mean latency | 816.3 ms |
| p95 latency | 1270.3 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Reasoning | Cost |
|---|---:|---:|---:|---:|---:|---:|
| A | 1142 | 149,754 | 0 | 5,254 | 0 | $0.352048 |
| B | 1156 | 147,930 | 0 | 2,690 | 0 | $0.047607 |

## Repetition spend

| Repetition | Calls | Tokens | Reasoning | Cost |
|---|---:|---:|---:|---:|
| 1 | 779 | 104,414 | 0 | $0.136352 |
| 2 | 781 | 104,506 | 0 | $0.136088 |
| 3 | 738 | 96,708 | 0 | $0.127216 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `free-0052` | ocean / apple | 16 | 5,103 | $0.006437 |
| `free-0070` | ocean / apple | 16 | 5,000 | $0.006313 |
| `free-0016` | ocean / apple | 16 | 4,759 | $0.006166 |
| `free-0077` | ocean / apple | 14 | 4,606 | $0.005629 |
| `free-0087` | ocean / apple | 14 | 4,139 | $0.005370 |

## Pricing

- Player A: openai-gpt-6.2-sol-standard-2026-12-06: $2.000/M input, $0.100/M cached, $10.00/M output
- Player B: ollama-deepseek-v4.1-flash-2026-12-06: $0.300/M input, $0.006/M cached, $1.20/M output
