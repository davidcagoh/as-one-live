# Semantic Dyad Embedding Sensitivity

- Beads task: `aso-o32.6.10.3`
- Date: 2026-12-05
- Claim: C2, convergence style depends on the dyad
- Status after this analysis: **exploratory and weakened**

## Analysis

The same 16-round-censored trajectories were analyzed with:

- source-compatible `word2vec-google-news-300`;
- source-compatible `glove-wiki-gigaword-100`;
- `sentence-transformers/all-MiniLM-L6-v2`, revision
  `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`.

Exact word matches were assigned distance zero. Exact static-vector
lookup was primary; multi-token averaging was a labelled sensitivity
analysis. Outcomes are in
`experiments/cazalets-2025/analysis/semantic-dyads/`.

## Human-human versus human-GPT-4o

The preregistered direction is positive: human-human pairs retain more
semantic separation immediately before a terminal match.

| Embedding | Mode | Human-human n | Human-bot n | Difference | 95% CI |
|---|---|---:|---:|---:|---:|
| Word2Vec | exact | 28 | 92 | 0.101 | [-0.062, 0.311] |
| Word2Vec | fallback | 31 | 94 | 0.072 | [-0.077, 0.266] |
| GloVe | exact | 30 | 103 | 0.237 | [-0.006, 0.621] |
| GloVe | fallback | 33 | 105 | 0.199 | [-0.024, 0.540] |
| MiniLM | exact | 34 | 106 | 0.134 | [0.043, 0.229] |

All point estimates have the registered sign. Only MiniLM has a
95% interval excluding zero. The promotion rule requires at least two
embeddings with such intervals, so the current evidence does **not**
meet the promotion threshold.

## Human-human versus DeepSeek bridge self-play

| Embedding | Mode | Human-human n | DeepSeek n | Difference | 95% CI |
|---|---|---:|---:|---:|---:|
| Word2Vec | exact | 28 | 9 | 0.087 | [-0.132, 0.350] |
| GloVe | exact | 30 | 9 | 0.104 | [-0.242, 0.530] |
| MiniLM | exact | 34 | 10 | 0.140 | [-0.020, 0.316] |

Only ten or fewer DeepSeek trajectories survive the three-transition
and vocabulary gates. This comparison is underpowered and must not be
reported as evidence of a stable LLM style.

## Coverage

- Word2Vec exact retained 73-94% of game trajectories by population.
- GloVe exact retained 87-94%.
- MiniLM retained 100%.
- Human-bot evidence remains an independent observational replication,
  not a controlled replay of the GPT-4o interaction.

## Decision

Keep C2 exploratory. The mirror/bridge pilot is still justified because
it creates longer, controlled LLM trajectories and breaks identical
symmetry. Promotion waits for that pilot, source-embedding replication,
and the preregistered match-length and spend gates.

## Reproduction

```bash
python3 -m as_one.analysis.dyad_trajectories --embedding all --mode both
```
