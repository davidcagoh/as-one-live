# Length-Conditional Retention Qualification

- Beads task: `aso-o32.6.13.1`
- Date: 2026-12-05
- Decision: **NO-GO for the 64-pair LLM study**

## Purpose

Test whether a per-game retention score can compare human and LLM
trajectories conditionally on exact matched length without relying on a
global length-invariant scalar.

Estimand: human-minus-LLM mean pre-match retention among games matched
at the same exact length `T >= 3`.

## Design

- Retention: mean normalized distance over the starting pair and all
  pre-match rounds.
- Repeated model runs are averaged within starting pair.
- Exact-length cells require at least three clusters per group.
- The pooled effect weights cells by `n_h * n_l / (n_h + n_l)`.
- Confidence intervals use 499 stratified cluster-bootstrap replicates
  inside each qualification and BCa correction over 10,000 simulated
  datasets.
- Synthetic datasets use unequal expected group sizes: 28 human clusters
  and 24 LLM clusters.

## Qualification Result

| Check | Measurement | Threshold | Result |
|---|---:|---:|---|
| Absolute bias | 0.0007 | <= 0.01 | Pass |
| 95% coverage | 0.910 | >= 0.90 | Pass |
| Type-I error | 0.0848 | 0.03-0.07 | **Fail** |
| Power | 0.8749 | >= 0.80 | Pass |
| Failed fits | 0 | 0 | Pass |

Selection recovery was retained as a diagnostic only because the
approved plan did not define a pass threshold for it. It was `0.6173`
under the stronger group-dependent length generator.

## Interpretation

The estimator is nearly unbiased and adequately powered, but its
interval procedure rejects a true null too often. The likely causes are:

- sparse exact-length cells;
- conditioning on a post-treatment matched length;
- BCa stability with few clusters per cell and 499 qualification
  bootstrap replicates.

The predeclared type-I ceiling is a hard gate. Passing bias, coverage,
and power does not compensate for an invalid null test.

## Decision

Do not preregister, allocate the 64 pairs, or launch the LLM run. C2
remains exploratory and weakened. No API calls or model spend occurred.

## Reproduction

```bash
python3 -m as_one.analysis.length_conditional qualify \
  --simulations 10000 --bootstraps 199
```

Outputs:

`experiments/cazalets-2025/analysis/length-conditional-qualification/`
