# Sol–DeepSeek Dry Decision

## Decision status

No GLM run. The frozen cross-model protocol stopped at its dry behavioral
gate. The dry evidence is sufficient to reject the assumption that the
identical-model convergence speed automatically survives model swapping,
but it is not sufficient to estimate a cross-model effect.

The remaining choice is whether to run a larger **exploratory** sweep
under a new, explicitly recorded protocol amendment. It is a human
director decision because the original behavioral threshold was fixed
before these observations.

## Measured results

| Orientation | Games | Matches | Draws | Mean rounds | Median | Calls | Tokens | Cost (USD) | Latency mean |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Sol A / DeepSeek B | 3 | 3 | 0 | 6.000 | 4 | 36 | 5,042 | 0.006565 | 780.2 ms |
| DeepSeek A / Sol B | 3 | 2 | 1 | 7.333 | 5 | 46 | 6,842 | 0.008530 | 729.9 ms |
| **Combined** | **6** | **5** | **1** | - | - | **82** | **11,884** | **0.015095** | **752.0 ms** |

All 82 provider calls had complete usage. Prompt usage was 11,606
tokens, completion usage was 278, and provider-reported reasoning usage
was 0. There were no API errors, result errors, or both-invalid rounds.
Two repeated words were rejected and successfully retried.

The dry gate required at least 80% matches, mean rounds no greater than
4, and median rounds no greater than 2. Both orientations failed the
round thresholds; the DeepSeek-A orientation also failed match rate.

## Paired starting pairs

| Starting pair | Sol A / DeepSeek B | DeepSeek A / Sol B | Difference |
|---|---:|---:|---:|
| `dog` / `hello` | 12 rounds, match | 1 round, match | 11 rounds |
| `dog` / `planet` | 4 rounds, match | 5 rounds, match | 1 round |
| `hot` / `hot` | 2 rounds, match | 16 rounds, draw | 14 rounds |

The direction of model assignment changed the convergence path
substantially. Most notably, with Sol in A, `hot`/`hot` reached
`temperature` in round 2; with DeepSeek in A, the same pair immediately
split into `cold` versus `heat` and remained unabsorbed through round 16.

## Trace interpretation

- Sol-A / DeepSeek-B `dog`/`hello`: the players explored coherent but
  complementary greeting, affection, care, and understanding chains
  before matching on `understanding` in round 12.
- DeepSeek-A / Sol-B `dog`/`hello`: both selected `greeting` immediately.
- Sol-A / DeepSeek-B `dog`/`planet`: `pluto`/`mars`,
  `orbit`/`god`, `apollo`/`space`, then both `moon`.
- DeepSeek-A / Sol-B `dog`/`planet`: both maintained a space path and
  matched on `station` in round 5.
- Sol-A / DeepSeek-B `hot`/`hot`: `heat`/`cold`, then both
  `temperature`.
- DeepSeek-A / Sol-B `hot`/`hot`: opposite first moves (`cold` and
  `heat`) led into parallel temperature/stability vocabularies without
  an exact shared word before the cap.

These traces are productive searches, not repetition or parsing
failures. The failed behavioral gate is therefore an experimental
result, not a reason to regenerate the same run.

## Token ownership

| Model | Calls | Prompt | Completion | Reasoning | Total tokens | Cost (USD) | Latency mean |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-6.2 Sol | 40 | 5,703 | 180 | 0 | 5,883 | 0.013206 | 1,007.3 ms |
| DeepSeek-V4.1-Flash | 42 | 5,903 | 98 | 0 | 6,001 | 0.001889 | 508.9 ms |

Sol used slightly fewer tokens but cost about seven times more because
of the frozen OpenAI output price. DeepSeek had lower latency. Token
counts are not a proxy for model quality.

## Options

1. **Recommended: amend and run exploratory full panel.** Keep technical
   gates unchanged, move match rate and rounds from eligibility to
   outcomes, preregister the 32-pair exploratory analysis, and do not
   label it confirmatory. Then decide on GLM.
2. **Pause the model-panel path.** Use the six dry games as a qualitative
   symmetry-breaking observation and return to trajectory/statistical
   design without more API spend.
3. **Add GLM immediately.** Not recommended: it would compound an
   underpowered, post-gate deviation and make model comparisons harder
   to interpret.

## What cannot be claimed

- No estimate of human-versus-model effect from these six games.
- No general claim that one model is better at As One.
- No claim that seat orientation has a population-level effect.
- No evidence that changing the original gate after seeing the result
  preserves confirmatory status.
