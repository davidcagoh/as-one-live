# Sol–DeepSeek Exploratory Full-Panel Results

## Status

All amended stages passed their technical gates. This is exploratory
evidence, not a confirmatory test.

The run reused the original three-game dry records, then completed the
canary, half, and full stages under
[Exploratory Amendment 1](exploratory-amendment-1.md).

## Final arm results

| Orientation | Games | Matches | Draws | Mean rounds | Median | Calls | Cost (USD) | Latency mean |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Sol A / DeepSeek B | 96 | 96 | 0 | 3.552 | 2 | 689 | 0.120019 | 731.9 ms |
| DeepSeek A / Sol B | 96 | 95 | 1 | 3.448 | 2 | 681 | 0.118333 | 719.1 ms |
| **Combined** | **192** | **191** | **1** | - | - | **1,370** | **0.238351** | **725.5 ms** |

The only non-match was the `hot`/`hot` repetition with DeepSeek in
seat A. Every result had a complete schema and provider usage record.
There were no errors, both-invalid rounds, or unparseable successful
responses.

## Stage stability

These are cumulative stage totals:

| Orientation | Stage | Games | Matches | Mean rounds | Median | Cost (USD) |
|---|---|---:|---:|---:|---:|---:|
| Sol A / DeepSeek B | Canary | 15 | 15 | 4.333 | 4 | 0.022967 |
| Sol A / DeepSeek B | Half | 48 | 48 | 4.000 | 3 | 0.068052 |
| Sol A / DeepSeek B | Full | 96 | 96 | 3.552 | 2 | 0.120019 |
| DeepSeek A / Sol B | Canary | 15 | 14 | 4.000 | 3 | 0.021684 |
| DeepSeek A / Sol B | Half | 48 | 47 | 3.375 | 2 | 0.057767 |
| DeepSeek A / Sol B | Full | 96 | 95 | 3.448 | 2 | 0.118333 |

The estimates were noisy in the small tranches and stabilized as the
sample expanded. Full-stage latency remained below 1.3 s p95 in both
orientations.

## Identical versus mixed players

For the same 32 starting pairs, with each pair treated as one
cluster across its three repetitions:

| Condition | Mean rounds | Match rate |
|---|---:|---:|
| Sol self-play, first 32 pairs | 1.302 | 100.0% |
| Mixed Sol/DeepSeek, both orientations | 3.500 | 99.5% |

The paired increase in mean rounds was **2.198**, with a fixed-seed
percentile bootstrap 95% interval of **[1.641, 2.766]**. Cross-model
play was slower in 28/32 pairs, faster in 0, and equal in 4.

This is the clearest exploratory signal: breaking identical-model
symmetry preserves matching but makes both agents take materially more
rounds to find the same word.

## Seat orientation

Treating each starting pair as the resampling unit, the paired mean
rounds difference for Sol-A minus DeepSeek-A was **0.104 rounds**,
with bootstrap 95% interval **[-0.604, 0.823]**.

Sol-A was slower on 15 pairs, faster on 11, and equal on 6. The largest
pair-level differences were:

| Pair | Sol A / DeepSeek B | DeepSeek A / Sol B | Difference |
|---|---:|---:|---:|
| `dog` / `hello` | 5.67 | 1.00 | +4.67 |
| `hop` / `dog` | 4.33 | 8.67 | -4.33 |
| `hot` / `hot` | 3.00 | 7.00 | -4.00 |
| `love` / `model` | 6.67 | 3.00 | +3.67 |

Seat assignment strongly changes individual trajectories, but this
panel does not show a reliable aggregate advantage for either seat.

## Token and latency ownership

| Model | Calls | Prompt | Completion | Reasoning | Total tokens | Cost (USD) | Latency mean |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-6.2 Sol | 674 | 89,368 | 3,045 | 0 | 92,413 | 0.209186 | 978.3 ms |
| DeepSeek-V4.1-Flash | 696 | 90,394 | 1,706 | 0 | 92,100 | 0.029165 | 480.8 ms |

The two models used almost identical total token counts. Sol cost about
7.2 times more under the frozen prices and was about twice as slow.
Every provider call reported zero reasoning tokens.

## Interpretation

- The mixed-model condition does not collapse: 191/192 games matched.
- Breaking symmetry approximately doubles pair-level convergence time.
- The effect is strongly heterogeneous across starting pairs and seat
  assignments.
- There is no aggregate evidence in this panel that either model has a
  reliable seat advantage.
- The original self-play speed is therefore a property of the
  identical-player control, not a general speed of As One play.

## Limits

- Exploratory: the behavioral gate was intentionally separated from the
  technical gate after observing the dry result.
- Only two model configurations and 32 source pairs are included.
- Three repetitions estimate within-condition stochasticity but are not
  independent source pairs.
- Provider defaults differ in temperature and reasoning controls.
- Human comparisons remain contextual; no confirmatory human-versus-
  model effect is established here.
