# Figure Contract

The canonical figure generators are the three scripts from
`muse/paper-figures`:

```bash
python3 experiments/cazalets-2025/analysis/figures/make_act1_cumulative_convergence.py
python3 experiments/cazalets-2025/analysis/figures/make_path_efficiency_explainer.py
python3 experiments/cazalets-2025/analysis/figures/make_path_efficiency_dotplot.py
```

Run them from the repository root. Their default outputs land beside the
scripts.

| Paper figure | Script output | Paper asset |
|---|---|---|
| Fixed-start cumulative convergence | `act1-cumulative-convergence.png` | `paper/manuscript/assets/fig1-fixed-start-convergence.png` |
| Path-efficiency explainer | `path-efficiency-explainer.png` | `paper/manuscript/assets/fig2-path-efficiency-explainer.png` |
| Ten-population dot plot | `path-efficiency-dotplot.png` | `paper/manuscript/assets/fig3-path-efficiency-populations.png` |

The scripts validate their source files and print checkpoints. Current
checkpoints include human convergence of `61/83 = 73.5%`, self-play reaching
100%, both Sol/DeepSeek orientations at `98.8%` by round 13 and `100%` by
round 15, explainer path efficiencies of `1.00` and `0.21`, and the dot-plot
means and bootstrap intervals used in the Results section.

Figure 1 and Figure 2 illustrate measured results. Figure 3 is exploratory:
the populations have unequal denominators and protocol differences, so it does
not establish a confirmatory population ranking or a semantic mechanism.
