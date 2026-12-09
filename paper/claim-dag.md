# Paper Claim DAG

| Field | Value |
|---|---|
| Task | `aso-o32.9.1` |
| Review status | Root-orchestrator accepted 2026-12-07 |
| Scope authority | `SRC-OUTLINE` |
| Evidence authority | Machine-readable analysis outputs, then reports |
| Claim-status authority | `SRC-CLAIMS` and `SRC-PREREG` |
| Headline nodes | `claim:c1-speed`, `claim:c1-mixed`, `claim:c2` |
| Prose permission | Approved against this DAG; exact C2 numbers remain bounded by the evidence rules below |

## Source-of-truth map

Paths are relative to the repository root. Hashes are SHA-256 at review time.

| ID | Source | Locator | SHA-256 |
|---|---|---|---|
| `SRC-OUTLINE` | `paper/paper-outline.md` | All sections | `c2db843f8502cd5019207be1e34c2fa0b21402641323eff38ee20f5174108d28` |
| `SRC-CLAIMS` | `docs/research-claims.md` | C1, C2, Interpretation Rules | `4b822f0affa72694422d275da37e88d92639fe89fe4721c7f3f6bd1247db9ca3` |
| `SRC-PREREG` | `docs/preregistration-path-efficiency-glm.md` | Frozen C2 protocol | `f55e4df69e447b9c0a4396eca9961ca171844dc45eab748ee50c973f30a10e45` |
| `SRC-C2-REPORT` | `experiments/cazalets-2025/analysis/glm-5.3-panel/report-trajectory.md` | Primary, advance gate, decision, limits | `b71bf563be7ab06838d3d5359bba50e49352cec16a32cf43cab3952554140f66` |
| `SRC-C2-DECISION` | `experiments/cazalets-2025/analysis/glm-5.3-panel/decision-record.json` | `primary_path_efficiency`, `advance_gate`, `decision` | `88fcec58f0f58243be626a9200e93558a06d746f630e9df6af4bd6a472e3d692` |
| `SRC-GLM-REPORT` | `experiments/cazalets-2025/analysis/glm-5.3-panel/report.md` | Panel outcomes, corrected fixed-start context | `18824bf8e69221a89c34365097105340b126b2a6c0abef9d978485e6a5c0eaa3` |
| `SRC-GLM-SUMMARY` | `experiments/cazalets-2025/analysis/glm-5.3-panel/summary.json` | `arms`, `baselines` | `1612637173e0369e666e663ae517338562bc176e55763a24b8e712df40339049` |
| `SRC-FIXED-SUMMARY` | `experiments/cazalets-2025/analysis/fixed-start-corrected-83/summary.json` | `human`, `arms`, `paired` | `ac6aad6ae963833b41c2025d74d2731d22143a334a3162b7c2992d3d5b25fecc` |
| `SRC-FIXED-REPORT` | `experiments/cazalets-2025/analysis/fixed-start-corrected-83/report.md` | Outcomes, paired comparisons, limits | `74b34d9904fcb154394ab4aed48aa4594431ef7e85bc1bf78de3739395e506bd` |
| `SRC-FREE-SUMMARY` | `experiments/cazalets-2025/analysis/free-choice-comparison/summary.json` | `human`, `free_choice_arms`, paired contrasts | `2304cb3b3b007f114e5083db553e347b548951b1e883af8b314439425b04eea9` |
| `SRC-FREE-REPORT` | `experiments/cazalets-2025/analysis/free-choice-comparison/report.md` | Outcomes, timing, limits | `51bf30b5118b0001392cc95df36e0bb0be422ebd6fc678db453aa419841fc830` |
| `SRC-HUMAN-83` | `experiments/cazalets-2025/human-baseline/data/derived/fixed-start-nonidentical-83.json` | `n_games`, `n_matched`, `pairs` | `45288f1b7d6e7a179a9c18eabd5ec41d68a3c5f8350c07c63bbdf46a1f2c9f9d` |
| `SRC-PROTOCOL` | `experiments/cazalets-2025/protocol.md` | Initializations, Game, Analysis | `10c034569c87e0de514747e25647c6a57aa86c44886367ec80a0a60991e032d9` |
| `SRC-GAME` | `as_one/game.py` | `Game`, `record_round`, round properties | `e4872e5258c5b6ef12d559ed5c5aed0ecd70980704af3d72d3ff028571fe30cb` |
| `SRC-PATH-CODE` | `as_one/analysis/semantic.py` | `path_efficiency` | `d1f721586a02b519fb5355d021fd9d50805cfde35922aaf30e58734c771c3832` |
| `SRC-C2-TRAJ` | `experiments/cazalets-2025/analysis/glm-5.3-panel/trajectories/{word2vec,glove,minilm}/exact/trajectories.csv` | GLM fixed-start distances | See trajectory file map |
| `SRC-HUMAN-TRAJ` | `experiments/cazalets-2025/analysis/semantic-dyads/{word2vec,glove,minilm}/exact/trajectories.csv` | `population == human-human` | See trajectory file map |
| `SRC-ALL-TRAJ` | `experiments/cazalets-2025/analysis/trajectories-complete/{word2vec,glove,minilm}/exact/trajectories.csv` | Eight non-human, non-GLM-self model arms | See trajectory file map |
| `SRC-WUP` | `experiments/cazalets-2025/analysis/trajectories-complete/wordnet-wup/exact/manifest.json` | Populations and coverage | `b2e38a403cfd54a25a7f2684879bd0fa67b484d3eb74a3efa18413d2c6ebc7d2` |
| `SRC-WRITING` | `Assets/paper-guides/writing-guides/MULTI_RESULT_PAPER_CRASHCOURSE.md` | DAG, ordering, appendix, quantifier rules | `bacaa1a27b7e88a2fec273dfbd9105ccd780686ef55d4d6677723e963dd6a4ae` |

### Trajectory file map

| Source group | File | SHA-256 |
|---|---|---|
| `SRC-C2-TRAJ` | `experiments/cazalets-2025/analysis/glm-5.3-panel/trajectories/word2vec/exact/trajectories.csv` | `ef7eff98c4e86ddb7715b5e707d7eb7a3415073a5d900fe1afc47cb95406035b` |
| `SRC-C2-TRAJ` | `experiments/cazalets-2025/analysis/glm-5.3-panel/trajectories/glove/exact/trajectories.csv` | `dff3fc3724b3a4a7251850ce03c2c28b0000162a7fb33eaed77dabe16d0c6314` |
| `SRC-C2-TRAJ` | `experiments/cazalets-2025/analysis/glm-5.3-panel/trajectories/minilm/exact/trajectories.csv` | `186e9e66747ca6843af03adc6c370f8cdffe8adb9fba91a78312f84ab881a30e` |
| `SRC-HUMAN-TRAJ` | `experiments/cazalets-2025/analysis/semantic-dyads/word2vec/exact/trajectories.csv` | `f5824b23b9194d33219846f2620f96d5fa5f69896dcdef77b4985da0888526e8` |
| `SRC-HUMAN-TRAJ` | `experiments/cazalets-2025/analysis/semantic-dyads/glove/exact/trajectories.csv` | `a3c8f001b798afebee29ffe4c51ebb6665a91713df85f98026eb2fd24d3461a2` |
| `SRC-HUMAN-TRAJ` | `experiments/cazalets-2025/analysis/semantic-dyads/minilm/exact/trajectories.csv` | `3f6e2e52c94fa41cdaba7abaabd171cab500bd2017ba5a225fe11f8b8cfaaa51` |
| `SRC-ALL-TRAJ` | `experiments/cazalets-2025/analysis/trajectories-complete/word2vec/exact/trajectories.csv` | `c34bebe12f48cf66b2205fec32ea545d9446d1e1dd463a0eeef199d0cdec83bd` |
| `SRC-ALL-TRAJ` | `experiments/cazalets-2025/analysis/trajectories-complete/glove/exact/trajectories.csv` | `890184206089480e85c49a9e6c46f7fd638897e1de3922fb1f542eaef8a7a14d` |
| `SRC-ALL-TRAJ` | `experiments/cazalets-2025/analysis/trajectories-complete/minilm/exact/trajectories.csv` | `4a7c4cb595eab8df5916a1e52a2bbafaf9c0677c427fee77a19d568a0e463263` |

## Construction ledger

`critical` is the dependency closure of the headline nodes.

| ID | Type | Gloss | Source of truth | Status | Depends on | Critical | Target | Classification / boundary |
|---|---|---|---|---|---|---|---|---|
| `def:as-one` | Definition | Two players win only by submitting the same new valid word in one round. | `SRC-PROTOCOL`; `SRC-GAME` | locked | none | yes | Methods | Inline; engine and protocol agree |
| `def:init` | Definition | Fixed starts supply human first words; free choice makes first words outcomes. | `SRC-PROTOCOL`; `SRC-CLAIMS` | locked | `def:as-one` | yes | Methods | Inline; families remain separate |
| `def:match` | Definition | `p_match` is match within 16; timing is capped rounds, misses at 16. | `SRC-FREE-SUMMARY`; `SRC-CLAIMS` | locked | `def:as-one` | yes | Methods | Inline |
| `evidence:human-fixed` | Empirical-claim | 61/83 nonidentical fixed starts match by round 16, 73.5%. | `SRC-FIXED-SUMMARY`; `SRC-HUMAN-83` | locked | `def:init` | yes | Results C1 | Inline; four identical starts excluded |
| `evidence:sol-fixed` | Empirical-claim | Sol self-play matches 249/249 corrected fixed units; mean 2.2811 total rounds. | `SRC-FIXED-SUMMARY` | locked | `def:init`, `def:match` | yes | Results C1 | Inline; three repetitions per source pair |
| `evidence:mixed-fixed` | Empirical-claim | Mixed Sol/DeepSeek takes 2.1627 more rounds; 95% CI 1.8112-2.5201. | `SRC-FIXED-SUMMARY`; `SRC-FIXED-REPORT` | locked | `evidence:sol-fixed` | yes | Results C1 | Inline; 83 pairs; exploratory |
| `evidence:free-choice` | Empirical-claim | Humans match 65/87, 74.7%; model arms match 99.2-100%, mean 1.79-4.39. | `SRC-FREE-SUMMARY`; `SRC-FREE-REPORT` | locked | `def:match`, `def:init` | yes | Results C1 | Inline; protocol-aligned but exploratory |
| `evidence:glm-fixed` | Empirical-claim | GLM self-play matches 249/249, mean 2.98; mixed GLM arms mean 3.71-4.44. | `SRC-GLM-REPORT`; `SRC-GLM-SUMMARY` | locked | `def:init`, `def:match` | yes | Results C1 | Inline; corrected nonidentical starts |
| `claim:c1-speed` | Empirical-claim | Tested model dyads match more often and sooner than historical humans; exploratory. | `SRC-CLAIMS`; C1 evidence nodes | provisional | `evidence:human-fixed`, `evidence:sol-fixed`, `evidence:glm-fixed`, `evidence:free-choice` | yes | Results C1 | Needs-lock-before-submission; no general LLM superiority |
| `claim:c1-mixed` | Empirical-claim | Mixed model dyads take more rounds than matching self-play; exploratory. | `SRC-CLAIMS`; `SRC-FIXED-SUMMARY`; `SRC-FREE-SUMMARY`; `SRC-GLM-REPORT` | provisional | `evidence:mixed-fixed`, `evidence:free-choice`, `evidence:glm-fixed` | yes | Results C1 | Needs-lock-before-submission; no universal ranking |
| `def:path-eff` | Definition | Path efficiency is initial-normalized net reduction divided by total variation. | `SRC-PREREG`; `SRC-PATH-CODE` | locked | `def:as-one` | yes | Methods | Inline; higher means more direct |
| `assume:qualify` | Assumption | Path-efficiency sample requires matched games with at least four total rounds. | `SRC-PREREG`; `SRC-C2-DECISION` | locked | `def:path-eff` | yes | Methods | Inline; selection disclosed |
| `assume:pairing` | Assumption | Primary C2 contrast pairs human and GLM games by canonical starting pair. | `SRC-PREREG`; `SRC-C2-DECISION` | locked | `assume:qualify` | yes | Methods | Inline; GLM repetitions averaged within pair |
| `assume:embedding` | Assumption | Embedding distances proxy semantic separation; conclusions depend on registered embeddings. | `SRC-PREREG`; `SRC-CLAIMS` | locked | `def:path-eff` | yes | Methods | Inline; exact lookup and coverage reported |
| `evidence:glm-qualify` | Empirical-claim | GLM qualifying games: 50 Word2Vec, 49 GloVe, 55 MiniLM; gate passes. | `SRC-C2-DECISION`; `SRC-C2-REPORT` | locked | `assume:qualify` | yes | Results C2 | Inline; required count is 16 |
| `evidence:c2-decision` | Empirical-claim | Promotion passes with two embeddings excluding zero; MiniLM does not reverse. | `SRC-C2-DECISION`; `SRC-C2-REPORT` | locked | `def:path-eff`, `assume:embedding`, `assume:pairing`, `evidence:glm-qualify` | yes | Results C2 | Inline; qualitative promotion record only |
| `claim:c2` | Empirical-claim | GLM-5.3 fixed-start self-play exceeds matched human path efficiency under the frozen rule. | `SRC-C2-DECISION`; `SRC-CLAIMS` | locked | `evidence:c2-decision` | yes | Results C2 | Inline; no other dyad or initialization |
| `evidence:c2-reported` | Empirical-claim | Reported: +0.150 [-0.010,0.318]; +0.135 [0.010,0.247]; +0.198 [0.017,0.359]. | `SRC-C2-DECISION`; `SRC-C2-REPORT` | locked | `def:path-eff`, `assume:qualify`, `assume:pairing` | no | Results C2 numbers | Canonical promotion record; use the committed report's rounded values |
| `evidence:c2-recalc` | Empirical-claim | Recalculated: +0.1495 [-0.0104,0.3182]; +0.1339 [0.0074,0.2452]; +0.1967 [0.0252,0.3645]. | `SRC-C2-TRAJ`; `SRC-HUMAN-TRAJ`; `SRC-PATH-CODE` | needs-reverification | `def:path-eff`, `assume:qualify`, `assume:pairing` | no | Audit only | Sensitivity replay; it preserves direction and does not replace the frozen promotion record |
| `evidence:c2-unpaired` | Empirical-claim | Unpaired GLM-human sensitivity is positive in all three embeddings. | `SRC-C2-DECISION` | locked | `def:path-eff`, `assume:qualify` | no | Results C2 robustness | Inline; not preregistered |
| `evidence:pop-order` | Empirical-claim | Across embeddings, human mean path efficiency is lowest; self-play highest; mixed between. | `SRC-ALL-TRAJ`; `SRC-HUMAN-TRAJ`; `SRC-C2-TRAJ` | provisional | `def:path-eff`, `assume:qualify` | no | Figure 3 | Exploratory figure; no committed report |
| `lim:selection` | Remark | C2 uses selected matched games and only 10-13 paired starts. | `SRC-C2-REPORT`; `SRC-C2-DECISION` | locked | `claim:c2` | no | Limitations | Inline; game-length confounding remains |
| `lim:generalization` | Remark | Results do not establish general LLM superiority or universal model ranking. | `SRC-CLAIMS`; `SRC-C2-REPORT` | locked | `claim:c1-speed`, `claim:c1-mixed`, `claim:c2` | no | Limitations | Inline; historical human and harness differ |
| `lim:coverage` | Remark | Exact Word2Vec/GloVe excludes OOV games; MiniLM is the figure embedding. | `SRC-PREREG`; `SRC-OUTLINE`; `SRC-C2-DECISION` | locked | `assume:embedding` | no | Limitations | Inline; coverage by population required |
| `interpretation:shape` | Remark | C1 and C2 are consistent with a difference in convergence shape. | `claim:c1-speed`, `claim:c1-mixed`, `claim:c2` | provisional | `claim:c1-speed`, `claim:c1-mixed`, `claim:c2` | no | Discussion | Interpretation only; not an empirical claim |
| `mechanism:correlated-guesses` | Remark | Correlated successive model guesses could explain direct paths; untested. | `SRC-OUTLINE` | open-gap | `interpretation:shape` | no | Discussion | Hypothesis only; no direct test |
| `question:semantic-world` | Remark | Whether models inhabit different semantic worlds is not directly tested. | `SRC-OUTLINE`; `SRC-CLAIMS` | open-gap | `interpretation:shape` | no | Discussion | Behavioral probe only |
| `question:jepa-prh` | Remark | JEPA-trained model comparison and PRH implication remain unoperationalized. | `SRC-OUTLINE`; `SRC-CLAIMS` | open-gap | `question:semantic-world` | no | Future work | Open question; C4 gated |
| `question:wup` | Remark | No current path-efficiency report analyzes Wu-Palmer distances. | `SRC-WUP`; repository search | open-gap | `claim:c2` | no | Robustness | Required if outline keeps Wu-Palmer claim |
| `question:free-association` | Remark | No current repository artifact implements a free-association path-efficiency check. | Repository search; `SRC-CLAIMS` | open-gap | `claim:c2` | no | Robustness | Required if outline keeps free-association claim |
| `artifact:fig1` | Remark | Cumulative fixed-start convergence figure is not generated. | `SRC-OUTLINE`; C1 evidence nodes | open-gap | `claim:c1-speed`, `claim:c1-mixed` | no | Figure 1 | Planned asset |
| `artifact:fig2` | Remark | Path-efficiency explainer from GLM and human games is not generated. | `SRC-OUTLINE`; `SRC-C2-TRAJ`; `SRC-HUMAN-TRAJ` | open-gap | `def:path-eff` | no | Figure 2 | Planned asset |
| `artifact:fig3` | Remark | Ten-population path-efficiency dot plot is not generated. | `SRC-OUTLINE`; `evidence:pop-order` | open-gap | `evidence:pop-order` | no | Figure 3 | Planned exploratory asset |

## Verified numeric register

### C1 convergence evidence

| Fact | Value | Primary source | Verification |
|---|---|---|---|
| Human fixed-start match rate | `61/83 = 73.5%` | `SRC-FIXED-SUMMARY` | Matched |
| Sol fixed-start self-play | `249/249`, mean `2.2811245` rounds | `SRC-FIXED-SUMMARY` | Matched |
| Sol-A fixed-start mixed | `249/249`, mean `4.4859438` rounds | `SRC-FIXED-SUMMARY` | Matched |
| DeepSeek-A fixed-start mixed | `249/249`, mean `4.4016064` rounds | `SRC-FIXED-SUMMARY` | Matched |
| Mixed minus Sol self | `+2.1626506` rounds, `[1.8112450, 2.5200803]` | `SRC-FIXED-SUMMARY` | 83 pairs; 72 slower, 10 equal, 1 faster |
| Human free choice | `65/87 = 74.7%`, capped mean `7.6436782` | `SRC-FREE-SUMMARY` | Matched |
| Free-choice model range | match `99.2%-100%`, capped mean `1.7931034-4.3923077` | `SRC-FREE-SUMMARY` | Matched |
| GLM corrected fixed-start self | `249/249 = 100%`, mean `2.9759036` rounds | `SRC-GLM-SUMMARY` | Matched |
| Corrected fixed-start GLM mixed range | `98.8%-100%`, mean `3.7068273-4.4377510` rounds | `SRC-GLM-SUMMARY` | Matched |

### C2 narrow path-efficiency evidence

Direction is `GLM minus human`; all rows use the frozen promotion rule.

| Embedding | Paired starts | Current report effect | Current report 95% CI | Independent recalc effect | Independent recalc 95% CI |
|---|---:|---:|---|---:|---|
| Word2Vec | 10 | `+0.150` | `[-0.010, +0.318]` | `+0.1495` | `[-0.0104, +0.3182]` |
| GloVe | 10 | `+0.135` | `[+0.010, +0.247]` | `+0.1339` | `[+0.0074, +0.2452]` |
| MiniLM | 13 | `+0.198` | `[+0.017, +0.359]` | `+0.1967` | `[+0.0252, +0.3645]` |

| Check | Current value | Status |
|---|---|---|
| Qualifying GLM games | Word2Vec `50`, GloVe `49`, MiniLM `55` | Pass; minimum `16` |
| Embeddings excluding zero | GloVe, MiniLM | Pass |
| MiniLM sign | Not opposite to GLM-positive direction | Pass |
| Unpaired sensitivity | `+0.176 [0.086,0.266]`; `+0.105 [0.009,0.200]`; `+0.172 [0.083,0.260]` | Positive in all three; not preregistered |

## Claim boundaries

| Boundary | Required handling |
|---|---|
| C1 status | Exploratory; no held-out confirmatory behavioral test |
| C1 fixed-start timing | Report provides human match rate, not a full capped mean; use free-choice timing for capped-round comparison |
| C1 mixing | Mixed dyads can be slower than self-play; do not summarize every model dyad as equally fast |
| C2 population | GLM-5.3 fixed-start self-play versus historical human-human |
| C2 sample | Matched games with at least four total rounds; 10-13 paired starts |
| C2 W2V interval | Crosses zero; preserve in the paper |
| C2 robustness | Unpaired check is unregistered sensitivity evidence |
| Interpretation | Shape consistency does not demonstrate different semantic worlds or a mechanism |
| JEPA/PRH | Future question; no tested JEPA or PRH claim |
| Figures 1-3 | Planned assets; no current generated paper figures |

## Root decisions

| ID | Decision |
|---|---|
| `RD-1` | Figure 1 and the fixed-start timing statement use the 83 nonidentical starts with misses censored at round 16. The free-choice capped mean remains a separate corroborating comparison. |
| `RD-2` | The frozen decision record is the canonical C2 promotion record. The paper reports its rounded effects and intervals, while the independent trajectory replay is retained internally as a sensitivity check. |
| `RD-3` | Do not claim Wu-Palmer or free-association robustness. The outline sentence is narrowed to the checks supported by committed artifacts. |
| `RD-4` | Figure 3 is an exploratory descriptive display, not a confirmatory population-ranking claim. |
| `RD-5` | Say “matched games with at least four total rounds.” Do not call the selected sample “longest and hardest” without a difficulty measure. |
| `RD-6` | Keep “different semantic worlds” in the Discussion as an interpretation and future hypothesis, not an empirical claim. |

## Evidence-quality defects

| ID | Defect | Impact |
|---|---|---|
| `EQ-D1` | No committed generator for `report-trajectory.md` or `decision-record.json` | C2 exact values cannot be reproduced from the repository alone |
| `EQ-D2` | Trajectory recalculation changes borderline C2 intervals while preserving promotion direction | Do not place exact C2 numbers in skeleton prose as locked |
| `EQ-D3` | Preregistration requires mean and median confidence intervals; report gives mean intervals only | Median intervals are absent |
| `EQ-D4` | WordNet artifacts contain eight model populations and no `human-human` population | Outline claim that Wu-Palmer robustness holds is unsupported |
| `EQ-D5` | No free-association path-efficiency artifact exists in the repository | Outline free-association robustness claim is unsupported |
| `EQ-D6` | Ten-population ordering has raw trajectory coverage but no committed analysis or figure | Figure 3 remains exploratory |
| `EQ-D7` | Fixed-start human report gives `5.07 among wins`, not a cap-censored match-time mean | Fixed-start “sooner” wording needs the separate free-choice estimand |
| `EQ-D8` | No materialized Figures 1-3 under `paper/manuscript/assets/` | Figure slots are planning targets only |

## Critical-path computation

Traversal starts at `claim:c1-speed`, `claim:c1-mixed`, and `claim:c2` and follows `depends_on`.

`C1 closure`: `def:as-one`, `def:init`, `def:match`, `evidence:human-fixed`, `evidence:sol-fixed`, `evidence:mixed-fixed`, `evidence:free-choice`, `evidence:glm-fixed`, `claim:c1-speed`, `claim:c1-mixed`.

`C2 closure`: `def:as-one`, `def:path-eff`, `assume:qualify`, `assume:pairing`, `assume:embedding`, `evidence:glm-qualify`, `evidence:c2-decision`, `claim:c2`.

Off-critical-path classifications:

| ID group | Classification |
|---|---|
| `evidence:c2-reported`, `evidence:c2-recalc` | Audit only until numeric generator is recovered |
| `evidence:c2-unpaired` | Supporting robustness |
| `evidence:pop-order` | Exploratory Figure 3 material |
| `lim:*` | Inline claim boundaries |
| `interpretation:*`, `mechanism:*` | Discussion only |
| `question:*` | Discussion or future work |
| `artifact:*` | Planned paper assets |
