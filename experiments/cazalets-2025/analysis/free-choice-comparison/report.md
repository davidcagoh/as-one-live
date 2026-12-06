# Human and Model As One Comparison

Status: exploratory. This report is not evidence of general LLM superiority.

The protocol-aligned comparison uses free first words. It reports match probability within 16 total rounds and capped match timing, with nonmatches censored at 16.

## Human versus free-choice models

| Population | Valid units | Matches | Match rate (95% Wilson) | Capped mean | Capped median |
|---|---:|---:|---:|---:|---:|
| Human | 87 | 65 | 74.7% (64.7%, 82.7%) | 7.64 | 6.0 |
| Sol / Sol | 261 | 261 | 100.0% (98.5%, 100.0%) | 1.79 | 2.0 |
| DeepSeek / DeepSeek | 261 | 261 | 100.0% (98.5%, 100.0%) | 1.85 | 2.0 |
| Sol / DeepSeek | 260 | 258 | 99.2% (97.2%, 99.8%) | 4.39 | 3.0 |
| DeepSeek / Sol | 261 | 261 | 100.0% (98.5%, 100.0%) | 3.60 | 3.0 |

## Timing contrast

Positive differences mean the model took more capped rounds than the human baseline; negative differences mean fewer.

| Model arm | Difference versus human | 95% bootstrap CI |
|---|---:|---:|
| Sol / Sol | -5.85 | [-7.03, -4.68] |
| DeepSeek / DeepSeek | -5.79 | [-6.97, -4.62] |
| Sol / DeepSeek | -3.25 | [-4.51, -2.00] |
| DeepSeek / Sol | -4.05 | [-5.26, -2.85] |

## Mixing model players

| Contrast | Slots | Mean difference | 95% bootstrap CI |
|---|---:|---:|---:|
| sol_deepseek_minus_sol_self | 87 | 2.60 | [2.16, 3.06] |
| deepseek_sol_minus_deepseek_self | 87 | 1.74 | [1.42, 2.07] |
| sol_a_minus_deepseek_a | 87 | 0.79 | [0.25, 1.36] |

## Fixed-start context

Fixed-start results are context only because models receive the humans' observed first-word pair instead of choosing first words.

| Fixed-start arm | Units | Matches | Mean total rounds |
|---|---:|---:|---:|
| Sol / Sol | 249 | 249 | 2.28 |
| Sol / DeepSeek | 90 | 90 | 4.66 |
| DeepSeek / Sol | 90 | 90 | 4.41 |

## Interpretation

- This is exploratory evidence that the tested models matched far more often and sooner than the historical human games under free choice and the 16-round cap.
- Breaking identical-model symmetry slows free-choice play: mixed Sol/DeepSeek took 2.60 more capped rounds than Sol self-play; DeepSeek/Sol took 1.74 more than DeepSeek self-play.
- Sol in seat A was slower than DeepSeek in seat A by 0.79 capped rounds in the paired slot comparison.
- These results are not evidence of general LLM superiority. The player, prompt, historical human interface, and source population differ; no confirmatory held-out panel has been run.

## Robustness and limits

- Sol/DeepSeek has one preserved protocol error. Complete-case results are primary; treating it as censored changes valid units from 260 to 261 without changing matches.
- Three stochastic repetitions are averaged within each model slot for paired model contrasts.
- Human rounds are censored at 16 to match the frozen game cap.
- Fixed-start and free-choice families are not interchangeable.
