# Whole-Path Metric Qualification

- Beads task: `aso-o32.6.11.1`
- Date: 2026-12-05
- Decision: **NO-GO for the fresh LLM run**

## Purpose

C2's original terminal-collapse metric used only the starting pair and
the last non-match. Before spending on a larger replication, three
whole-path metrics were implemented and tested against known synthetic
trajectories:

- late-retention area;
- largest-drop share;
- path efficiency.

The primary was fixed in advance. Simulation was a qualification gate,
not a search for whichever metric looked best.

## Simulation

The simulation used 2,000 trajectories per scenario with:

- abrupt, linear, exponential, and wandering shapes;
- match lengths `4`, `8`, and `16`;
- zero and 10% measurement noise;
- exact terminal matches;
- seed `20251205`.

## Results

| Check | Measurement | Threshold | Result |
|---|---:|---:|---|
| Noise-free area effect | 0.438 | >= 0.20 | Pass |
| Noisy area effect | 0.438 | >= 0.15 | Pass |
| Length effect range | 0.097 | <= 0.10 | Pass |
| Gradual area vs length correlation | -0.465 | abs <= 0.20 | **Fail** |
| Abrupt-vs-gradual AUC | 1.000 | >= 0.80 | Pass |
| Largest-drop AUC | 1.000 | >= 0.75 | Pass |
| Path-efficiency AUC | 0.965 | >= 0.75 | Pass |
| Power for 0.10 difference | 1.000 | >= 0.80 | Pass |

The primary endpoint is highly discriminative, but not length-stable.
For the same linear semantic path, mean late-retention area was:

- `0.629` at length 4;
- `0.568` at length 8;
- `0.540` at length 16.

The normalized curve ends at the last non-match, whose position before
the terminal match depends on game length. The metric therefore
conflates convergence shape with match timing.

## Decision

Do not allocate the remaining 64 pairs and do not launch the staged
LLM run. C2 remains exploratory and weakened. The completed pilot and
its existing evidence remain unchanged.

The two secondary diagnostics passed synthetic discrimination, but
they cannot replace a failed preregistered primary after observing the
qualification result.

## Reproduction

```bash
python3 -m as_one.analysis.trajectory_qualification
```

Outputs:

`experiments/cazalets-2025/analysis/trajectory-shape-qualification/`
