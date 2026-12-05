# Preregistration: Semantic Dyad Validation

Effective: 2026-12-05

This plan is frozen before the mirror/bridge pilot. Confirmatory results
may not substitute a new primary outcome after observing the data.

## Research Question

Does semantic convergence style depend on dyad composition after
accounting for when the match occurs?

The exploratory observation motivating this work is that
human-human pairs retain semantic separation longer than human-GPT-4o
pairs and current identical DeepSeek self-play.

## Populations

1. Cazalets English human-human games from source commit
   `034c478f0db8d2e08d03ba4c93acf003008f6ab0`.
2. Cazalets English human-GPT-4o games from the same source.
3. Existing DeepSeek `bridge`/`bridge` self-play sanity run.
4. A new held-out DeepSeek pilot with `bridge`/`bridge`,
   `mirror`/`bridge`, and `bridge`/`mirror`.

Human sequences are censored after 16 transitions. The nine
human-human records without a terminal exact match remain in nonterminal
analyses and are not assigned a terminal-collapse value.

## Starting-Pair Allocation

For the new pilot:

1. Parse human-GPT-4o sequences whose two lists are non-empty, equally
   long, and whose terminal equality agrees with `status == "won"`.
2. Exclude the zero-round record. For the two source records whose
   `roundCount` disagrees with their equal sequence lengths, use the
   sequence length and retain the discrepancy as validation metadata.
3. Canonicalize the first pair as lowercase `(player1, player2)`.
4. Deduplicate by canonical pair.
5. Hash `semantic-dyad-v1|{visibility}|{player1}\t{player2}` with
   SHA-256. Take the first 16 unique pairs from each visibility stratum:
   `bot_shown` and `human_shown`.

The resulting 32 pairs are the pilot allocation. Preserve source pair
order. Do not select, replace, or stop pairs based on model outputs.

## Conditions

Each arm uses `deepseek-v4.1-flash`, temperature `1.0`, reasoning
`none`, 16-round cap, 2,048 maximum completion tokens, three transport
retries, and three invalid-word retries.

- Control: `bridge/bridge`
- Mirror-A: `mirror/bridge`
- Mirror-B: `bridge/mirror`

Each arm runs three independent stochastic repetitions per starting
pair. The pilot target is 288 games with an aggregate estimated-spend
cap of USD 10.

## Outcomes

### Performance

- `p_match`: matched games divided by complete games.
- Played rounds for matched and drawn games.
- Invalid move and retry rates.
- Prompt, cached-input, completion, and total tokens; estimated cost;
  mean and p95 latency.

### Primary semantic diagnostic

For a terminal exact match at played round `T >= 3`, compute:

```text
terminal_collapse_fraction = distance(T - 1) / distance(0)
```

Distance is cosine distance. Exact equal words are assigned distance
`0.0`. Games with `distance(0) <= 1e-12` are excluded from the ratio and
reported separately.

Higher values mean more semantic separation remains immediately before
the terminal match.

### Secondary semantic diagnostics

- Normalized nonterminal distance curves.
- Mean nonterminal distance divided by initial distance.
- Mirroring and balancing distances.
- Shuffled-partner null comparisons.
- Match-length distributions.

No composite semantic score is permitted.

## Primary Comparison

The primary condition contrast is human-human versus human-GPT-4o
terminal-collapse fraction for matches with `T >= 3`, censored at 16.

The analysis stratifies by match length:

- `3-4`
- `5-8`
- `9-16`

The pooled effect and each stratum with at least ten games are reported.
The claim is not supported if the pooled sign reverses or fewer than two
strata have ten analyzable games.

DeepSeek arm contrasts are secondary:

- `human-human` versus existing `bridge/bridge`, paired by source
  starting pair where both are analyzable;
- `bridge/bridge` versus each mirror/bridge seat orientation on the
  same held-out pair sample.

## Embeddings

The same sequences and exclusions are analyzed with:

- `word2vec-google-news-300`;
- `glove-wiki-gigaword-100`;
- `sentence-transformers/all-MiniLM-L6-v2` revision
  `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`.

Word2Vec and GloVe use exact lowercased lookup for the primary
complete-case analysis. Multi-token/OOV fallback is a labelled
sensitivity analysis, never a silent imputation. Coverage and every
exclusion are reported by population, arm, and match-length stratum.

## Statistical Procedure

- Bootstrap seed: `20251205`.
- Bootstrap repetitions: `5000`.
- Human observations are games, clustered by canonical starting pair.
- Repeated model games are averaged within starting pair before
  resampling.
- Independent populations use percentile bootstrap intervals for mean
  and median differences.
- Paired model arms resample canonical starting pairs and preserve all
  arm observations for a sampled pair.
- Report two-sided 95% confidence intervals and effect sizes. Do not
  select a result based on p-value crossing.

## Stage Gates

The pilot advances through:

- dry: 6 games (2 pairs, one repetition, all arms);
- canary: 30 games (10 pairs, one repetition, all arms);
- half: 144 games (16 pairs, three repetitions, all arms);
- full: 288 games (32 pairs, three repetitions, all arms).

Before reading outcomes, every stage requires:

- 100% complete schema-valid records;
- 100% available model usage records;
- zero unrecovered transport/API errors;
- at most 5% empty or unparseable successful responses;
- at most 20% played rounds with both moves invalid;
- exact token and cost reconciliation;
- manifest, prompt hashes, roles, repetitions, and starting pairs match
  the frozen allocation;
- manual inspection of raw records from every arm.

For the semantic advance gate, every arm must produce at least 16 exact
matches with `T >= 3`. Otherwise the pilot reports performance and spend
but cannot promote the trajectory claim.

## Promotion and Falsification

Promote C2 from exploratory to supported only if:

- human-human exceeds human-GPT-4o in terminal-collapse fraction in the
  preregistered direction after the stated stratification;
- Word2Vec and GloVe agree in direction, with confidence intervals
  excluding zero in at least two embeddings;
- MiniLM does not reverse the direction;
- at least one mirror/bridge seat orientation differs from
  bridge/bridge, or both remain closer to the LLM condition, showing
  that the original result is not an artifact of identical symmetry;
- the semantic advance gate passes.

Retain C2 as exploratory or reject it if the pooled effect disappears,
appears only under identical self-play, reverses across both source
embeddings, is explained by match timing, or is underpowered under the
frozen exclusions.

## Evidence

The final package must include:

- validated human-human and human-GPT-4o datasets and manifests;
- immutable per-game model records;
- staged-evaluation evidence records;
- embedding coverage and trajectory tables;
- arm, seat, repetition, and start-pair token-spend tables;
- one machine-readable decision record mapping each C2 condition to
  evidence;
- plots and a human-readable report that still labels the claim
  exploratory unless every promotion condition passes.
