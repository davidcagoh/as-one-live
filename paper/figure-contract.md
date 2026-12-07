# Figure Contract

| Field | Value |
|---|---|
| Task | `aso-o32.9.5` |
| Branch | `research/paper-workflow` |
| Status | Contract only; no figure assets generated |
| Scope | Exactly three figures and no comparison tables |
| Display authority | Machine-readable CSV/JSON first; committed reports second |
| Venue target | ACL 2027 long-paper layout from `docs/venue-selection.md` |

This contract freezes the data, transformations, labels, and claim boundaries
for the paper's three figures. It does not authorize illustrative replacement
data. A future generator must fail rather than silently skip a missing source,
change a denominator, or render an input not listed here.

## Shared rules

- Round counts are total source rounds including the fixed starting pair. The
  starting pair is round 1; a fixed start is not a played transition. A match
  in round 16 is a win; a miss after round 16 is censored at 16.
- A stochastic repetition is not an independent starting pair. Figures that
  aggregate model runs average repetitions within source `game_id` first.
- Use exact embedding lookup. Missing embeddings are exclusions, never zero
  distance.
- Main figures use the pinned MiniLM model
  `sentence-transformers/all-MiniLM-L6-v2`, revision
  `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`. Word2Vec and GloVe remain
  robustness checks outside Figures 2-3.
- Do not infer a semantic world, internal representation, causal mechanism, or
  general model ranking from any figure.
- SVGs must remain vector text, use the Okabe-Ito color palette plus distinct
  line styles/markers, keep text at least 8 pt in the placed paper, and encode
  group identity by more than color. The generator must set
  `matplotlib.rcParams["svg.hashsalt"]` to the figure ID and suppress creation
  timestamps so repeated runs are byte-identical.
- Output writes are atomic. The generator prints a JSON provenance record
  containing input hashes, inclusion counts, exclusions, selected example IDs,
  and output hashes to stdout.

### Future generator interface

All three figures use one future command entry point:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m as_one.analysis.paper_figures \
  --figure {fig1|fig2|fig3|all} \
  --repo-root . \
  --out-dir paper/manuscript/assets
```

Required behavior:

- `fig1` writes only `fig1-fixed-start-convergence.svg`.
- `fig2` writes only `fig2-path-efficiency-explainer.svg`.
- `fig3` writes only `fig3-path-efficiency-populations.svg`.
- `all` writes exactly those three files.
- The module uses Python 3.11+ and existing optional analysis dependencies,
  especially `matplotlib`; it makes no network requests and reads no data
  outside the paths below.
- Seed `20251205` and fixed point shapes control deterministic visual jitter.
  Do not use unseeded randomness or automatic beeswarm ordering.
- Validate each input SHA-256 before rendering. A mismatch, missing path,
  unexpected population, duplicate trajectory key, non-contiguous round index,
  or failed acceptance check is a hard error.
- Do not install the entry point in `pyproject.toml` as part of figure
  generation; the downstream implementation task owns that change.

## Figure 1: cumulative fixed-start convergence

**Claim role.** Describes the exploratory C1 convergence result. It replaces
the earlier fixed-start timing presentation based on wins only. The figure and
any prose must use a cumulative curve and a round-16 censored mean over the
same 83 nonidentical starts.

### Source manifest

| Source ID | Path | SHA-256 | Use |
|---|---|---|---|
| `F1-HUMAN` | `experiments/cazalets-2025/human-baseline/data/derived/fixed-start-nonidentical-83.json` | `45288f1b7d6e7a179a9c18eabd5ec41d68a3c5f8350c07c63bbdf46a1f2c9f9d` | Starting-pair IDs, human outcomes, human round counts |
| `F1-SOL` | `experiments/cazalets-2025/model-replications/gpt-6.2-sol-r16-reasoning-low/runs/cazalets-gpt-6-2-sol-r16-89ba163a-dc2fb485/` | manifest `f693ef4d6d9758c20d6b1878ac518171a3f3b8425c83a5befc9dc61bbc6b7b8b` | Sol self-play results |
| `F1-DS` | `experiments/cazalets-2025/model-replications/deepseek-v4.1-flash-r16-t1-reasoning-none/runs/cazalets-deepseek-v4-1-flash-r16-t1.0-89ba163a-ae0fc9a6/` | manifest `e59e06ad9db2dc7e2ecd2f57f735a48404749c1000f712315dc1bbf15054c899` | DeepSeek self-play results |
| `F1-GLM` | `experiments/cazalets-2025/model-replications/glm-5.3-panel/runs/fixed-start/glm-glm/glm53-fixed-start-glm-glm-v1/` | manifest `c618258b0a288c0a146b3c804d95595ee7886354aede6b060b49751ccf813057` | GLM-5.3 self-play results |
| `F1-CHECK` | `experiments/cazalets-2025/analysis/fixed-start-corrected-83/summary.json` | `1046f3eed99f296d1012ec5cd84ad4ff02d83742c8a0acbc8ba01356797d4662` | Cross-check Sol corrected totals |
| `F1-CODE` | `as_one/batch.py` | Read at generation time | `compatible_result` round projection |

Each model source is its `results/*.json` directory. Use the adjacent
`manifest.json` to confirm run ID and configuration.

### Inclusion and exclusion rule

1. Start from the 83 records in `F1-HUMAN`. The four identical normalized
   starts are already excluded from the 87-game source.
2. Use the same 83 `gameId` values for all four rows. Do not use a different
   denominator for any model.
3. Human: match when `status == "won"` and
   `1 <= roundCount <= 16`; set total rounds to `roundCount`. Otherwise set
   total rounds to 16. Do not use the packet's `n_matched` field as the
   within-cap match count: 13 later wins make it 74, while only 61 win by
   round 16.
4. Model: call `compatible_result` and use
   `compatible_total_rounds`. This adds the fixed starting round to the older
   result convention. A matched result at a projected total of 16 is a draw
   under the frozen correction rule. A draw or execution failure is censored
   at 16.
5. Keep all three Sol and GLM repetitions and the one DeepSeek repetition when
   calculating source-start means. No complete-case switching based on result
   status.

### Unit and calculations

- Unit for display: one source `gameId`.
- For a repeated arm, compute the mean rounded time over its repetitions within
  each `gameId`, then give each of the 83 starts equal weight.
- At round `r`, convergence is the fraction of starts whose repetition-level
  match indicator `T <= r` is true, averaged over repetitions and then over
  starts.
- The mean is
  `mean_i [mean_r min(T_ir, 16)]`; every miss or error contributes 16.
- Expected values at this snapshot:

| Row | Matches by round 16 | Censored mean total rounds |
|---|---:|---:|
| Human-human | 61/83 = 73.5% | 7.9639 |
| Sol self-play | 249/249 repetition units | 2.2811 |
| DeepSeek self-play | 83/83 games | 2.6747 |
| GLM-5.3 self-play | 249/249 repetition units | 2.9759 |

### Panel, ordering, and axes

Use a full-width two-panel SVG, nominal `7.0 x 3.0 in`.

- Panel (a): cumulative step curves in the fixed order Human, Sol, DeepSeek,
  GLM-5.3.
- x-axis: `Total round (fixed start = 1)`, ticks 1-16.
- y-axis: `Starts matched by this round (%)`, range 0-100.
- Panel (b): horizontal point-and-interval summaries in the same order.
- x-axis: `Mean total rounds (misses censored at 16)`, range 0-16.5.
- y labels: `Human`, `Sol self`, `DeepSeek self`, `GLM-5.3 self`; do not call
  this a general LLM group.
- Draw a light vertical line at 16 and label it `cap`.

### Uncertainty

Use a paired-cluster bootstrap over the 83 source `gameId` values, with seed
`20251205`, 10,000 repetitions, and percentile 95% intervals. Resample one
whole start at a time; keep all repetitions belonging to that start together.
Panel (a) may show thin pointwise 95% bands. Panel (b) must show the interval
for each censored mean. These are descriptive uncertainty displays for an
exploratory comparison, not confirmatory human-versus-model inference.

Expected 95% mean intervals at this snapshot:

| Row | 95% source-start bootstrap interval |
|---|---|
| Human-human | `[6.8072, 9.1687]` |
| Sol self-play | `[2.1807, 2.3936]` |
| DeepSeek self-play | `[2.4337, 2.9759]` |
| GLM-5.3 self-play | `[2.7631, 3.2048]` |

### Caption

> **Cumulative convergence on fixed starts.** Across the 83 nonidentical human
> starting pairs, (a) shows the fraction matched by each total round, with a
> fixed start counted as round 1 and misses censored at the 16-round cap, and
> (b) shows the round-16 censored mean. Human games matched in 61/83 cases
> (73.5%; mean 7.96 rounds). The tested Sol, DeepSeek, and GLM-5.3 self-play
> runs all matched within the cap, with source-start means of 2.28, 2.67, and
> 2.98 rounds, respectively. Repetitions are averaged within starting pair;
> bands and intervals resample the 83 starts. C1 is exploratory and uses a
> historical human baseline from a different interface.

### Alt text

> Line and dot plot comparing fixed-start convergence. Human games match
> gradually and reach 73.5 percent by round 16, with a censored mean of 7.96
> rounds. Sol, DeepSeek, and GLM-5.3 self-play reach 100 percent and have
> censored means between 2.28 and 2.98 rounds.

### Claim boundary

The figure supports only a descriptive difference between tested model
self-play arms and the historical human sample under this protocol. Do not say
that all LLMs are faster, that model dyads generally win sooner, or that the
result establishes a semantic-world difference. Do not reuse the wins-only
`5.07` timing value or the free-choice `7.64` value as the fixed-start C1 mean.

### Output and acceptance checks

- SVG: `paper/manuscript/assets/fig1-fixed-start-convergence.svg`.
- Each row contains exactly 83 weighted starts.
- Human cumulative value at 16 is `61/83`; censored mean is `7.9638554217`.
- Each model cumulative value at 16 is 100%.
- Model means are `2.2811244980`, `2.6746987952`, and `2.9759036145`.
- The rendered x-axis is labeled as total rounds including the starting pair.
- No bar uses wins-only mean or a different denominator.

## Figure 2: path-efficiency explainer

**Claim role.** Explains the path-efficiency metric with two real trajectories.
It is illustrative and does not add evidence to C2.

### Source manifest

| Source ID | Path | SHA-256 | Use |
|---|---|---|---|
| `F2-HUMAN` | `experiments/cazalets-2025/analysis/semantic-dyads/minilm/exact/trajectories.csv` | `3f6e2e52c94fa41cdaba7abaabd171cab500bd2017ba5a225fe11f8b8cfaaa51` | `human-human` trajectory |
| `F2-GLM` | `experiments/cazalets-2025/analysis/glm-5.3-panel/trajectories/minilm/exact/trajectories.csv` | `186e9e66747ca6843af03adc6c370f8cdffe8adb9fba91a78312f84ab881a30e` | `glm-glm` trajectory |
| `F2-HUMAN-MANIFEST` | `experiments/cazalets-2025/analysis/semantic-dyads/minilm/exact/manifest.json` | `ed78ec18b1786629766c9471fb24981c47dd628d1bf00278ced8f438740f0666` | Exact mode and provenance |
| `F2-GLM-MANIFEST` | `experiments/cazalets-2025/analysis/glm-5.3-panel/trajectories/minilm/exact/manifest.json` | `a2d6329f18f0deb0a6fb21c15d03457ff16ff6fa6dcf48d11e6ec10d4d6b1be5` | Pinned embedding revision |
| `F2-PACKET` | `experiments/cazalets-2025/human-baseline/data/derived/fixed-start-nonidentical-83.json` | `45288f1b7d6e7a179a9c18eabd5ec41d68a3c5f8350c07c63bbdf46a1f2c9f9d` | Eligible nonidentical game IDs |
| `F2-CODE` | `as_one/analysis/semantic.py` | `d1f721586a02b519fb5355d021fd9d50805cfde35922aaf30e58734c771c3832` | `path_efficiency` implementation |

### Exact inclusion and selection rule

1. Intersect the `human-human` and `glm-glm` exact MiniLM unit IDs by source
   game ID after removing the GLM `:rNN` repetition suffix.
2. Keep only game IDs in `F2-PACKET`.
3. For the GLM side, use repetition `r01`; on the human side, use the sole
   `human-human` unit.
4. Both trajectories must have fields
   `population,unit_id,round_index,player_a_word,player_b_word,distance`, no
   missing values, contiguous `round_index` values from zero, at least 4 and at
   most 16 total observed pairs, positive initial distance, and equal final
   words with distance zero.
5. Sort eligible game IDs lexicographically and select the first. This removes
   outcome-based cherry-picking.
6. Do not average repetitions and do not substitute a different embedding.

The current selected ID is
`08637c26-01ec-4bdc-b3fe-f3c8465fd900`; starting pair `robot|star`. Its human
path ends `mars|mars` in round 7, and its GLM `r01` path ends `empire|empire`
in round 4.

### Unit and calculation

- Unit: one real game execution per panel.
- Plot both paths on round 1 through the terminal match.
- Divide every distance by that game's initial distance `d0`.
- Net reduction is `|d0/d0 - dT/d0| = 1`.
- Total variation is
  `sum_t |d_t/d0 - d_(t-1)/d0|`.
- Path efficiency is `1 / total_variation` for these matched examples.
- Current values:

| Panel | Rounds | Total variation | Path efficiency |
|---|---:|---:|---:|
| Human-human | 7 | 1.933865 | 0.517099 |
| GLM-5.3 self-play | 4 | 1.049751 | 0.952607 |

### Panel, ordering, and axes

Use a full-width two-panel SVG, nominal `7.0 x 2.8 in`.

- Panel (a), left: Human-human, `robot/star` to `mars/mars`.
- Panel (b), right: GLM-5.3 self-play, `robot/star` to `empire/empire`.
- Both panels share x-axis `Total round (starting pair = 1)`, range 1-7.
- Both panels share y-axis `Pair distance / initial distance`, range 0-1.25.
- Place the word pair `A word / B word` under each round tick at no less than
  7 pt in the SVG (8 pt after placement).
- Mark the terminal point at zero. Add a bracket or equivalent annotation for
  total variation and a text callout for net reduction and path efficiency.
- Do not add a third panel and do not overlay the aggregate.

### Uncertainty

None. These are two single illustrative trajectories, not estimates of a
population effect. Do not add a confidence band, standard-error bar, or
inferential p-value.

### Caption

> **Path efficiency.** Two real MiniLM trajectories on the same fixed starting
> pair, `robot/star`, with pair distance divided by the initial distance.
> Rounds include the starting pair. The human game reaches `mars/mars` in round
> 7 after moving away from the initial separation, giving total variation 1.93
> and path efficiency 0.52. The GLM-5.3 self-play game reaches
> `empire/empire` in round 4 with total variation 1.05 and path efficiency
> 0.95. A higher path efficiency means more of the observed distance reduction
> proceeds without backtracking. The games illustrate the metric; they are not
> a population comparison.

### Alt text

> Two normalized semantic-distance trajectories from the same starting pair.
> The human trajectory jumps up and down over seven rounds before reaching
> zero, while the GLM trajectory moves mostly downward over four rounds. The
> computed path efficiencies are 0.52 for the human game and 0.95 for the GLM
> game.

### Claim boundary

The figure is a metric explainer. It must not be described as representative,
as a sample of human versus model behavior, or as evidence for C2. Do not call
the GLM path “straight” unless the plotted distances support that visual
description on the selected example.

### Output and acceptance checks

- SVG: `paper/manuscript/assets/fig2-path-efficiency-explainer.svg`.
- Selected ID and starting pair match the rule above.
- Both paths have 4-16 points and terminal exact match.
- Values reproduce `0.5170991179` and `0.9526071586` to displayed precision.
- Both panels use the same axes and round 1 is the starting pair.

## Figure 3: exploratory ten-population path-efficiency dot plot

**Claim role.** Explores the distribution of path efficiency across the ten
specified populations. It is not a confirmatory ranking and does not promote
the C2 claim.

### Source manifest

| Source ID | Path | SHA-256 | Use |
|---|---|---|---|
| `F3-HUMAN` | `experiments/cazalets-2025/analysis/semantic-dyads/minilm/exact/trajectories.csv` | `3f6e2e52c94fa41cdaba7abaabd171cab500bd2017ba5a225fe11f8b8cfaaa51` | `human-human` |
| `F3-GLM` | `experiments/cazalets-2025/analysis/glm-5.3-panel/trajectories/minilm/exact/trajectories.csv` | `186e9e66747ca6843af03adc6c370f8cdffe8adb9fba91a78312f84ab881a30e` | `glm-glm` |
| `F3-ALL` | `experiments/cazalets-2025/analysis/trajectories-complete/minilm/exact/trajectories.csv` | `a6a48ae678912e8c38b5cf0eb016d5ac5418b4f77cb0fca55dd769c0ca016ec1` | Eight non-human, non-GLM-self populations |
| `F3-ALL-MANIFEST` | `experiments/cazalets-2025/analysis/trajectories-complete/minilm/exact/manifest.json` | `c07083464d294c710632383167bebcf64e1e950f76b7765c65a4322b20d5cd37` | Population list and coverage denominators |
| `F3-CODE` | `as_one/analysis/semantic.py` | `d1f721586a02b519fb5355d021fd9d50805cfde35922aaf30e58734c771c3832` | `path_efficiency` implementation |
| `F3-DECISION` | `experiments/cazalets-2025/analysis/glm-5.3-panel/decision-record.json` | `88fcec58f0f58243be626a9200e93558a06d746f630e9df6af4bd6a472e3d692` | Frozen C2 status and claim boundary |

### Exact populations and exclusions

The included population set is closed:

1. `human-human` from `F3-HUMAN`.
2. `glm-glm` from `F3-GLM`.
3. The following eight populations from `F3-ALL`:
   `deepseek-deepseek`, `deepseek-glm`, `deepseek-sol`, `glm-deepseek`,
   `glm-sol`, `sol-deepseek`, `sol-glm`, and `sol-sol`.

Do not include `deepseek-bridge`, `human-bot`, `pilot-bridge-bridge`,
`pilot-bridge-mirror`, or `pilot-mirror-bridge`. Do not duplicate `glm-glm`
from `F3-ALL`; use the dedicated panel file.

For each population and unit:

1. Require contiguous `round_index` values starting at zero and no repeated
   `(population, unit_id, round_index)` key.
2. Require the final word pair to be identical with distance zero and the
   initial distance to be positive.
3. Keep trajectories with 4-16 total observed pairs. This is “matched within
   the 16-round cap with at least four total rounds.”
4. Derive the source game ID by removing the `:rNN` suffix from model
   `unit_id`s. Human `unit_id`s are already game IDs.
5. Compute path efficiency separately for each eligible repetition, then
   average eligible repetitions within source game ID. One dot represents one
   source game; repetitions never appear as independent dots.
6. Do not weight populations by their number of repetitions and do not
   impute an excluded pair.

### Current expected counts and summaries

| Display row | Eligible dots / observed game IDs | Mean | Median |
|---|---:|---:|---:|
| Human-human | 33/87 | 0.5619 | 0.5346 |
| DeepSeek to GLM | 63/87 | 0.6834 | 0.6977 |
| DeepSeek to Sol | 22/32 | 0.6464 | 0.6779 |
| GLM to DeepSeek | 66/87 | 0.6345 | 0.6426 |
| GLM to Sol | 59/87 | 0.6754 | 0.6690 |
| Sol to DeepSeek | 21/32 | 0.6221 | 0.5860 |
| Sol to GLM | 52/87 | 0.6458 | 0.6551 |
| DeepSeek self-play | 10/87 | 0.7500 | 0.7590 |
| GLM-5.3 self-play | 36/87 | 0.7210 | 0.7547 |
| Sol self-play | 11/87 | 0.7235 | 0.7243 |

The two 32-game denominators are the pilot cross-run populations; keep them
visible rather than silently presenting all rows as 87-game samples.

### Unit, panel, ordering, and axes

- Unit: one source `gameId` after averaging repeated eligible model runs.
- One panel, nominal `3.35 x 4.2 in`, suitable for a single ACL column.
- Rows are fixed in the order shown in the table above, with thin separators
  after Human-human, after the six mixed rows, and before the three self-play
  rows.
- y labels include population name and `n=eligible/observed`.
- x-axis: `Path efficiency (net reduction / total variation)`, range 0-1.05.
- One small, deterministically placed dot per source game. Use point shape and
  fill differences for Human, mixed, and self-play groups.
- A black vertical median tick marks each row. An open diamond may mark the
  mean, but the legend must distinguish it from individual games.
- Put a small uppercase `EXPLORATORY` tag inside the plotting area.

### Uncertainty and intervals

Do not draw error bars or confidence intervals for the ten-population ordering.
The rows combine historical human play, same-model self-play, directed
cross-model play, unequal sample sizes, and pilot versus full panels. An
interval on each row would invite a ranking inference the design does not
support.

A paired interval is defensible only for the frozen GLM-5.3 fixed-start
self-play minus human-human contrast, because that contrast is preregistered
and paired by canonical starting pair. Its canonical values remain those in
`F3-DECISION`: MiniLM `13` paired starts, difference `+0.198`, 95% interval
`[+0.017, +0.359]`. Do not recalculate, overlay, or relabel that interval
inside Figure 3. Report it in C2 prose or a separately authorized comparison,
not as uncertainty for all ten rows.

### Caption

> **Exploratory path efficiency across ten populations.** Each dot is one
> source game after repeated MiniLM runs are averaged within the game; row
> labels give eligible/observed starts. Eligible games are matched within the
> 16-round cap and contain 4-16 total rounds. The rows group historical
> human-human play, six directed mixed-model populations, and three
> self-play populations with unequal denominators. No error bars are shown:
> the display is exploratory, and only the frozen paired GLM-human contrast
> has a defensible paired interval. This plot supports neither a confirmatory
> population ranking nor a claim about a semantic world.

### Alt text

> Horizontal strip plot of path efficiency for ten populations. Human-human
> dots are mostly lower than the model rows. The six mixed-model rows overlap
> broadly, and the three self-play rows are generally higher but have fewer
> eligible games. Each row shows sample counts and a median tick. The plot is
> labeled exploratory and contains no error bars.

### Claim boundary

The figure may say that the displayed MiniLM distributions span overlap and
that self-play is concentrated higher while human-human is lower in this
descriptive sample. Do not state a universal order, that mixed populations
are necessarily “between,” or that the dot plot confirms C2. Population
differences in protocol, denominator, prompt, model, and embedding coverage
remain.

### Output and acceptance checks

- SVG: `paper/manuscript/assets/fig3-path-efficiency-populations.svg`.
- Population set is exactly the ten names above; reject all extra populations.
- Each displayed row reproduces the eligible/observed counts in the table.
- Path-efficiency values come only from `path_efficiency` in `F3-CODE`.
- The x-domain contains every point without clipping.
- The word `exploratory` appears in the plotted figure and caption.
- No error bars, confidence bands, significance stars, or confirmatory ranking
  language appear.

## Tables

No comparison table is part of this contract. If a downstream task adds one,
it requires its own source manifest, denominator, caption, accessibility text,
and claim boundary rather than an implicit extension of these figures.

## Contract acceptance

- Exactly three SVG names are authorized.
- Every input has an exact path and, where pinned, SHA-256.
- Every figure states a population, exclusion rule, unit, aggregation,
  denominator, and claim boundary.
- Figure 1 resolves C1 as capped cumulative convergence plus the round-16
  censored mean over 83 nonidentical starts.
- Figure 2 selects a deterministic real human game and real GLM game.
- Figure 3 contains human-human, GLM self-play, and the eight specified model
  populations, labels the figure exploratory, and explicitly rejects
  ten-row error bars or paired intervals.
- Every SVG output has a deterministic generator interface and concrete
  numerical/visual acceptance checks.

## Unresolved visual decisions

- Final figure placement and whether each asset is rendered as one- or
  two-column output remains a layout decision after the official ACL template
  is installed. The nominal sizes above are the default.
- A paired-interval inset in Figure 3 is not authorized now. The frozen paired
  result may be added only after the missing C2 aggregation generator is
  recovered and the repository reproduces the decision record exactly.
- The current raw trajectory replay is exploratory and is not a replacement
  for the frozen decision record. A naive game-ID pairing replay should not be
  used to redraw or annotate the confirmatory paired interval.
