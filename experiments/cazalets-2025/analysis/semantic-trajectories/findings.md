# Exploratory Cazalets Semantic Trajectories

Embedding model: `sentence-transformers/all-MiniLM-L6-v2`
Revision: `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`
Human games: 87
DeepSeek games: 87

This analysis is exploratory and descriptive. Semantic distance is not treated as a validated performance metric.

## Bootstrap summaries

| Population | Metric | Mean | Median | 95% CI |
|---|---|---:|---:|---:|
| deepseek | rounds | 2.6437 | 2.0000 | [2.4023, 2.9310] |
| deepseek | initial_distance | 0.6555 | 0.6797 | [0.6177, 0.6890] |
| deepseek | mean_distance | 0.3703 | 0.3702 | [0.3450, 0.3936] |
| deepseek | terminal_distance | 0.0000 | 0.0000 | [0.0000, 0.0000] |
| deepseek | normalized_reduction | 0.9540 | 1.0000 | [0.9080, 0.9885] |
| deepseek | mirroring_a_mean | 0.5798 | 0.6058 | [0.5503, 0.6091] |
| deepseek | mirroring_b_mean | 0.5922 | 0.6285 | [0.5648, 0.6185] |
| deepseek | balancing_a_mean | 0.4913 | 0.4980 | [0.4693, 0.5142] |
| deepseek | balancing_b_mean | 0.5007 | 0.5036 | [0.4771, 0.5242] |
| human | rounds | 10.1379 | 5.0000 | [6.7583, 14.7147] |
| human | initial_distance | 0.6555 | 0.6797 | [0.6188, 0.6879] |
| human | mean_distance | 0.4880 | 0.5296 | [0.4535, 0.5193] |
| human | terminal_distance | 0.0735 | 0.0000 | [0.0288, 0.1242] |
| human | normalized_reduction | 0.8450 | 1.0000 | [0.7560, 0.9197] |
| human | mirroring_a_mean | 0.5403 | 0.5534 | [0.5110, 0.5670] |
| human | mirroring_b_mean | 0.5463 | 0.5616 | [0.5215, 0.5702] |
| human | balancing_a_mean | 0.4550 | 0.4843 | [0.4366, 0.4732] |
| human | balancing_b_mean | 0.4580 | 0.4656 | [0.4400, 0.4766] |

## Shuffled-partner controls

Human null mean distance: 0.5452

DeepSeek null mean distance: 0.4941

## Interpretation

Observed pair distance is below the shuffled-partner reference for both populations: human 0.4880 versus 0.5452, and DeepSeek 0.3703 versus 0.4941. This indicates genuine within-game coordination rather than only global word-frequency geometry.

The trajectory shapes differ. Median distance at normalized game-time bins:

| Population | 0.0 | 0.2 | 0.4 | 0.6 | 0.8 | 1.0 |
|---|---:|---:|---:|---:|---:|---:|
| Human | 0.680 | 0.632 | 0.607 | 0.560 | 0.576 | 0.000 |
| DeepSeek | 0.680 | 0.585 | 0.446 | 0.300 | 0.150 | 0.000 |

DeepSeek trajectories decline progressively. Human pairs often remain semantically separated until the final exact-match round. DeepSeek games are also much shorter on average (2.64 versus 10.14 rounds), and the DeepSeek run is symmetric reasoning-off self-play. The comparison is descriptive, not evidence that one policy converges better.

Human games recorded as won have mean distance 0.4679 and mean reduction 0.9487. The nine in-progress sequences have mean distance 0.6619, terminal distance 0.7109, and negative average normalized reduction. Mean distance correlates with rounds for both populations (human won games 0.656; DeepSeek 0.588), while normalized reduction is a weak predictor (0.197 and 0.114).

## Metric Recommendation

**Include semantic distance as a secondary trajectory diagnostic, not as a primary performance metric.**

Use trajectory shape and shuffled controls alongside match probability, time-to-convergence, invalid/retry rates, and cost. Report fixed-round, normalized-time, and pre-match distances separately. Do not collapse them into one composite score.

Before confirmatory use, replicate this analysis with a source-compatible static embedding model. MiniLM embeds isolated words contextually, which is useful for rapid exploration but not equivalent to the Word2Vec/GloVe analysis used by the source study. Human exact matches make terminal distance tautologically zero; future analyses should emphasize progress before matching, nonmatch terminal distance, and trajectory shape.

Seed: `20251205`. Shuffle repetitions: 100. Bootstrap repetitions: 1000.

## Static-Embedding Follow-up

The preregistered cross-embedding comparison is in
[semantic-dyads](../semantic-dyads/). Under a common 16-round cap and
exact-match zeroing, human-human-minus-human-GPT-4o terminal-collapse
differences retain the expected positive sign under Word2Vec, GloVe, and
MiniLM. Only MiniLM's 95% interval excludes zero, so C2 remains
exploratory and fails the current promotion threshold.
