# Shuffle-Calibrated Reduction-Timing Qualification

- Beads task: `aso-o32.6.12.1`
- Date: 2026-12-05
- Decision: **NO-GO for the 64-pair LLM study**

## Purpose

Test whether a Gini-like, shuffle-calibrated reduction-timing index can
measure when semantic reductions occur without conflating shape with
game length.

For each matched game, positive distance reductions were located at
normalized transition time, compared with uniform timing, and
calibrated by subtracting 200 simulated unrelated-partner timing
values while preserving the terminal match.

## Qualification Result

| Check | Measurement | Threshold | Result |
|---|---:|---:|---|
| Noise-free late-vs-uniform effect | 0.999 | >= 0.20 | Pass |
| Noisy late-vs-uniform effect | 0.811 | >= 0.15 | Pass |
| Cross-length effect range | 0.273 | <= 0.10 | **Fail** |
| Late-shape length correlation | 0.163 | abs <= 0.20 | Pass |
| Uniform-shape length correlation | 0.724 | abs <= 0.20 | **Fail** |
| Calibrated null center | -0.002 | abs <= 0.05 | Pass |
| Late-vs-uniform AUC | 1.000 | >= 0.80 | Pass |
| Power for 0.10 effect | 0.996 | >= 0.80 | Pass |

Effect by match length:

- `T=4`: `0.814`
- `T=8`: `0.694`
- `T=16`: `0.541`

The index strongly detects the intended shape difference and has ample
power, but it is not invariant across game lengths. The uniform
trajectory's calibrated score also changes systematically with length.
Because the qualification used a fixed synthetic null generator, this
result also shows that the calibration design itself needs revision.

## Implementation Notes

The first qualification run exposed two implementation errors:

- the null-centering check used a wandering non-null;
- length bias was checked by range instead of correlation.

Both were corrected before accepting this result. The corrected run
still failed the length gates.

## Decision

Stop before preregistration, pair allocation, or LLM execution. C2
remains exploratory and weakened. No API calls or new model spend
occurred.

The raw and calibrated timing functions remain available as
methodological building blocks, but neither is promoted as C2's
primary endpoint.

## Reproduction

```bash
python3 -m as_one.analysis.reduction_timing_qualification
```

Outputs:

`experiments/cazalets-2025/analysis/reduction-timing-qualification/`
