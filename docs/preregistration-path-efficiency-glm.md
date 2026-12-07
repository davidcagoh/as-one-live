# Preregistration: Trajectory-Shape Confirmatory Run (GLM)

Effective: 2026-12-06

This plan is frozen before the GLM run results are read. Confirmatory
results may not substitute a new primary outcome after observing the
data.

Amendment, 2026-12-06, before any GLM run results were read: the exact
model is `glm-5.3` on Ollama Cloud. The original text said GLM without
naming the version; this amendment records the version the run actually
uses. No outcome, primary, or promotion rule is changed.

Amendment, 2026-12-07, after the GLM run results were read:
direction-change count is withdrawn as an outcome. A length-confound
check showed that its apparent difference tracks game length rather
than a higher per-step reversal rate. No direction-change statistic
will be reported or used for promotion. Path efficiency is the sole
primary and carries the path-efficiency claim.

## Research Question

Do LLM and human As One trajectories differ in path efficiency, the
directness of convergence?

The exploratory observations motivating this work are that, on the
existing fixed-start DeepSeek self-play and pilot arms, model
trajectories have higher path efficiency than human trajectories:
models take a more direct path to the match, while humans wander more
relative to net reduction.

## Populations

1. Cazalets English human-human games from source commit
   `034c478f0db8d2e08d03ba4c93acf003008f6ab0`.
2. GLM fixed-start self-play, model `glm-5.3` on Ollama Cloud, from
   the same 87 human starting pairs, three repetitions per pair, 16
   total rounds, temperature `1.0`.

The primary comparison is human-human versus GLM self-play on
fixed-start pairs. GLM free-choice, GLM cross-play with Sol, and GLM
cross-play with DeepSeek are secondary and exploratory for this claim.

## Primary Metric

### Path efficiency

Path efficiency, as defined in `as_one/analysis/semantic.py`:

```text
path_efficiency = net reduction / total variation
```

where distances are normalized by the initial distance, net reduction
is the absolute change from the first to the last round, and total
variation is the sum of absolute round-to-round changes. Higher values
mean a more direct path to the match; lower values mean more wandering
for the same net progress. Path efficiency is a ratio, so it cancels
the embedding's absolute scale.

## Qualifying Games

A game qualifies if it is matched and has at least 4 total rounds.
Games shorter than 4 rounds have no measurable trajectory shape, and
in-progress games have a truncated net reduction, so both are excluded
from the primary comparison. Exclusions are reported by population and
embedding.

## Primary Comparison

The primary contrast is paired by canonical starting pair where both
populations have a qualifying game: GLM self-play minus human-human
mean path efficiency. The preregistered direction is positive: GLM
path efficiency exceeds human path efficiency.

The semantic advance gate requires at least 16 qualifying GLM
self-play games. If fewer qualify, the run is underpowered and cannot
promote the claim, regardless of the intervals.

## Embeddings

The same sequences and exclusions are analyzed with:

- `word2vec-google-news-300`;
- `glove-wiki-gigaword-100`;
- `sentence-transformers/all-MiniLM-L6-v2` revision
  `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`.

Word2Vec and GloVe use exact lowercased lookup for the primary
complete-case analysis. Multi-token/OOV fallback is a labelled
sensitivity analysis, never a silent imputation. Coverage and every
exclusion are reported by population and embedding.

## Statistical Procedure

- Bootstrap seed: `20251205`.
- Bootstrap repetitions: `5000`.
- Paired by canonical starting pair: resample pairs where both
  populations have a qualifying game, preserving all observations for
  a sampled pair.
- Report two-sided 95% confidence intervals for the mean difference
  and the median difference. Do not select a result based on p-value
  crossing.

## Promotion and Falsification

Promote the path-efficiency claim from exploratory to supported only
if the primary passes:

- GLM self-play path efficiency exceeds human-human in the
  preregistered direction, with confidence intervals excluding zero in
  at least two embeddings, and MiniLM not reversing the direction;
- the semantic advance gate passes (at least 16 qualifying GLM games).

If the primary does not pass, retain the path-efficiency claim as
exploratory.

Retain the claim as exploratory or reject it if the pooled effect
disappears, reverses across both source embeddings, is explained by
match timing or game length alone, or is underpowered under the frozen
exclusions.

## Evidence

The final package must include:

- validated human-human dataset and manifest;
- immutable per-game GLM records;
- staged-evaluation evidence records;
- embedding coverage and trajectory tables;
- qualifying-game counts by population and embedding;
- one machine-readable decision record mapping each promotion
  condition to evidence;
- a human-readable report that still labels the claim exploratory
  unless every promotion condition passes.
