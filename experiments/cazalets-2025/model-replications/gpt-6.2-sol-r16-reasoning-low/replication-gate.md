# GPT-6.2 Sol Self-Play Replication Gate

## Decision

**GO** to the staged GPT-6.2 Sol versus DeepSeek mechanics check.

This is a replication and harness-validity decision. It does not establish
that LLMs are generally better than humans at As One.

## Evidence

- Run: `cazalets-gpt-6-2-sol-r16-89ba163a-dc2fb485`
- Final commit: `1a827b0`
- Staging evidence:
  [`.staged-eval/cazalets-gpt-6-2-sol-r16-89ba163a-dc2fb485.md`](../../../../.staged-eval/cazalets-gpt-6-2-sol-r16-89ba163a-dc2fb485.md)
- Final report:
  [`runs/cazalets-gpt-6-2-sol-r16-89ba163a-dc2fb485/report.md`](runs/cazalets-gpt-6-2-sol-r16-89ba163a-dc2fb485/report.md)

The preregistered behavioral screen required at least 80% matches, mean
played rounds no greater than 4, and median played rounds no greater than
2. It also required complete traces, reconciled cost, zero unresolved
errors, and manual raw-record review. No threshold changed after results
were observed.

## Stage results

| Stage | Games | Matches | Mean rounds | Median rounds | Calls | Cost (USD) | Result |
|---|---:|---:|---:|---:|---:|---:|---|
| Dry | 7 | 7 | 1.000 | 1 | 14 | 0.004028 | PASS |
| Canary | 39 | 39 | 1.282 | 1 | 100 | 0.029050 | PASS |
| Half | 132 | 132 | 1.348 | 1 | 357 | 0.103734 | PASS |
| Full | 261 | 261 | 1.276 | 1 | 667 | 0.193332 | PASS |

All 261 final games matched within 4 played rounds. The final round
distribution was 209 games in round 1, 37 in round 2, 10 in round 3, and
5 in round 4. Invalid responses, retries, both-invalid rounds, provider
errors, and empty responses were all zero in the final gate.

## Human-baseline context

The 87 source pairs were each replayed three times, producing 261 model
units. The human baseline, repeated over the same model units for
comparison, has 195/261 wins within the 16-round cap (74.7%) and 234/261
recorded wins overall (89.7%). The latter includes wins after round 16.

Among the 65 human wins within 16 rounds, the observed mean is 4.82 and
median is 4 rounds. GPT-6.2 Sol self-play matched 261/261 (100%) with mean
1.28 and median 1. These are descriptive cap-aligned comparisons, not a
causal human-versus-model estimate.

## Token and compute analytics

| Metric | Value |
|---|---:|
| Model units | 261 |
| Provider calls | 667 |
| Prompt tokens | 82,011 |
| Cached prompt tokens | 0 |
| Completion tokens | 2,931 |
| Provider-reported reasoning tokens | 0 |
| Total tokens | 84,942 |
| Estimated spend | USD 0.193332 |
| Spend per game | USD 0.000741 |
| Spend per call | USD 0.000290 |
| Mean latency | 893.5 ms |
| p95 latency | 1,131.5 ms |

The provider returned complete usage on every call. All 667 calls
reported zero reasoning tokens even though reasoning effort was set to
`low`; report zero rather than infer hidden reasoning tokens.

## Interpretation and limits

- The rapid convergence result replicates across the full 87-pair source
  set and remains stable across staged sizes.
- Identical-model symmetry remains intact. Both seats use the same model,
  decoding settings, and prompt.
- Three repetitions estimate within-model stochasticity but do not create
  three independent starting pairs.
- Human games and model games are not randomized implementations of one
  experiment. Treat the baseline contrast as context until the trajectory
  and statistical programs decide what is identifiable.
- The next GO is only for the cross-model mechanics check, not for adding
  GLM or making a general superiority claim.
