# Reproducibility and Data Availability

This file records the environment and commands for the inspection paper. The
archived analyses reproduce from committed data without provider credentials.
Live model runs require provider credentials and may incur cost.

## Checked environment

The final build was checked with:

- Python 3.13.1; `pyproject.toml` requires Python 3.11 or newer;
- Pandoc 3.8.3;
- TeX Live 2025 with XeTeX 3.141592653;
- Latexmk 4.86a;
- Poppler 26.04.0 for page rendering;
- Ruff 0.15.8;
- gensim 4.4.0, matplotlib 3.10.7, NLTK 3.10.4, NumPy 2.4.3, and
  sentence-transformers 5.2.0 for offline analysis and figures.

Create the analysis environment from the repository root:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -e '.[analysis]'
```

The core harness and unit tests use the Python standard library.

## Archived analyses

Use a scratch directory so regeneration cannot overwrite reviewed records:

```bash
mkdir -p /tmp/as-one-repro
PYTHONDONTWRITEBYTECODE=1 python3 -m as_one.analysis.fixed_start_correction derive \
  --output /tmp/as-one-repro/fixed-start-nonidentical-83.json \
  --manifest /tmp/as-one-repro/fixed-start-nonidentical-83.manifest.json
PYTHONDONTWRITEBYTECODE=1 python3 -m as_one.analysis.fixed_start_correction report \
  --output-dir /tmp/as-one-repro/fixed-start-corrected-83
PYTHONDONTWRITEBYTECODE=1 python3 -m as_one.analysis.free_choice_comparison \
  --output-dir /tmp/as-one-repro/free-choice-comparison
PYTHONDONTWRITEBYTECODE=1 python3 -m as_one.analysis.glm_panel \
  --output-dir /tmp/as-one-repro/glm-5.3-panel
```

The canonical fixed-start, free-choice, GLM decision, trajectory, and spend
records are under `experiments/cazalets-2025/analysis/`. Each run has a
manifest under `experiments/cazalets-2025/model-replications/`.

## Semantic trajectories

Word2Vec and GloVe use exact lowercased lookup. MiniLM uses
`sentence-transformers/all-MiniLM-L6-v2` at revision
`1110a243fdf4706b3f48f1d95db1a4f5529b4d41`.

Example regeneration for the GLM fixed-start self-play trajectories:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m as_one.analysis.dyad_trajectories \
  --model-run glm-glm=experiments/cazalets-2025/model-replications/glm-5.3-panel/runs/fixed-start/glm-glm/glm53-fixed-start-glm-glm-v1 \
  --embedding all --mode exact \
  --output-root /tmp/as-one-repro/trajectories
```

The first use of Word2Vec, GloVe, or MiniLM may download model files. The exact
coverage and out-of-vocabulary exclusions are recorded beside each trajectory
output. The local Word2Vec and GloVe binaries are not committed. Their method
papers and model identifiers are verified. Repository-level checksums for the
binary vector files remain unavailable.

## Figures

Run the accepted figure scripts from the repository root:

```bash
export MPLCONFIGDIR=/tmp/as-one-mpl
python3 experiments/cazalets-2025/analysis/figures/make_act1_cumulative_convergence.py
python3 experiments/cazalets-2025/analysis/figures/make_path_efficiency_explainer.py
python3 experiments/cazalets-2025/analysis/figures/make_path_efficiency_dotplot.py
```

The scripts validate the expected checkpoints and write PNGs beside themselves.
The paper copies are under `paper/manuscript/assets/`.

## Paper build and verification

```bash
python3 paper/latex/build.py
python3 paper/latex/verification/verify.py
python3 paper/latex/verification/test_workflow.py
```

The build snapshots canonical Markdown and figures, resolves 21 citations,
checks generated hashes, rejects stale sources, and writes
`paper/latex/as-one-paper.pdf`.

Render the final PDF for inspection:

```bash
mkdir -p /tmp/as-one-pages
pdftoppm -png -r 120 paper/latex/as-one-paper.pdf /tmp/as-one-pages/page
```

## Clean-clone validation

A clean local clone at commit `b52a41874d07b7d18647bae00d7454d7d20033d2`
passed:

- all 105 unit tests;
- the paper build, verifier, and stale-build workflow test;
- fixed-start, free-choice, and GLM panel regeneration;
- all three figure generation scripts.

The regenerated fixed-start, free-choice, and GLM `summary.json` files matched
the committed SHA-256 values. The three regenerated PNGs matched the committed
assets byte-for-byte. The clean-clone PDF hash matched the workspace PDF hash.

## Inputs and provenance

- Human data: `experiments/cazalets-2025/human-baseline/`.
- Upstream source commit:
  `034c478f0db8d2e08d03ba4c93acf003008f6ab0`.
- Frozen game protocol: `experiments/cazalets-2025/protocol.md`.
- Model configurations and immutable run records:
  `experiments/cazalets-2025/model-replications/`.
- Claim ledger: `paper/claim-coverage.json`.
- Evidence anchors: `paper/evidence-map.md`.
- Citation roles and locators: `paper/bibliography-role-map.md`.

The human source commit is MIT licensed. Its attribution and license text are
retained in `THIRD_PARTY_NOTICES.md`. Extraction and de-identification are
documented in `experiments/cazalets-2025/human-baseline/DATA_PROVENANCE.md`.
The local harness is MIT licensed.

## Denominators and exclusions

- Human fixed-start source: 87 games. Four identical starts are excluded,
  leaving 83 nonidentical starts.
- Repeated fixed-start arms: 83 starts x 3 repetitions = 249 units.
- Repeated free-choice arms: 87 slots x 3 repetitions = 261 units.
- One free-choice Sol/DeepSeek protocol error is preserved and excluded from
  the 260-unit valid denominator.
- C2 uses matched games with at least four total rounds and pairs by canonical
  starting pair.
- Exact Word2Vec and GloVe lookup excludes any game with an out-of-vocabulary
  word. Missing embeddings are not treated as zero distance.

No paid rerun is required to reproduce the committed reports. API keys are not
part of the artifact.
