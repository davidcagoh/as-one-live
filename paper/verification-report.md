# Verification Evidence Report

## Scope

This report verifies the inspection manuscript against the current repository
state. It checks claims, numeric anchors, citations, figure generation, the
canonical-to-LaTeX build, tests, and rendered pages.

Final inspection artifact:

- PDF: `paper/latex/as-one-paper.pdf`
- PDF SHA-256: `0ebe45c70df848b78d471d533f5bda6e728573a96a1fd1cd8aa8ff49cfafe96e`
- Pages: 13
- Citations: 21
- LaTeX workflow status: pass

## Claim ledger

The atomic checker returned:

- 20/20 claims covered;
- 38/38 evidence anchors valid;
- 11/11 required reader locations present;
- no orphan claims;
- no dependency cycles.

Command:

```bash
python3 Assets/writing-skills/paper-compression/scripts/check_claim_coverage.py \
  paper/claim-coverage.json --base-dir . --json
```

## Numeric verification

| Manuscript claim | Current source | Result |
|---|---|---|
| 16 total rounds including the starting pair | `experiments/cazalets-2025/protocol.md`; game code and tests | Verified |
| Human fixed-start match: 61/83 = 73.5% | `fixed-start-corrected-83/summary.json`; 83-pair packet | Verified |
| Human fixed-start censored mean: 7.96 | Recalculated from the 61 matches within 16 and 22 starts censored at 16 | Verified |
| Sol self-play: 249/249, mean 2.28 | `fixed-start-corrected-83/summary.json` | Verified: 2.2811 |
| DeepSeek self-play: 83/83, mean 2.67 | Fixed-start figure source and summary | Verified: 2.67 |
| GLM self-play: 249/249, mean 2.98 | `glm-5.3-panel/summary.json` | Verified: 2.9759 |
| Sol/DeepSeek mixed fixed starts: 249/249, means 4.49 and 4.40 | `fixed-start-corrected-83/summary.json` | Verified: 4.4859 and 4.4016 |
| Mixed minus Sol self-play: 2.16 [1.81, 2.52] | `fixed-start-corrected-83/summary.json` | Verified: 2.1627 [1.8112, 2.5201] |
| Mixed timing direction: 72 slower, 10 equal, 1 faster | `fixed-start-corrected-83/summary.json` | Verified |
| Human free choice: 65/87 = 74.7%, capped mean 7.64 | `free-choice-comparison/summary.json` | Verified: 74.71%, 7.6437 |
| Free-choice model match range: 99.2%-100% | `free-choice-comparison/summary.json` | Verified |
| Free-choice model capped mean range: 1.79-4.39 | `free-choice-comparison/summary.json` | Verified |
| C2 paired starts: 10 Word2Vec, 10 GloVe, 13 MiniLM | `glm-5.3-panel/decision-record.json` | Verified |
| C2 advance-gate samples: 50, 49, 55 | `glm-5.3-panel/decision-record.json` | Verified |
| Word2Vec: +0.150 [-0.010, +0.318] | `glm-5.3-panel/decision-record.json` | Verified |
| GloVe: +0.135 [+0.010, +0.247] | `glm-5.3-panel/decision-record.json` | Verified |
| MiniLM: +0.198 [+0.017, +0.359] | `glm-5.3-panel/decision-record.json` | Verified |
| Fixed-start embedding coverage: 74/87 and 249/261; 79/87 and 252/261; 87/87 and 261/261 | Trajectory coverage files and GLM report | Verified |
| Figure 3 population means: 0.555 to 0.750 | Canonical dot-plot script validation | Verified |

The paper keeps C1 exploratory, promotes only the narrow C2 GLM-5.3
fixed-start self-play claim, reports the Word2Vec interval crossing zero, and
marks Figure 3 exploratory. It makes no Wu-Palmer, free-association,
direction-change, general-superiority, PRH, JEPA, or semantic-world claim.

## Citation verification

- All 21 manuscript citation keys occur in `paper/manuscript/references.bib`.
- All 21 keys have a `verified` entry in `paper/bibliography-role-map.md`.
- The role map records the authoritative metadata and locator or artifact
  provenance for each key.
- The LaTeX build resolved all 21 cited works with no undefined citation.
- Narrative citations were checked in the rendered PDF for duplicate authors
  and corrected.
- References begin under a visible `References` heading on page 12.

## Figure verification

| Figure | Canonical generated artifact | SHA-256 |
|---|---|---|
| Fixed-start convergence | `fig1-fixed-start-convergence.png` | `fe26aa42736232e54e3730353c054e19a05cc53252f69c778c7978562fe3473e` |
| Path-efficiency explainer | `fig2-path-efficiency-explainer.png` | `35b7e0015a59fca31d188a883e5ea7486e22607f622f0441d52b2b977d5f8cf3` |
| Ten-population dot plot | `fig3-path-efficiency-populations.png` | `ac203831a05d4cc49a2023b55cd2581dee88df2fad5f98c27a2f8c3ecef7e408` |

All three assets were regenerated from the accepted scripts in
`experiments/cazalets-2025/analysis/figures/`. Each regenerated PNG matched the
paper asset byte-for-byte.

The scripts reproduced the expected checkpoints:

- human convergence: 61/83 = 73.5%;
- self-play panels: 100% within the cap;
- explainer efficiencies: 1.00 and 0.21;
- all ten dot-plot means and intervals: expected values and counts.

Figure titles and annotations now identify tested self-play panels, historical
humans, and the exploratory population display.

## Build and rendered-artifact checks

Commands passed:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests
ruff check .
python3 paper/latex/build.py
python3 paper/latex/verification/verify.py
python3 paper/latex/verification/test_workflow.py
```

Results:

- 105 unit tests passed;
- Ruff passed;
- clean rebuild produced 13 pages and 21 citations;
- source-hash manifest matched canonical Markdown, bibliography, assets,
  generated LaTeX, and PDF;
- stale-build rejection and edit/rebuild workflow tests passed;
- text extraction found no unresolved placeholders, citation keys, or `??`.

All 13 pages were rendered to PNG and inspected. Pages 6, 7, and 9 were also
inspected at full page resolution for the three figures. The final checks found
no clipped text, overlap, missing glyphs, duplicated author-year citations, or
missing section headings.

A clean local clone at commit
`b52a41874d07b7d18647bae00d7454d7d20033d2` passed all 105 tests, the paper
build and workflow verifier, the three archived analysis regenerations, and the
three figure generators. The regenerated archives and figures matched the
committed hashes byte-for-byte, and the clean-clone PDF hash matched the
workspace PDF.

## Residual open items

- The exact C2 qualification, pairing, bootstrap, and promotion calculation is
  recorded in the frozen decision record. The record is canonical for this
  paper, while a committed end-to-end generator remains gap `G1`.
- The independent C2 recalculation differs slightly from the frozen rounded
  decision record. The manuscript uses the frozen values and does not substitute
  the recalculation.
- The exact local binary vector files for `word2vec-google-news-300` and
  `glove-wiki-gigaword-100` lack repository-level checksums and license records.
  The method papers and model identifiers are verified, and this provenance
  gap remains visible.
- Historical human games and API model games used different interfaces and
  execution contexts. The manuscript reports this as a substantive limitation.
- Venue-specific submission formatting and external submission approval remain
  outside this inspection-paper gate.
