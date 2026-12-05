# Semantic Dyad Pilot Decision

- Beads task: `aso-o32.6.10.5`
- Claim: C2, convergence style depends on the dyad
- Preregistration:
  [Semantic Dyad Preregistration](../preregistration-semantic-dyad.md)
- Decision: **exploratory and weakened; not promoted**

## Execution

The mirror/bridge pilot completed all staged gates:

- 288/288 games matched;
- 1,365/1,365 calls reported usage;
- zero API errors;
- zero both-invalid rounds;
- 215,527 tokens and estimated spend USD 0.0675102.

Long-game counts exceeded the minimum in every arm:

| Arm | Matches with at least three transitions |
|---|---:|
| `bridge/bridge` | 16 |
| `mirror/bridge` | 35 |
| `bridge/mirror` | 41 |

Asymmetry therefore succeeded at producing longer LLM trajectories.

## Cross-Embedding Outcome

Primary human-human minus human-GPT-4o terminal-collapse fraction:

| Embedding | Difference | 95% CI |
|---|---:|---:|
| Word2Vec | 0.101 | [-0.062, 0.311] |
| GloVe | 0.237 | [-0.006, 0.621] |
| MiniLM | 0.134 | [0.043, 0.229] |

The direction is consistent, but only MiniLM excludes zero. The
preregistered rule requires at least two embeddings to exclude zero.

Human-human minus the pilot arms:

| Embedding | vs control | vs mirror/bridge | vs bridge/mirror |
|---|---:|---:|---:|
| Word2Vec | 0.025 | 0.025 | -0.029 |
| GloVe | 0.240 | 0.235 | 0.215 |
| MiniLM | 0.124 | 0.059 | 0.088 |

Only MiniLM's control contrast excludes zero. Word2Vec reverses
direction for `bridge/mirror`.

Paired control-minus-asymmetric contrasts:

| Embedding | mirror/bridge | bridge/mirror |
|---|---:|---:|
| Word2Vec | -0.010 [-0.098, 0.080] | -0.090 [-0.195, 0.026] |
| GloVe | 0.009 [-0.094, 0.104] | -0.086 [-0.193, 0.032] |
| MiniLM | -0.035 [-0.114, 0.034] | -0.060 [-0.149, 0.036] |

Neither seat orientation differs from the control with a 95% interval
excluding zero. The preregistered asymmetry condition therefore also
fails.

Word2Vec and GloVe do find a paired difference between the two
asymmetric seat assignments (`mirror/bridge` minus `bridge/mirror`
approximately -0.112 in both). MiniLM does not. This is a future
seat-specific question, not evidence that either asymmetry changes the
control trajectory.

## Promotion Checklist

- [x] Human-human point estimate exceeds human-GPT-4o.
- [ ] At least two embeddings have intervals excluding zero.
- [x] MiniLM does not reverse direction.
- [ ] At least one asymmetric arm differs from the control.
- [x] Every arm has at least 16 three-transition matches.
- [x] Operational staged gates pass.

## Decision

C2 remains exploratory. The evidence is directionally interesting and
asymmetry creates longer trajectories, but the primary cross-embedding
and arm-level promotion criteria did not pass. It should not be written
as an established LLM-vs-human convergence-style finding.

## Evidence

- [Pilot spend and outcomes](../../experiments/cazalets-2025/model-replications/semantic-style-pilot/analysis/report.md)
- [Staged execution record](../../.staged-eval/semantic-dyad-pilot-v1.md)
- [Cross-embedding outputs](../../experiments/cazalets-2025/analysis/semantic-dyads/)
