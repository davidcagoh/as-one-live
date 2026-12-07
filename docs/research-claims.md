# Research Claim Register

Effective: 2026-12-06

This register separates claims that have survived a preregistered
comparison from observations that only motivate the next experiment.
Changing a claim's status requires new evidence and a dated note here.

## Completion Target

The program is complete when it produces an empirical paper or report,
the protocol and claim register, immutable raw run records, reproducible
analysis code, and an artifact that lets another researcher rerun the
reported comparisons. Every reported claim must point to evidence and
state which factors were held fixed.

## Claims

### C1: Player policy affects convergence performance

- **Status:** Exploratory support from a full model panel;
  confirmatory target not yet established.
- **Claim:** Different player-policy pairings change repeated-run match
  probability (`p_match`) and rounds-to-convergence under a fixed
  protocol.
- **Primary outcomes:** `p_match` from repeated runs and discrete
  rounds-to-convergence, with non-matches censored at the round cap.
- **Evidence needed:** Held-out starting pairs, repeated stochastic
  runs, policy pairings that break identical-policy symmetry, role
  swaps, and an analysis plan fixed before confirmatory execution.
- **Falsification:** No reproducible policy-pairing difference in
  `p_match` or rounds after controlling for the frozen protocol and
  starting-pair sample.
- **Current evidence:** The
  [Sol versus DeepSeek exploratory panel](../experiments/cazalets-2025/model-replications/gpt-6.2-sol-vs-deepseek-v4.1-flash/exploratory-results.md)
  compared 32 fixed starting pairs, three repetitions per pair, and
  both seat orientations. The corrected fixed-start report excludes
  all four identical starts. Across the remaining 30 mixed pairs,
  mixed-model play averaged 4.66 source-total rounds versus 2.28 for
  matched Sol self-play; the pair-clustered bootstrap interval for the
  2.23-round increase was 1.67 to 2.82.
- **Free-choice evidence:** The
  [protocol-aligned comparison](../experiments/cazalets-2025/analysis/free-choice-comparison/report.md)
  used free first words, 87 slots, three repetitions, and four model
  pairings. Models matched at or above 99.2% within 16 rounds versus
  74.7% for humans. Mixed Sol/DeepSeek took 2.60 more capped rounds
  than Sol self-play; DeepSeek/Sol took 1.74 more than DeepSeek
  self-play. Sol in seat A was 0.79 rounds slower than DeepSeek in seat
  A.
- **Cross-family evidence:** The
  [GLM-5.3 panel](../experiments/cazalets-2025/analysis/glm-5.3-panel/report.md)
  added GLM self-play and both GLM seat orientations against Sol and
  DeepSeek. Under free choice, GLM self-play matched 261/261 in 2.59
  capped rounds, while mixed GLM arms took 3.42-4.01. Among 83
  nonidentical fixed starts, GLM self-play averaged 2.98 total rounds
  and mixed GLM arms averaged 3.71-4.44. The panel cost `$4.006513`;
  one Sol/GLM protocol stop is preserved.
- **Why not promoted:** The cross-model panel was explicitly
  exploratory, and the free-choice panel was analyzed after execution.
  The GLM panel was also exploratory and included one strict gate
  failure.
  The original self-play-derived behavioral gate was replaced before
  the larger fixed-pair run because it measured rapid convergence
  rather than technical validity. No held-out or preregistered
  confirmatory behavioral test has yet been run.
- **Promotion condition:** Repeat the direction on held-out pairs with
  a protocol and analysis fixed before execution, including rounds-to-
  convergence censoring and pair-level clustering.
- **Correction:** Raw archives allowed 16 submitted moves. Reporting now
  projects them onto the source convention where round 1 is the
  starting pair. Raw records remain unchanged.

### C2: Convergence style depends on the dyad

- **Status:** Exploratory and weakened. Do not cite as a finding yet.
- **Claim:** Under the same 16-round game, dyad composition changes the
  semantic path to convergence. Human-human pairs tend to retain
  semantic separation until a late terminal match; human-GPT-4o and
  current identical-model self-play narrow earlier.
- **Primary trajectory outcome if promoted:** Terminal-collapse
  fraction `d_(T-1) / d_0` for exact matches with at least three
  transitions, where `T` is the matching round. It measures how much
  semantic separation remains immediately before the terminal match.
- **Secondary outcomes:** Fixed-round and normalized-time distance
  curves, mean nonterminal distance, `p_match`, rounds, invalid/retry
  rates, and cost. These are not combined into one semantic score.
- **Current evidence:**
  [MiniLM exploratory analysis](../experiments/cazalets-2025/analysis/semantic-trajectories/findings.md)
  [cross-embedding sensitivity](evidence/2026-12-05-semantic-dyad-embedding-sensitivity.md),
  and the [pilot decision](evidence/2026-12-05-semantic-dyad-pilot-decision.md).
- **Required controls:** Source-compatible Word2Vec and GloVe
  replication, MiniLM sign check, 16-round censoring, exact-match zero
  handling, OOV reporting, matched-length stratification, Cazalets
  human-GPT-4o replication, and an asymmetric mirror/bridge pilot.
- **Promotion rule:** The preregistered direction must hold under
  Word2Vec and GloVe, with 95% bootstrap intervals excluding zero in at
  least two embeddings and no reversal in the third. The direction must
  also survive length stratification and at least one seat orientation
  of the asymmetric pilot.
- **Falsification or downgrade:** Keep the claim exploratory if the
  effect disappears after conditioning on match timing, exists only
  under identical self-play, reverses across both source embeddings, or
  has fewer than 16 analyzable matches in every pilot arm.
- **Latest decision:** The mirror/bridge pilot passed operational and
  long-game gates but failed the cross-embedding and arm-contrast
  promotion rules. C2 is weakened, not promoted.
- **Trajectory-shape v2:** The proposed whole-path late-retention
  endpoint failed its predeclared synthetic length-invariance gate.
  No fresh LLM run was launched. See
  [metric qualification](evidence/2026-12-05-trajectory-shape-metric-qualification.md).
- **Reduction-timing v3:** The shuffle-calibrated timing index passed
  discrimination, null-centering, and power checks but failed
  cross-length stability. No pairs were allocated and no LLM calls were
  made. See
  [timing qualification](evidence/2026-12-05-reduction-timing-qualification.md).
- **Length-conditional v4:** The exact-length fixed-effect retention
  model was unbiased and adequately powered but exceeded the
  preregistered type-I error ceiling (`0.0848` versus `0.07`). No pairs
  were allocated and no LLM calls were made. See
  [length qualification](evidence/2026-12-05-length-conditional-qualification.md).

### C3: Explicit embedding-space policies can play As One viably

- **Status:** Exploratory.
- **Claim:** Centroid or maximin selection over a frozen vocabulary can
  provide an interpretable non-LLM baseline for semantic convergence.
- **Evidence needed:** Completed control and embedding
  implementation, comparable trace/cost reporting, and the policy
  viability gate.
- **Falsification:** The policy cannot complete games under the shared
  vocabulary, produces no distinguishable convergence behavior, or
  cannot be compared without changing the game protocol.

### C4: A JEPA-style predictor can play As One

- **Status:** Gated exploratory branch.
- **Claim:** A prediction-based representation policy can be
  operationalized as a player and compared under the same trace and
  game-rules contract.
- **Evidence needed:** Feasibility decision, concrete prediction target
  and action rule, implementation, and pilot.
- **Falsification:** No defensible operationalization can be frozen
  without changing the core game, or the pilot cannot produce valid
  comparable traces.

## Interpretation Rules

- Human data is a baseline and complete-sequence comparison, not a
  replay of a controlled model condition.
- A model run initialized from observed human first words is a
  fixed-pair game, not the source study's free-choice game.
- Semantic distance is a secondary trajectory diagnostic, not a
  universal performance measure.
- A result observed while choosing a metric or inspecting a run is
  exploratory even if it later appears in a confirmatory report.
- Missing embeddings are not zero distance. OOV coverage and exclusions
  must be reported.
