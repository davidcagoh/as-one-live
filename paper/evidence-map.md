# Evidence Map

| Field | Value |
|---|---|
| Task | `aso-o32.9.4` |
| Repository snapshot | `research/paper-workflow` at `215d9c903d8af0a8ae77506b19c4285440a5f864` |
| Scope authority | `paper/claim-dag.md`, `docs/research-claims.md`, and `paper/paper-outline.md` |
| Evidence order | Machine-readable output first, then committed report, then claim register |
| Status terms | `locked`, `supported`, `exploratory`, `provisional`, `needs-reverification`, `open-gap`, `planned` |

This map does not turn a report's rounding into a new calculation. Full-precision
values come from JSON/CSV. Rounded values are identified as report or decision-
record values. A path plus SHA-256 identifies the reviewed bytes.

## Artifact anchors

All paths are relative to the repository root. Unless stated otherwise, "snapshot"
means `git show 215d9c903d8af0a8ae77506b19c4285440a5f864:<path>`.

| ID | Immutable artifact and locator | SHA-256 |
|---|---|---|
| `A01` | `paper/paper-outline.md` | `c2db843f8502cd5019207be1e34c2fa0b21402641323eff38ee20f5174108d28` |
| `A02` | `docs/research-claims.md` | `4b822f0affa72694422d275da37e88d92639fe89fe4721c7f3f6bd1247db9ca3` |
| `A03` | `docs/preregistration-path-efficiency-glm.md` | `f55e4df69e447b9c0a4396eca9961ca171844dc45eab748ee50c973f30a10e45` |
| `A04` | `experiments/cazalets-2025/analysis/fixed-start-corrected-83/summary.json` | `ac6aad6ae963833b41c2025d74d2731d22143a334a3162b7c2992d3d5b25fecc` |
| `A05` | `experiments/cazalets-2025/analysis/fixed-start-corrected-83/arm_outcomes.csv` | `7d97d92f55005d874ff4f8cdbfcb2bb8ec474c3a702bf22614ece8e4a26c0520` |
| `A06` | `experiments/cazalets-2025/analysis/fixed-start-corrected-83/pair_differences.csv` | `e3dd0e40f52b8376848e64ec72aed94f0315292a3856d10cd0a6d5853b95f316` |
| `A07` | `experiments/cazalets-2025/analysis/fixed-start-corrected-83/report.md` | `74b34d9904fcb154394ab4aed48aa4594431ef7e85bc1bf78de3739395e506bd` |
| `A08` | `experiments/cazalets-2025/analysis/free-choice-comparison/summary.json` | `2304cb3b3b007f114e5083db553e347b548951b1e883af8b314439425b04eea9` |
| `A09` | `experiments/cazalets-2025/analysis/free-choice-comparison/arms.csv` | `c851fdc2b742b198392c533fad754cacf48ad9e8e73d0fe68255f8e645416ca8` |
| `A10` | `experiments/cazalets-2025/analysis/free-choice-comparison/report.md` | `51bf30b5118b0001392cc95df36e0bb0be422ebd6fc678db453aa419841fc830` |
| `A11` | `experiments/cazalets-2025/analysis/glm-5.3-panel/summary.json` | `1612637173e0369e666e663ae517338562bc176e55763a24b8e712df40339049` |
| `A12` | `experiments/cazalets-2025/analysis/glm-5.3-panel/arms.csv` | `63bfd017521f4a7020e87d4c422bc5f995475a72a3111dd3f8872a359fea136f` |
| `A13` | `experiments/cazalets-2025/analysis/glm-5.3-panel/token_spend.csv` | `3150ecf32208fc3c43d355b8a34a8211ae5b8f845fe74dac07374e6c9804bf19` |
| `A14` | `experiments/cazalets-2025/analysis/glm-5.3-panel/report.md` | `18824bf8e69221a89c34365097105340b126b2a6c0abef9d978485e6a5c0eaa3` |
| `A15` | `experiments/cazalets-2025/analysis/glm-5.3-panel/report-trajectory.md` | `b71bf563be7ab06838d3d5359bba50e49352cec16a32cf43cab3952554140f66` |
| `A16` | `experiments/cazalets-2025/analysis/glm-5.3-panel/decision-record.json` | `88fcec58f0f58243be626a9200e93558a06d746f630e9df6af4bd6a472e3d692` |
| `A17` | `experiments/cazalets-2025/human-baseline/data/derived/fixed-start-nonidentical-83.json` | `45288f1b7d6e7a179a9c18eabd5ec41d68a3c5f8350c07c63bbdf46a1f2c9f9d` |
| `A18` | `experiments/cazalets-2025/protocol.md` | `10c034569c87e0de514747e25647c6a57aa86c44886367ec80a0a60991e032d9` |
| `A19` | `as_one/game.py` | `e4872e5258c5b6ef12d559ed5c5aed0ecd70980704af3d72d3ff028571fe30cb` |
| `A20` | `as_one/analysis/semantic.py` | `d1f721586a02b519fb5355d021fd9d50805cfde35922aaf30e58734c771c3832` |
| `A21` | `experiments/cazalets-2025/analysis/glm-5.3-panel/trajectories/word2vec/exact/trajectories.csv` | `ef7eff98c4e86ddb7715b5e707d7eb7a3415073a5d900fe1afc47cb95406035b` |
| `A22` | `experiments/cazalets-2025/analysis/glm-5.3-panel/trajectories/glove/exact/trajectories.csv` | `dff3fc3724b3a4a7251850ce03c2c28b0000162a7fb33eaed77dabe16d0c6314` |
| `A23` | `experiments/cazalets-2025/analysis/glm-5.3-panel/trajectories/minilm/exact/trajectories.csv` | `186e9e66747ca6843af03adc6c370f8cdffe8adb9fba91a78312f84ab881a30e` |
| `A24` | `experiments/cazalets-2025/analysis/semantic-dyads/word2vec/exact/trajectories.csv` | `f5824b23b9194d33219846f2620f96d5fa5f69896dcdef77b4985da0888526e8` |
| `A25` | `experiments/cazalets-2025/analysis/semantic-dyads/glove/exact/trajectories.csv` | `a3c8f001b798afebee29ffe4c51ebb6665a91713df85f98026eb2fd24d3461a2` |
| `A26` | `experiments/cazalets-2025/analysis/semantic-dyads/minilm/exact/trajectories.csv` | `3f6e2e52c94fa41cdaba7abaabd171cab500bd2017ba5a225fe11f8b8cfaaa51` |
| `A27` | `experiments/cazalets-2025/analysis/trajectories-complete/word2vec/exact/trajectories.csv` | `ace5b74313936bfc810771fb454eea6f528a91710986e733c9d82afd687c3ac2` |
| `A28` | `experiments/cazalets-2025/analysis/trajectories-complete/glove/exact/trajectories.csv` | `9ca3460645bf547ee8e03185bf5639a2052ce5ae6ee1eda2ff4e8e4f555c2102` |
| `A29` | `experiments/cazalets-2025/analysis/trajectories-complete/minilm/exact/trajectories.csv` | `a6a48ae678912e8c38b5cf0eb016d5ac5418b4f77cb0fca55dd769c0ca016ec1` |
| `A30` | `experiments/cazalets-2025/analysis/trajectories-complete/wordnet-wup/exact/manifest.json` | `b2e38a403cfd54a25a7f2684879bd0fa67b484d3eb74a3efa18413d2c6ebc7d2` |
| `A31` | `experiments/cazalets-2025/analysis/semantic-trajectories/report.md` | `88180f7bee8c724fd16fab6f13ab4f4a75a69f613dea3146790a8fa87da6613c` |
| `A32` | `experiments/cazalets-2025/analysis/semantic-dyads/word2vec/exact/report.md` | `d6d21a03aab8a5ec74e9002a7fefa1764c6741ae2f424a52276a6a29e896df26` |
| `A33` | `experiments/cazalets-2025/analysis/semantic-dyads/glove/exact/report.md` | `8d71122df16cb6ffc08c16edb37f81479d6bb08097c0fee19efd15e96a1bcee9` |
| `A34` | `experiments/cazalets-2025/analysis/semantic-dyads/minilm/exact/report.md` | `c0dad79d25ff9966e6d16fc5ee2bae90b1057e226c5dce873146267854c9dbd2` |
| `A35` | `experiments/cazalets-2025/analysis/trajectory-shape-qualification/report.md` | `2357b4de247d56c5108f495c82e682e5df53dcb59232ba1497aa1befba501c47` |
| `A36` | `experiments/cazalets-2025/analysis/reduction-timing-qualification/report.md` | `a51eee8a6e4e4d2193514bca3ab24b0d6524f44f605b662ed2d6b7959529a535` |
| `A37` | `experiments/cazalets-2025/analysis/length-conditional-qualification/report.md` | `b63772b311f6c0d52dcff1692135ae5ff302bbcdec7ffcc68ec1c18302e0c377` |
| `A38` | `paper/manuscript/assets/fig1-fixed-start-convergence.png` | `debbc33d129e12b8e96491e58fb5519d4ff5f02c1116fe5570cd12e995907ded` |
| `A39` | `paper/manuscript/assets/fig2-path-efficiency-explainer.png` | `35b7e0015a59fca31d188a883e5ea7486e22607f622f0441d52b2b977d5f8cf3` |
| `A40` | `paper/manuscript/assets/fig3-path-efficiency-populations.png` | `ac203831a05d4cc49a2023b55cd2581dee88df2fad5f98c27a2f8c3ecef7e408` |

The eight analysis reports read for this task are `A07`, `A10`, `A14`, `A15`,
`A31`, `A32`, `A33`, and `A34`. Reports `A35`-`A37` are metric-qualification
records cited by the claim register; they do not create paper results.

## Run and design anchors

Each manifest anchors its adjacent `results/*.json` run directory. The hash is
for the manifest, not a canonical directory archive; per-result files are not
individually hashed by the repository.

| ID | Run manifest | SHA-256 | Used by |
|---|---|---|---|
| `RUN-FIX-SOL` | `experiments/cazalets-2025/model-replications/gpt-6.2-sol-r16-reasoning-low/runs/cazalets-gpt-6-2-sol-r16-89ba163a-dc2fb485/manifest.json` | `f693ef4d6d9758c20d6b1878ac518171a3f3b8425c83a5befc9dc61bbc6b7b8b` | `A04` Sol self-play |
| `RUN-FIX-SOL-MIX` | `experiments/cazalets-2025/model-replications/gpt-6.2-sol-vs-deepseek-v4.1-flash/runs/cazalets-gpt-6-2-sol-vs-deepseek-v4-1-flash-r16-89ba163a-a5a28921/manifest.json` | `62fe45dd4fbc426bb1ae60735250f11c6f8cfb34936abe3e785ae3d0fcc57727` | `A04` Sol-A mixed |
| `RUN-FIX-DS-MIX` | `experiments/cazalets-2025/model-replications/gpt-6.2-sol-vs-deepseek-v4.1-flash/runs/cazalets-deepseek-v4-1-flash-vs-gpt-6-2-sol-r16-89ba163a-49b8b52b/manifest.json` | `13a48711c3854d0bcf63db3520797773c2f68fb8381aa8d641e5ecd823bc6a9d` | `A04` DeepSeek-A mixed |
| `RUN-FIX-SOL-MIX-TOPUP` | `experiments/cazalets-2025/model-replications/gpt-6.2-sol-vs-deepseek-v4.1-flash/runs/cazalets-gpt-6-2-sol-vs-deepseek-v4-1-flash-r16-ddb6307b-4d1df4c8/manifest.json` | `1d818fb9f0673e57ed9e4fee9cb56cfac272980ac95c40b7b4b8a70fb0013bfc` | `A04` Sol-A top-up |
| `RUN-FIX-DS-MIX-TOPUP` | `experiments/cazalets-2025/model-replications/gpt-6.2-sol-vs-deepseek-v4.1-flash/runs/cazalets-deepseek-v4-1-flash-vs-gpt-6-2-sol-r16-ddb6307b-a94c8ecd/manifest.json` | `c1f487c243772766583d3773fc38163274ab7ee88bbc479c3f3ea642238ccc2e` | `A04` DeepSeek-A top-up |
| `RUN-FREE-SOL` | `experiments/cazalets-2025/free-choice/runs/sol-sol/free-choice-sol-sol-v1/manifest.json` | `a08eb6d230391ac91cff27d4efa77803502a36432629bead11b790ea58ca07e1` | `A08` Sol self |
| `RUN-FREE-DS` | `experiments/cazalets-2025/free-choice/runs/deepseek-deepseek/free-choice-deepseek-deepseek-v1/manifest.json` | `a3d2ee82dce101bcaae49367bcced23ea4dacec8c79d6d87ba3b8667d1766920` | `A08` DeepSeek self |
| `RUN-FREE-SOL-DS` | `experiments/cazalets-2025/free-choice/runs/sol-deepseek/free-choice-sol-deepseek-v1/manifest.json` | `0914141302fa13168a166e455ad0a66eba2d6526ff1118ec58e97a2b821d1150` | `A08` Sol/DeepSeek |
| `RUN-FREE-DS-SOL` | `experiments/cazalets-2025/free-choice/runs/deepseek-sol/free-choice-deepseek-sol-v1/manifest.json` | `9b0063a425319693abcf1784247006bfbc235648478be6d2bbd859703fb9e0e0` | `A08` DeepSeek/Sol |
| `RUN-GLM-PANEL` | `experiments/cazalets-2025/model-replications/glm-5.3-panel/panel.json` | `752364b98a0034fe2e82de54db460f1cd9673256cd1521a891a8033cd15083e4` | Frozen ten-arm design for `A11`/`A14` |
| `RUN-GLM-F-DS-GLM` | `experiments/cazalets-2025/model-replications/glm-5.3-panel/runs/free-choice/deepseek-glm/glm53-free-choice-deepseek-glm-v1/manifest.json` | `c887033230b8a925e3d54edd53f469182f5205f427395d5b9f20024bb6413365` | `A11` free DeepSeek/GLM |
| `RUN-GLM-F-GLM-DS` | `experiments/cazalets-2025/model-replications/glm-5.3-panel/runs/free-choice/glm-deepseek/glm53-free-choice-glm-deepseek-v1/manifest.json` | `5eb8e646355408bdf07b5a0e81a23771794289823ff74d1e5cca53d8a6221367` | `A11` free GLM/DeepSeek |
| `RUN-GLM-F-GLM-GLM` | `experiments/cazalets-2025/model-replications/glm-5.3-panel/runs/free-choice/glm-glm/glm53-free-choice-glm-glm-v1/manifest.json` | `ec7a9dd2141969353cca71398a69413159913ab6fc20071e217e3f85a3781c0d` | `A11` free GLM self |
| `RUN-GLM-F-GLM-SOL` | `experiments/cazalets-2025/model-replications/glm-5.3-panel/runs/free-choice/glm-sol/glm53-free-choice-glm-sol-v1/manifest.json` | `95b88041b41c24e8f76e67eff6869b14ee9ad72c919e3ff8a006b279ebdb8d82` | `A11` free GLM/Sol |
| `RUN-GLM-F-SOL-GLM` | `experiments/cazalets-2025/model-replications/glm-5.3-panel/runs/free-choice/sol-glm/glm53-free-choice-sol-glm-v1/manifest.json` | `a86e4b91c773900fe59a9e92ec5fd2d3e2d5487498749683abc6d9433e0fc097` | `A11` free Sol/GLM |
| `RUN-GLM-X-DS-GLM` | `experiments/cazalets-2025/model-replications/glm-5.3-panel/runs/fixed-start/deepseek-glm/glm53-fixed-start-deepseek-glm-v1/manifest.json` | `05d066566af101554fcd21946d76fddfa7078d0d6976f80ef072c327b6017926` | `A11` fixed DeepSeek/GLM |
| `RUN-GLM-X-GLM-DS` | `experiments/cazalets-2025/model-replications/glm-5.3-panel/runs/fixed-start/glm-deepseek/glm53-fixed-start-glm-deepseek-v1/manifest.json` | `b6821ff5d4a11d68acd02f636c5113507a2e75fa62c999fd570daec03038c296` | `A11` fixed GLM/DeepSeek |
| `RUN-GLM-X-GLM-GLM` | `experiments/cazalets-2025/model-replications/glm-5.3-panel/runs/fixed-start/glm-glm/glm53-fixed-start-glm-glm-v1/manifest.json` | `c618258b0a288c0a146b3c804d95595ee7886354aede6b060b49751ccf813057` | C2 trajectory source and `A11` fixed GLM self |
| `RUN-GLM-X-GLM-SOL` | `experiments/cazalets-2025/model-replications/glm-5.3-panel/runs/fixed-start/glm-sol/glm53-fixed-start-glm-sol-v1/manifest.json` | `eb22276381a06675bdd4ce75c70c73b5d6f613ffb5d02fb6221eb43d1f5576c4` | `A11` fixed GLM/Sol |
| `RUN-GLM-X-SOL-GLM` | `experiments/cazalets-2025/model-replications/glm-5.3-panel/runs/fixed-start/sol-glm/glm53-fixed-start-sol-glm-v1/manifest.json` | `fd0c4856f92afabfee05f455a05ee27358810c79a66c63494b5d4280dacdb2cd` | `A11` fixed Sol/GLM |

Source-paper anchors are recorded in `paper/bibliography-role-map.md`.
`cazalets2025human` is the human baseline source; `cazalets2025benchmark`
supplies the game/benchmark context; representation and future-work citations
do not supply empirical results.

## DAG node coverage

`N/A` means no empirical denominator. "Locked" means claim status is fixed in
the accepted DAG, not that every upstream calculation has a committed generator.

| DAG node | Status | Evidence and locator | Denominator and exclusions | Reproduction or gap |
|---|---|---|---|---|
| `def:as-one` | locked | `A18` Initializations and Game; `A19` `Game`, `record_round`, round properties | One game; both valid moves must be equal in the same round | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest tests.test_run_game` |
| `def:init` | locked | `A18` Initializations; `A02` C1 | `fixed_start`: supplied source start; `free_choice`: first move is an outcome; families separate | Run `python3 run_game.py --pair ...` or `--free`; no derived numeric claim |
| `def:match` | locked | `A18` Game; `A08` `round_cap`, `primary_estimands.human` | Cap 16 total source rounds; nonmatch/error timing censored at 16 for timing estimates | `as-one-free-choice-comparison`; see command `R3` |
| `evidence:human-fixed` | locked | `A04` `human`; `A17` `n_games`, `n_matched`, `pairs` | 61/83, 73.5%; four identical starts excluded from the 87 source games | `R1` then `R2`; source packet is atomic and hashed |
| `evidence:sol-fixed` | locked | `A04` `arms.sol_self`; `A05` `sol_self` | 83 games x 3 repetitions = 249 corrected units; 249 matches; mean 2.2811245 total rounds; identical starts excluded | `R2`; archived checkpoints only |
| `evidence:mixed-fixed` | locked | `A04` `paired.mixed_minus_self`; `A06`; `A07` | 83 source games; 249 units per mixed arm; repetitions averaged within game; 3 repetitions are not independent games | `R2`; archived checkpoints only |
| `evidence:free-choice` | locked | `A08` `human`, `free_choice_arms`, `human_contrasts`, `paired_free_choice`; `A09`; `A10` | Human 87 games; each model arm 261 units = 87 slots x 3. Sol/DeepSeek has 1 protocol error and 260 valid units | `R3` |
| `evidence:glm-fixed` | locked | `A11` `arms.*.corrected_83`, `baselines.human_fixed_nonidentical`; `A12`; `A14` | 83 games x 3 repetitions = 249 units per fixed arm; four identical starts excluded | `R4` regenerates panel summary/table/report, not C2 decision |
| `claim:c1-speed` | provisional | `A02` C1; `A04`, `A08`, `A11` | Historical-human and LLM samples are not matched populations; C1 remains exploratory | No single generator; synthesis only. Narrow wording required below |
| `claim:c1-mixed` | provisional | `A02` C1; `A04` paired; `A08` paired; `A11` corrected and free arms | Fixed pairs: 83 games. Free slots: 87; repetitions averaged within slot | No single generator; synthesis only. Do not generalize to all mixed dyads |
| `def:path-eff` | locked | `A03` formula; `A20` `path_efficiency`; `tests/test_cazalets_semantic.py` | Per unit; initial-normalized net reduction divided by total variation | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest tests.test_cazalets_semantic` |
| `assume:qualify` | locked | `A03`; `A16` `qualifying_games` | Matched games with at least 4 total rounds | Exact implementation generator missing; see `G1` |
| `assume:pairing` | locked | `A03`; `A16` `statistical_procedure`, `paired_pairs` | Canonical starting pair; GLM repetitions averaged before resampling; 10/10/13 paired starts | Exact implementation generator missing; see `G1` |
| `assume:embedding` | locked | `A03`; manifests under `A21`-`A26`; `A15` Limits | Exact Word2Vec/GloVe lookup and pinned MiniLM revision; OOV removed, missing embeddings are not zero | `R5` for trajectory outputs; C2 aggregation gap `G1` |
| `evidence:glm-qualify` | locked | `A16` `advance_gate`; `A15` Advance gate | 50 Word2Vec, 49 GloVe, 55 MiniLM qualifying GLM self-play units; minimum 16 | Exact promotion calculation not committed; `G1` |
| `evidence:c2-decision` | locked | `A16`; `A15` Decision | Promotion requires two intervals excluding zero, MiniLM not reversing, and gate pass | Frozen decision record is canonical; exact generator absent, `G1` |
| `claim:c2` | locked | `A16` `decision`; `A02` C2 Latest decision | GLM-5.3 fixed-start self-play versus historical human-human; 10-13 paired starts; matched >=4 rounds | Report/decision values are canonical; no general dyad or free-choice claim |
| `evidence:c2-reported` | locked | `A16` `primary_path_efficiency`; `A15` Primary | Paired starts 10/10/13; reported, rounded values | `G1`: decision/report generator missing |
| `evidence:c2-recalc` | needs-reverification | `paper/claim-dag.md`; `A21`-`A26`; `A20` | Same eligibility rule claimed: exact coverage, matched, >=4 total rounds, canonical pairing | No committed artifact or generator; do not replace frozen values |
| `evidence:c2-unpaired` | locked | `A16` `sensitivity_unpaired`; `A15` caveat | All qualifying units: 28-34 human and 49-55 GLM depending on embedding; unregistered sensitivity | Exact unpaired aggregation generator missing; `G1` |
| `evidence:pop-order` | provisional | `A21`-`A29`; coverage CSVs beside those paths | Eight non-human, non-GLM-self arms plus human-human and GLM self; exact OOV exclusions vary | No committed aggregate or Figure 3. Exploratory description only; `G3` |
| `lim:selection` | locked | `A15` Limits; `A16` `qualifying_games`; `A02` C2 | Matched games with >=4 total rounds; 10-13 paired starts; game-length confounding remains | No separate numeric claim |
| `lim:generalization` | locked | `A02` Interpretation Rules; `A10`; `A15` Limits | Historical human interface/population differs; no held-out confirmatory behavioral run | No separate numeric claim |
| `lim:coverage` | locked | `A03`; manifests and coverage for `A21`-`A26`; `A02` C2 | Exact coverage: human 74/87 W2V, 79/87 GloVe, 87/87 MiniLM; GLM self 249/261, 252/261, 261/261 | `R5`; report coverage and exclusions |
| `interpretation:shape` | provisional | `A02`; `A15` Interpretation; C1 and C2 anchors | Synthesis only; no shape estimand survived qualification | Do not turn into empirical claim or mechanism |
| `mechanism:correlated-guesses` | open-gap | `A01` Interpretation | No direct test, denominator, or output | Hypothesis only |
| `question:semantic-world` | open-gap | `A01` Motivation/Interpretation; `A02` Interpretation Rules | No direct semantic-world measurement | Behavioral-probe interpretation only |
| `question:jepa-prh` | open-gap | `A01` Open questions; `A02` C4 | No JEPA player, pilot, or PRH test in repository | Future-work question; citations do not supply evidence |
| `question:wup` | open-gap | `A30`; repository search | Eight model populations; no `human-human`; no path-efficiency report | Do not claim Wu-Palmer robustness; drop from outline |
| `question:free-association` | open-gap | `A02` C2; repository search | No output artifact | Do not claim free-association robustness |
| `artifact:fig1` | verified | C1 anchors `A04`, `A08`, `A11`; `A01` Results C1; `A38` | 83 nonidentical starts; misses censored at round 16 | Canonical script reproduces `A38` byte-for-byte |
| `artifact:fig2` | verified | `A03`; `A20`; `A21`-`A26`; `A01` Results C2; `A39` | One real GLM fixed-start game and one human game; path efficiencies 1.00 and 0.21 | Canonical script reproduces `A39` byte-for-byte |
| `artifact:fig3` | exploratory | `A27`-`A29`; coverage CSVs; `A40` | Ten populations: eight model arms, human-human, GLM self; unequal OOV coverage | Canonical script reproduces `A40`; descriptive only |

## Quantitative claim register

"Full precision" points to the underlying JSON or CSV. "Reported" points to the
committed report/decision record and retains its rounding.

| ID | Claim | Value and uncertainty | Anchor and locator | Denominator and exclusions |
|---|---|---|---|---|
| `Q01` | Protocol cap | 16 total source rounds; fixed pair is round 1; 15 submitted moves remain | `A18` Game; `A08` `round_cap` | All current C1/C2 comparisons |
| `Q02` | Human fixed-start convergence | 61/83 = 73.5% | `A04` `human`; `A17` `n_games`, `n_matched` | Four identical starts excluded from 87 |
| `Q03` | Sol fixed-start self-play | 249/249; mean 2.281124497991968 total rounds | `A04` `arms.sol_self` | 83 games x 3 repetitions |
| `Q04` | Sol-A mixed fixed-start | 249/249; mean 4.485943775100401 | `A04` `arms.sol_a_mixed` | 83 nonidentical games x 3 repetitions |
| `Q05` | DeepSeek-A mixed fixed-start | 249/249; mean 4.401606425702811 | `A04` `arms.deepseek_a_mixed` | 83 nonidentical games x 3 repetitions |
| `Q06` | Mixed fixed minus Sol self | +2.1626506024096384 rounds; 95% CI [1.8112449799196788, 2.520080321285141] | `A04` `paired.mixed_minus_self` | 83 paired games; 72 slower, 10 equal, 1 faster |
| `Q07` | Sol-A minus DeepSeek-A fixed | +0.08433734939759038; CI [-0.3654618473895583, 0.5461847389558233] | `A04` `paired.sol_a_minus_deepseek_a` | 83 paired games; supporting only |
| `Q08` | Human free choice | 65/87 = 74.7126437%; capped mean 7.64367816091954; median 6 | `A08` `human` | All 87 source games |
| `Q09` | Sol/Sol free choice | 261/261; capped mean 1.793103448275862 | `A08` `free_choice_arms.sol_self` | 87 slots x 3 repetitions |
| `Q10` | DeepSeek/DeepSeek free choice | 261/261; capped mean 1.8544061302681993 | `A08` `free_choice_arms.deepseek_self` | 87 slots x 3 repetitions |
| `Q11` | Sol/DeepSeek free choice | 258/260 valid = 99.2307692%; capped mean 4.392307692307693 | `A08` `free_choice_arms.sol_deepseek` | One protocol error excluded from valid denominator; all-unit censored sensitivity is 258/261 and 4.436781609195402 |
| `Q12` | DeepSeek/Sol free choice | 261/261; capped mean 3.5977011494252875 | `A08` `free_choice_arms.deepseek_sol` | 87 slots x 3 repetitions |
| `Q13` | Free-choice model range | Match 99.2%-100%; capped mean 1.7931034-4.3923077 | `A08` `free_choice_arms` | Valid denominators; Sol/DeepSeek error caveat |
| `Q14` | Human free-choice timing contrasts | Sol/Sol -5.8505747; DeepSeek/DeepSeek -5.7892720; Sol/DeepSeek -3.2513705; DeepSeek/Sol -4.0459770 capped rounds | `A08` `human_contrasts` | Model means minus human capped mean; exploratory |
| `Q15` | Free-choice mixing contrasts | Sol/DeepSeek minus Sol self +2.5977011 [2.1570881,3.0574713]; DeepSeek/Sol minus DeepSeek self +1.7432950 [1.4214559,2.0652299]; Sol-A minus DeepSeek-A +0.7931034 [0.2452107,1.3563218] | `A08` `paired_free_choice` | 87 slots; repetitions averaged within slot |
| `Q16` | GLM free-choice arms | GLM/GLM 261/261, mean 2.5900383; Sol/GLM 259/261, 3.7203065; GLM/Sol 261/261, 3.6743295; DeepSeek/GLM 260/261, 4.0114943; GLM/DeepSeek 261/261, 3.4176245 | `A11` `arms.*.raw_87`; `A14` | 261 units per arm; one preserved Sol/GLM error |
| `Q17` | GLM corrected fixed-start arms | GLM/GLM 249/249, mean 2.9759036; Sol/GLM 247/249, 3.7068273; GLM/Sol 246/249, 4.0080321; DeepSeek/GLM 249/249, 4.3293173; GLM/DeepSeek 249/249, 4.4377510 | `A11` `arms.*.corrected_83`; `A12`; `A14` | 83 nonidentical games x 3 repetitions |
| `Q18` | GLM fixed-start range | Match 98.8%-100%; mean 3.7068273-4.4377510 rounds | `A11` `arms.*.corrected_83`; `A14` | Mixed GLM-containing arms and GLM self-play |
| `Q19` | GLM panel spend | 16,343 calls; 2,398,903 tokens; USD 4.00651268 | `A11` `panel_totals`; `A13` | 10 arms x 261 units = 2,610 units; one preserved error |
| `Q20` | C2 promotion gate | Minimum 16; observed qualifying GLM units 50 W2V, 49 GloVe, 55 MiniLM | `A16` `advance_gate` | Matched GLM fixed-start units with >=4 rounds; exact OOV applies |
| `Q21` | C2 reported Word2Vec effect | +0.150; 95% CI [-0.010, +0.318]; excludes zero: no | `A16` `primary_path_efficiency.word2vec`; `A15` Primary | 10 paired starts |
| `Q22` | C2 reported GloVe effect | +0.135; 95% CI [+0.010, +0.247]; excludes zero: yes | `A16` `primary_path_efficiency.glove`; `A15` Primary | 10 paired starts |
| `Q23` | C2 reported MiniLM effect | +0.198; 95% CI [+0.017, +0.359]; excludes zero: yes | `A16` `primary_path_efficiency.minilm`; `A15` Primary | 13 paired starts |
| `Q24` | C2 independent recalc | +0.1495 [-0.0104,+0.3182]; +0.1339 [+0.0074,+0.2452]; +0.1967 [+0.0252,+0.3645] | `paper/claim-dag.md` only; inputs `A21`-`A26` | Same 10/10/13 starts expected; no committed output or generator; status `needs-reverification` |
| `Q25` | C2 unpaired sensitivity | +0.176 [0.086,0.266]; +0.105 [0.009,0.200]; +0.172 [0.083,0.260] in W2V/GloVe/MiniLM order | `A16` `sensitivity_unpaired` | 28-34 human and 49-55 GLM qualifying units; unregistered |
| `Q26` | Exact trajectory coverage | Human W2V 74/87, GloVe 79/87, MiniLM 87/87; GLM self W2V 249/261, GloVe 252/261, MiniLM 261/261 | Coverage CSVs beside `A21`-`A26` | OOV games removed; MiniLM has no OOV in this corpus |
| `Q27` | Figure 3 population count | Ten populations: eight model arms plus human-human and GLM self | `A21`-`A29`; coverage CSVs | Descriptive only; no committed population aggregate |
| `Q28` | Whole-path metric qualification | Failed gradual-vs-length correlation: -0.4651 versus abs <=0.20; path-efficiency AUC 0.9651 | `A35`; summary SHA `f19f335a73b9742fb6c6f2fab42ec9fb3340c90541a87094f7c72777ac30dc8d` | Synthetic; 2,000 samples/scenario; no LLM calls |
| `Q29` | Reduction-timing qualification | Failed length-effect range 0.2728 >0.10 and uniform-shape correlation 0.7240 >0.20 | `A36`; summary SHA `bb5d025c6ec50625b3a7829551428ed0d652d382c633890ff1a62e4139ba0b06` | Synthetic qualification; no pairs allocated |
| `Q30` | Length-conditional qualification | Failed type-I control 0.0848 versus 0.07 | `A37`; summary SHA `23986c3e6a98e18dccb06b5365404e310513923e86084a75f1794c6f9e293688` | 10,000 simulations; no pairs allocated |

## Denominators and exclusions

- Source human corpus: 87 games. Fixed-start comparisons exclude four identical
  normalized starts, leaving 83. Free-choice comparisons retain all 87.
- Each repeated model slot has three stochastic repetitions. A 261-unit free-
  choice arm is 87 slots x 3; a corrected fixed arm is 83 games x 3. Repetitions
  are not independent source pairs.
- `sol_deepseek` free choice has one protocol error preserved in the archive.
  Its valid-unit denominator is 260; its censored all-unit sensitivity remains
  visible in `A08` and must not be silently substituted.
- C2 uses matched games with at least four total rounds. Its paired starts are
  10 Word2Vec, 10 GloVe, and 13 MiniLM. Game-length confounding remains.
- Exact Word2Vec/GloVe lookup removes games containing OOV words. Missing
  embeddings are not zero distance. The pinned MiniLM revision has full coverage
  for the relevant fixed-start comparisons.
- The Wu-Palmer artifact has eight model populations and no human-human
  population. It cannot support a human-versus-model robustness claim.

## Reproducibility commands

Use a scratch directory so regeneration cannot overwrite reviewed artifacts.
Commands that need optional analysis dependencies require the `analysis` extra.

```bash
SCRATCH=/tmp/as-one-evidence-map
mkdir -p "$SCRATCH"
```

`R1` derives the 83-game packet and manifest:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m as_one.analysis.fixed_start_correction derive \
  --output "$SCRATCH/fixed-start-nonidentical-83.json" \
  --manifest "$SCRATCH/fixed-start-nonidentical-83.manifest.json"
```

`R2` regenerates corrected fixed-start outputs from archived checkpoints:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m as_one.analysis.fixed_start_correction report \
  --output-dir "$SCRATCH/fixed-start-corrected-83"
```

`R3` regenerates free-choice comparisons from archived checkpoints:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m as_one.analysis.free_choice_comparison \
  --output-dir "$SCRATCH/free-choice-comparison"
```

`R4` regenerates the GLM panel summary, arm table, spend table, and exploratory
panel report from archived run results:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m as_one.analysis.glm_panel \
  --output-dir "$SCRATCH/glm-5.3-panel"
```

`R5` regenerates the human/model semantic-dyad outputs:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m as_one.analysis.dyad_trajectories \
  --embedding all --mode exact --bootstrap-repetitions 5000 \
  --output-root "$SCRATCH/semantic-dyads"
```

Tests:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests
```

`R6` checks manifest hashes:

```bash
shasum -a 256 \
  experiments/cazalets-2025/model-replications/gpt-6.2-sol-r16-reasoning-low/runs/*/manifest.json \
  experiments/cazalets-2025/model-replications/gpt-6.2-sol-vs-deepseek-v4.1-flash/runs/*/manifest.json \
  experiments/cazalets-2025/free-choice/runs/*/*/manifest.json \
  experiments/cazalets-2025/model-replications/glm-5.3-panel/panel.json \
  experiments/cazalets-2025/model-replications/glm-5.3-panel/runs/free-choice/*/*/manifest.json \
  experiments/cazalets-2025/model-replications/glm-5.3-panel/runs/fixed-start/*/*/manifest.json
```

## Reproduction and evidence gaps

| Gap | Scope | Required disposition |
|---|---|---|
| `G1` | `A15`/`A16`: no committed generator for exact C2 qualification, pairing, bootstrap, unpaired sensitivity, or independent recalc | Preserve frozen decision values; do not present repository-alone reproduction until a generator and outputs are committed |
| `G2` | C2 recalc exists only in `paper/claim-dag.md`; recalculated borderline intervals differ from frozen values | Audit only; canonical paper numbers remain the rounded decision-record values |
| `G3` | Figure 3 has a committed generator and materialized asset, with unequal population denominators | Exploratory descriptive display only; do not report a confirmatory ordering |
| `G4` | Wu-Palmer has no human-human population and no path-efficiency report | Drop the outline's Wu-Palmer robustness sentence unless new evidence is added |
| `G5` | No free-association path-efficiency artifact | Drop the outline's free-association robustness sentence |
| `G6` | Figure assets formerly had no materialized files | Resolved by `A38`-`A40`; all three canonical scripts reproduced their assets byte-for-byte |
| `G7` | Human fixed-start report gives `5.07 among wins`, not a cap-censored match-time mean | Fixed-start C1 supports match rate; capped-round timing comparison uses free choice |
| `G8` | No independent held-out confirmatory behavioral panel exists for C1 | Keep C1 exploratory; no general LLM-superiority claim |

## Required claim narrowing

| Current temptation | Narrow claim supported by this map |
|---|---|
| "Models converge faster on fixed starts" | "Tested model dyads matched more often on the 83 nonidentical fixed starts; capped timing evidence comes from the separate free-choice comparison." |
| "All mixed dyads are slower" | "In the tested panels, mixed model dyads took more capped rounds than their matching self-play baselines; this is exploratory and not a universal ranking." |
| "GLM has more direct semantic paths across models and protocols" | "GLM-5.3 fixed-start self-play had higher path efficiency than historical human-human play under the frozen selection and pairing rule; Word2Vec includes zero, and the paired sample is 10-13 starts." |
| "Humans are lowest and self-play highest across all ten populations" | "The ten-population ordering is an uncommitted exploratory display; no confirmatory ranking is supported." |
| "Results show different semantic worlds" | "The behavioral results are consistent with, but do not demonstrate, different semantic worlds or correlated model guesses." |
| "Robust under Wu-Palmer and free association" | "Only the three registered embedding checks and the unregistered unpaired sensitivity are available." |
| "Qualifying games are the longest and hardest" | "The sample contains matched games with at least four total rounds; no difficulty measure was collected." |

## Verification summary

- Every row in the accepted claim DAG has an anchor and a disposition above.
- Every C1/C2 reported number in `paper/claim-dag.md` that can affect paper
  prose appears in `Q01`-`Q30`.
- SHA-256 values in `A01`-`A30` were checked against the reviewed worktree and
  match the hashes recorded in `paper/claim-dag.md` where those hashes exist.
- Figure assets `A38`-`A40` were regenerated from their canonical scripts and
  matched byte-for-byte.
- The final manuscript was checked against the current claim ledger, citation
  role map, figure contracts, and LaTeX verifier.
