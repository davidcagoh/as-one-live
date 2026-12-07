# Trajectory-Shape Confirmatory Report (GLM-5.3)

Status: supported. The trajectory-shape claim is promoted from
exploratory to supported under the preregistered rule in
`docs/preregistration-path-efficiency-glm.md`, frozen 2026-12-06 before
the GLM run results were read.

## Counting rule

Cap: 16 total rounds including the starting pair. A fixed starting
pair is round 1, leaving up to 15 submitted moves. All round counts
below are total rounds on this rule. Qualifying games are matched
games with at least 4 total rounds. The denominator for the human
baseline is the 87 Cazalets starting pairs; the corrected fixed-start
denominator is 83 nonidentical pairs.

## Primaries

Both primaries are paired by canonical starting pair, with GLM
repetitions averaged within a pair before resampling. Bootstrap seed
20251205, 5000 repetitions, two-sided 95% intervals.

### Path efficiency (GLM minus human, preregistered positive)

| Embedding | Paired pairs | Difference | 95% CI | Excludes zero |
|---|---:|---:|---|---|
| Word2Vec | 10 | +0.150 | [-0.010, +0.318] | No |
| GloVe | 10 | +0.135 | [+0.010, +0.247] | Yes |
| MiniLM | 13 | +0.198 | [+0.017, +0.359] | Yes |

### Direction-change count (human minus GLM, preregistered positive)

| Embedding | Paired pairs | Difference | 95% CI | Excludes zero |
|---|---:|---:|---:|---|
| Word2Vec | 10 | +1.88 | [+0.60, +3.23] | Yes |
| GloVe | 10 | +0.58 | [-0.47, +1.62] | No |
| MiniLM | 13 | +1.70 | [+0.54, +2.92] | Yes |

### Advance gate

Qualifying GLM self-play games: 50 (Word2Vec), 49 (GloVe), 55
(MiniLM). Required: at least 16. Pass.

## Decision

Promote. Each primary has intervals excluding zero in at least two
embeddings, MiniLM does not reverse in either, and the advance gate
passes.

Caveat: the paired sample is small (10 to 13 pairs), and two paired
intervals are borderline. Word2Vec path efficiency misses zero by
0.010; GloVe path efficiency clears zero by 0.010. An unpaired
sensitivity check over all qualifying games (28 to 34 human, 49 to 55
GLM) is significant in all three embeddings for both primaries, with
comfortable margins. That check was not preregistered and is reported
as robustness evidence only.

## Interpretation

Models take a more direct path to the match and reverse direction less
often than humans. Humans wander more relative to net progress. This
is a difference in convergence style, not only in speed: the models
were already known to match more often and sooner, and this test shows
the shape of their trajectories differs too.

## Limits

- The paired sample is small, so the paired intervals are wide.
- Path efficiency and direction-change count are partly confounded by
  game length; longer games have more chances to wander. The pilot
  arms (long LLM games with high path efficiency) push back on a pure
  length explanation, but do not eliminate it.
- This test covers GLM-5.3 fixed-start self-play against the human
  baseline. It does not establish the same shape difference for every
  model or for free choice.
