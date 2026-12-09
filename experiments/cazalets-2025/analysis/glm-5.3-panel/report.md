# GLM-5.3 As One Panel

Status: exploratory. This report is not evidence of general LLM superiority or a universal model ranking.

Ten arms cover five GLM-containing dyads under free choice and fixed start. Each arm contains 87 units times three repetitions. The source cap is 16 total rounds including starting words.

## Panel outcomes

Rates and timing use all 261 units per arm; errors are censored at 16 rounds. Complete-case rates are in `summary.json`.

| Arm | Units | Errors | Matches | Match rate (95% Wilson) | Capped mean | Median | Round-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| free-choice-glm-glm | 261 | 0 | 261 | 100.0% (98.5%, 100.0%) | 2.59 | 2.0 | 42 (16.1%) |
| free-choice-sol-glm | 261 | 1 | 259 | 99.2% (97.2%, 99.8%) | 3.72 | 3.0 | 3 (1.1%) |
| free-choice-glm-sol | 261 | 0 | 261 | 100.0% (98.5%, 100.0%) | 3.67 | 3.0 | 0 (0.0%) |
| free-choice-deepseek-glm | 261 | 0 | 260 | 99.6% (97.9%, 99.9%) | 4.01 | 4.0 | 26 (10.0%) |
| free-choice-glm-deepseek | 261 | 0 | 261 | 100.0% (98.5%, 100.0%) | 3.42 | 3.0 | 26 (10.0%) |
| fixed-start-glm-glm | 261 | 0 | 261 | 100.0% (98.5%, 100.0%) | 2.89 | 2.0 | 12 (4.6%) |
| fixed-start-sol-glm | 261 | 0 | 259 | 99.2% (97.2%, 99.8%) | 3.58 | 3.0 | 12 (4.6%) |
| fixed-start-glm-sol | 261 | 0 | 258 | 98.9% (96.7%, 99.6%) | 3.87 | 3.0 | 12 (4.6%) |
| fixed-start-deepseek-glm | 261 | 0 | 261 | 100.0% (98.5%, 100.0%) | 4.18 | 3.0 | 12 (4.6%) |
| fixed-start-glm-deepseek | 261 | 0 | 261 | 100.0% (98.5%, 100.0%) | 4.28 | 3.0 | 12 (4.6%) |

## Corrected fixed-start context

These rows exclude the four identical supplied starts and retain 83 games per repetition (249 units per arm).

| Arm | Units | Matches | Match rate | Mean rounds | Median |
|---|---:|---:|---:|---:|---:|
| fixed-start-glm-glm | 249 | 249 | 100.0% | 2.98 | 2.0 |
| fixed-start-sol-glm | 249 | 247 | 99.2% | 3.71 | 3.0 |
| fixed-start-glm-sol | 249 | 246 | 98.8% | 4.01 | 3.0 |
| fixed-start-deepseek-glm | 249 | 249 | 100.0% | 4.33 | 3.0 |
| fixed-start-glm-deepseek | 249 | 249 | 100.0% | 4.44 | 3.0 |

## Existing baselines

| Population | Units | Match rate | Rounds summary |
|---|---:|---:|---:|
| Human free choice | 87 | 74.7% | 7.64 |
| Sol / Sol free choice | 261 | 100.0% | 1.79 |
| DeepSeek / DeepSeek free choice | 261 | 100.0% | 1.85 |
| Sol / DeepSeek free choice | 260 | 99.2% | 4.39 |
| DeepSeek / Sol free choice | 261 | 100.0% | 3.60 |
| Sol / Sol corrected fixed start | 249 | 100.0% | 2.28 |
| DeepSeek / DeepSeek corrected fixed start | 83 | 100.0% | 2.67 |
| Sol / DeepSeek corrected fixed start | 249 | 100.0% | 4.49 |
| DeepSeek / Sol corrected fixed start | 249 | 100.0% | 4.40 |
| Human fixed start | 83 | 73.5% | 5.07 among wins |

## Free-choice timing versus human

Positive differences mean more capped rounds than the human baseline. Intervals are fixed-seed percentile bootstrap intervals and remain exploratory.

| Arm | Difference | 95% bootstrap CI |
|---|---:|---:|
| free-choice-glm-glm | -5.05 | [-6.27, -3.87] |
| free-choice-sol-glm | -3.92 | [-5.17, -2.74] |
| free-choice-glm-sol | -3.97 | [-5.21, -2.76] |
| free-choice-deepseek-glm | -3.63 | [-4.89, -2.41] |
| free-choice-glm-deepseek | -4.23 | [-5.48, -3.03] |

## Free-choice first words

Counts pool both seats across 261 games. The pair and seat-specific distributions are in `summary.json`.

| Arm | Distinct words | Distinct pairs | Most common words |
|---|---:|---:|---|
| free-choice-glm-glm | 37 | 121 | apple (162), water (81), sun (51), hello (41), love (21) |
| free-choice-sol-glm | 37 | 80 | ocean (107), apple (89), sunflower (84), water (31), moon (27) |
| free-choice-glm-sol | 35 | 74 | ocean (108), apple (96), sunflower (74), moon (32), sun (31) |
| free-choice-deepseek-glm | 40 | 63 | ocean (171), apple (168), hello (31), water (29), sun (23) |
| free-choice-glm-deepseek | 33 | 59 | ocean (188), apple (153), water (28), sun (25), hello (23) |

## Token spend

The panel made **16,343 calls**, used **2,398,903 tokens**, and cost **$4.006513**.

| Arm | Calls | Prompt | Cached | Completion | Tokens | Cost |
|---|---:|---:|---:|---:|---:|---:|
| free-choice-glm-glm | 1354 | 172,643 | 0 | 32,262 | 204,905 | $0.383653 |
| free-choice-sol-glm | 1920 | 246,958 | 0 | 28,166 | 275,124 | $0.567233 |
| free-choice-glm-sol | 1919 | 247,389 | 0 | 26,711 | 274,100 | $0.561537 |
| free-choice-deepseek-glm | 2105 | 270,252 | 62 | 29,838 | 300,090 | $0.355829 |
| free-choice-glm-deepseek | 1791 | 227,839 | 8 | 23,620 | 251,459 | $0.293678 |
| fixed-start-glm-glm | 986 | 127,280 | 0 | 33,351 | 160,631 | $0.324936 |
| fixed-start-sol-glm | 1349 | 177,290 | 0 | 24,865 | 202,155 | $0.427331 |
| fixed-start-glm-sol | 1502 | 198,788 | 0 | 26,738 | 225,526 | $0.473753 |
| fixed-start-deepseek-glm | 1679 | 219,766 | 86 | 27,497 | 247,263 | $0.302921 |
| fixed-start-glm-deepseek | 1738 | 228,825 | 124 | 28,825 | 257,650 | $0.315642 |

## Spend by model

| Model | Calls | Prompt | Cached | Completion | Tokens | Cost |
|---|---:|---:|---:|---:|---:|---:|
| deepseek-v4.1-flash | 3677 | 465,790 | 280 | 8,708 | 474,498 | $0.150104 |
| glm-5.3 | 9323 | 1,222,152 | 0 | 257,934 | 1,480,086 | $2.845922 |
| gpt-6.2-sol | 3343 | 429,088 | 0 | 15,231 | 444,319 | $1.010486 |

## Preserved exceptions

- `free-choice-sol-glm` has 1 preserved error record; it remains a strict-gate failure and is censored at 16 rounds in the all-unit estimate.

## Limits

- This panel is exploratory and was not a preregistered confirmatory comparison.
- Free choice and fixed start answer different protocol questions.
- The historical human interface and source population differ from the LLM harness.
- Three repetitions estimate stochasticity but are not independent source pairs.
