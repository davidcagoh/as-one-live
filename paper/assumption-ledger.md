# Assumption Ledger: As One and the Semantic-World Claim

| Field | Value |
|---|---|
| Task | `aso-o32.9.3` |
| Audit date | 2026-12-07 |
| Scope authority | `paper/paper-outline.md`, `paper/claim-dag.md` |
| Claim authority | `docs/research-claims.md`, `docs/preregistration-path-efficiency-glm.md` |
| Decision | Retain semantic convergence as a behavioral framing. Do not describe this study as measuring semantic worlds, validating the Platonic Representation Hypothesis (PRH), or testing a JEPA explanation. |

## Classification vocabulary

- **Measured result**: directly computed for the stated populations and conditions, subject to the disclosed design and sample.
- **Interpretation**: a bounded explanation or synthesis of measured results; it does not establish a mechanism or hidden representation.
- **Hypothesis**: a testable explanation or prediction not established by the current study.
- **Unsupported**: the planned statement lacks matching evidence, misstates its source, or cannot be inferred from the design.

## Sources actually checked

### Primary external sources

| Source | Exact identity and relevant scope |
|---|---|
| Huh, Cheung, Wang, and Isola | “Position: The Platonic Representation Hypothesis,” ICML 2024, PMLR 235:20617–20642. [Publisher page](https://proceedings.mlr.press/v235/huh24a.html), [paper PDF](https://raw.githubusercontent.com/mlresearch/v235/main/assets/huh24a/huh24a.pdf), [arXiv record](https://arxiv.org/abs/2405.07987). The paper reports increasing alignment across many vision models and across vision-language models. Its central claim that this converges toward a shared statistical model of reality is explicitly a position and hypothesis. Its own limitations say models arrive at “similar but not the same” representations; different information across modalities can prevent convergence; alignment metrics remain debated. |
| Yann LeCun | “A Path Towards Autonomous Machine Intelligence,” Version 0.9.2, 2022-06-27. [OpenReview PDF](https://openreview.net/pdf?id=BZ5a1r-kVsf). This is explicitly a position paper, not a technical or scholarly paper in the traditional sense. JEPA is proposed as a non-generative predictive architecture: encoders form representations and a predictor estimates the target representation, optionally using a latent variable for uncertainty. The paper proposes JEPA-based world models; it does not report a tested JEPA language model whose semantic behavior can be compared with these next-token models. |

### Local evidence checked

- `paper/paper-outline.md`
- `paper/claim-dag.md`
- `docs/research-claims.md`
- `docs/preregistration-path-efficiency-glm.md`
- `experiments/cazalets-2025/protocol.md`
- `experiments/cazalets-2025/human-baseline/README.md`
- `experiments/cazalets-2025/human-baseline/DATA_PROVENANCE.md`
- `experiments/cazalets-2025/analysis/fixed-start-corrected-83/report.md`
- `experiments/cazalets-2025/analysis/glm-5.3-panel/report-trajectory.md`
- `experiments/cazalets-2025/analysis/glm-5.3-panel/decision-record.json`
- `docs/evidence/2026-12-05-semantic-dyad-embedding-sensitivity.md`
- `experiments/cazalets-2025/analysis/length-conditional-qualification/report.md`
- `as_one/players/prompts.py`, `as_one/players/llm.py`, and the fixed-start loop in `as_one/batch.py`

## Inferential bridge

The paper’s intended argument depends on this chain:

1. **Measured:** As One records matched and unmatched lexical coordination under a 16-round cap.
2. **Measured, conditional on embeddings:** player trajectories can be projected into Word2Vec, GloVe, or MiniLM space and summarized as path efficiency.
3. **Interpretation:** a more path-efficient trajectory means more direct navigation of semantic space.
4. **Hypothesis:** that directness is caused by a model’s semantic representation or search policy rather than by the prompt, decoding, language priors, selection, or game length.
5. **Hypothesis:** systematic differences in that navigation imply that humans and models occupy different semantic worlds.
6. **Hypothesis:** a JEPA-based model would navigate differently because its training objective induces a different world model.
7. **Unsupported:** game behavior tests PRH, or a behavioral difference bears directly on whether separately trained models converge to a shared representation of reality.

The current evidence reaches step 2 narrowly and supports part of step 3 only as a metric interpretation. It does not identify steps 4–7.

## Planned semantic-world, PRH, and JEPA statements

| ID | Planned statement or outline role | Classification | Evidence and required boundary |
|---|---|---|---|
| `SW-1` | Title and framing: As One is “a probe into the semantic world of LLMs.” | **Hypothesis** | This can be a motivating metaphor, but the study measures lexical coordination, not a semantic world. Prefer “a behavioral probe of lexical-semantic convergence.” |
| `SW-2` | “Much remains unknown about the linguistic-semantic level of reality that LLMs live in.” | **Hypothesis** | A reasonable motivation only. It is not an empirical result of this study. |
| `SW-3` | “Whether models inhabit the same world of meaning is an open question.” | **Hypothesis** | The study leaves it open; it does not answer it. Phrase as motivation, not as an inference from the results. |
| `SW-4` | “The path players take reveals how they navigate meaning.” | **Interpretation** | Only if “navigate” means choosing a sequence of words and “meaning” is operationalized by the chosen embeddings and metric. It does not observe internal traversal or conceptual structure. |
| `SW-5` | Research question: “Do LLMs live in the same semantic world as humans, and does the shape of their convergence reveal a difference?” | **Unsupported as written** | The design cannot identify a semantic world. Reframe to: “Do model and human dyads differ in observed lexical convergence speed and path efficiency?” |
| `SW-6` | “The two claims together say the difference is in shape, not just speed.” | **Interpretation** | The claims concern different populations: C1 is exploratory and spans several model arms; C2 is a narrow supported GLM-5.3 fixed-start result. Say “are consistent with different convergence profiles,” not that they jointly prove a shape mechanism. |
| `SW-7` | “Models walk straight to the match, humans wander.” | **Measured result, narrow** | Supported only as GLM-5.3 fixed-start self-play versus historical human fixed-start trajectories under the registered embeddings and exclusions. Do not generalize to “models” or “humans” as kinds. |
| `SW-8` | “Mixed pairs fall in between,” producing a spectrum from humans lowest to self-play highest across all ten populations. | **Unsupported pending evidence** | This is planned from Figure 3 and the provisional `evidence:pop-order` node, but there is no committed analysis or generated figure. If added, label it an exploratory descriptive result and do not claim a population ranking. |
| `SW-9` | The pattern is “consistent with model guesses being more correlated across rounds.” | **Hypothesis** | Current traces show output sequences, not the correlation of internal or sampled candidate distributions. Same-model self-play with the same prompt and temperature provides an obvious alternative explanation. |
| `SW-10` | The pattern is “what you would expect if models and humans navigate different semantic worlds.” | **Hypothesis** | It is also expected if prompt following, decoding, lexical priors, exploration policy, or historical baseline conditions differ. One behavior cannot distinguish these explanations. |
| `SW-11` | “If the training objective shapes the semantic world a model lives in ...” | **Hypothesis** | This conditional premise is untested here and is not established by LeCun’s position paper. |
| `SW-12` | “A JEPA model should converge differently in As One than the models tested here.” | **Hypothesis** | No JEPA player or language model was implemented or tested. This is an operationalization for future work, not a prediction established by the current data. |
| `SW-13` | A JEPA difference “would bear directly on” PRH. | **Unsupported as stated** | A convergence difference could motivate a representation study, but game success and path efficiency do not measure representational alignment with a shared reality. |
| `SW-14` | Planned summary: PRH “claims different models converge on the same representation of reality.” | **Unsupported as a source summary** | Huh et al. argue that representations are converging and hypothesize a shared statistical model of reality. They report similar, not identical, representations; identify counterexamples and information limits; and call every alignment measure debated. Write “hypothesizes increasing alignment” rather than “claims the same representation.” |
| `SW-15` | A JEPA comparison would test “that claim” as the next step. | **Unsupported as a paper result; hypothesis as future work** | As One alone cannot test PRH. A valid test needs a preregistered representation-alignment measure across models or modalities, direct linkage between alignment and behavior, and preferably a JEPA arm that can actually play the game. |

## Fragile assumptions, sorted by decision risk

Importance is 1–5. Confidence is assessed from evidence available to this paper. Grades: A/B are direct validated evidence, C is analogous or partial evidence, D is judgment without a decisive test, and F is unexamined.

| ID | Load-bearing belief | Importance | Confidence | Grade | Current evidence | What would break it |
|---|---|---:|---|---|---|---|
| `A1` | As One path efficiency is a valid proxy for semantic navigation rather than a property of lexical coordination under this interface. | 5 | Low | D | The metric is defined and computed, and three embeddings agree directionally. None measures internal representation or independent human semantic judgments. | Path rankings disappear under neutral wording, alternative embeddings, or independent human similarity ratings. |
| `A2` | A self-play advantage reflects semantic worlds rather than correlated policy output from identical model instances. | 5 | Low | D | Same model, same prompt, same snapshot, temperature 1.0; there is no prompt, decoding, or model-instance control. | A prompt-neutral or multi-temperature condition preserves the effect only through response-distribution sharpness; or cross-model behavior changes when correlated decoding is removed. |
| `A3` | Historical Cazalets human games are a fair comparator for the model harness. | 5 | Low | C | Starting words are held fixed, but the humans played in the original interface and free-choice protocol; model players receive an explicit “say one word that links” instruction. | A contemporaneous, interface-matched human replication removes the difference. |
| `A4` | More path-efficient trajectories result from semantic representation rather than exploration/search policy. | 5 | Low | D | No candidate sets, search budgets, or forced exploration are measured. The model prompt itself requests the clearest shared bridge. | Directness remains after equalizing candidate search and exploration instructions, or is explained by immediate high-probability association responses. |
| `A5` | Exact Word2Vec/GloVe and MiniLM distance capture the relation relevant to human and model choices. | 5 | Medium-low | C | Three registered measures give directional support, but the primary figure uses MiniLM; static embeddings lose out-of-vocabulary trajectories; no independent semantic adjudication exists. | A preregistered independent semantic measure does not reproduce the ordering. |
| `A6` | Path efficiency is not materially confounded by game length or selection on matched games. | 4 | Medium-low | C | All qualifying games have at least four rounds and are matched; the report explicitly says length may confound. Long exploratory LLM games are only informal counterevidence. | A length-stratified or exact-length analysis removes the GLM–human difference. |
| `A7` | Historical and model samples support a general model-versus-human conclusion. | 4 | Low | C | C1 is exploratory and C2 includes 10–13 paired starts. Mixed-model and cross-family results are not uniform. | Held-out starts or a matched human run fail to reproduce the direction. |
| `A8` | The planned ten-population ordering is reportable evidence. | 3 | Low | D | Raw trajectories exist, but `paper/claim-dag.md` marks the ordering provisional and identifies no committed analysis or figure. | A deterministic analysis does not reproduce the ordering or shows it is driven by coverage and length. |
| `A9` | An As One difference informs PRH. | 5 | None | F | PRH concerns representational alignment across models and the hypothesized endpoint of a shared statistical model of reality. As One measures word-choice trajectories. | A direct alignment study shows no relationship between game behavior and representational alignment; then the conceptual bridge fails. |
| `A10` | A JEPA-based model is expected to differ because of its training objective. | 4 | None | F | LeCun’s paper proposes an architecture and world-model program; no language-model JEPA result is available in this study. | A specified JEPA implementation shows the same convergence under the same prompt/search protocol, or its behavior is dominated by the external player interface. |

### Importance–confidence placement

The fragile upper-left quadrant contains `A1`, `A2`, `A3`, `A4`, and `A5`: these determine whether the paper is about representations or about a lexical coordination policy. `A6` and `A7` are load-bearing for external validity. `A9` and `A10` are load-bearing only if PRH/JEPA appears in the title, abstract, discussion, or conclusion; they have no empirical support in this study.

## Competing explanations

| Alternative | Why it remains live | Current evidence status |
|---|---|---|
| **Exploration/search mechanism** | A direct sequence can reflect a policy that emits one salient association immediately rather than a representational geometry. Humans may search, deliberate, or try to coordinate differently. | Untested. No candidate lists, search budgets, or process measures. The model prompt explicitly asks for the clearest shared semantic bridge. |
| **Prompt and decoding correlation** | Identical GLM instances receive the same prompt and snapshot. Temperature 1.0, low reasoning effort, and shared pretraining can make independent samples agree. Cross-model arms may also correlate through aligned pretraining distributions. | No prompt-neutral, temperature, seed, or same-prior control. This is the leading alternative to “correlated semantic worlds.” |
| **Game length** | Longer games offer more transitions and can alter total variation; qualifying on matched games with at least four rounds conditions on success and duration. The confirmatory report explicitly flags a possible length confound. | Not eliminated. The report’s long exploratory LLM games are suggestive only, not a length-controlled test. The failed length-conditional metric proposal does not validate path efficiency. |
| **Human baseline mismatch** | Human data are historical human–human games with free first words; model comparisons use their observed first words as fixed starts. Interface, instructions, timing, participant population, and model harness differ. | Partly controlled by fixed starts and disclosed; not removed. This supports behavioral comparison, not a controlled human replication or semantic-world test. |
| **Embedding choice** | Word2Vec/GloVe exact lookup exclude out-of-vocabulary games; MiniLM is the primary display measure; embedding distances encode particular corpus-derived associations rather than either player’s internal representation. | The narrow effect passes in GloVe and MiniLM; Word2Vec’s interval crosses zero. Report all three, including the miss. Do not call the result embedding-independent. |
| **Benchmark validity** | As One rewards a conventional lexical match. Success can reflect shared word frequencies, familiar associations, instruction following, or a peaked output distribution without showing semantic understanding or a shared world model. English-only word matching is a narrow slice of meaning. | This is a construct-validity risk, not a result. The paper should call As One a behavioral probe and keep claims about semantic understanding negative or explicit hypotheses. |
| **Selection and power** | C2 conditions on matched games with at least four rounds and has 10–13 paired starts; C1 uses historical outcomes and repeated stochastic units that are not independent starting pairs. | Disclosed, but it limits generalization. Preserve borderline intervals and report that the fixed-start human rate lacks a full capped mean in C1. |
| **Same-model coordination** | Self-play is not two independent semantic systems: it is two draws from the same model distribution under the same prompt. High convergence can be expected without a shared human-like representation. | Structural alternative, untested as a mechanism. Mixed arms are useful because they are slower, but they do not isolate the cause. |

## What the paper may say

Use prose at these strengths:

- “As One provides a behavioral probe of lexical-semantic convergence: players observe the same current words and choose new words without seeing the other’s current move.”
- “On the fixed starts tested, Sol and GLM model arms matched more often than the historical human baseline; this comparison is exploratory.”
- “Under the frozen path-efficiency rule, GLM-5.3 fixed-start self-play had higher path efficiency than matched historical human games in GloVe and MiniLM; the Word2Vec interval crossed zero.”
- “These results are consistent with different convergence profiles or search policies. The design does not identify internal representations, a search mechanism, or a semantic world.”
- “A comparison with JEPA-based models is a future test of how the player and training design affect convergence; it is not evidence for PRH.”
- “PRH hypothesizes that increasingly capable models align toward a shared statistical model of reality. The present study does not measure that alignment.”

## Claims the paper must not make

- LLMs and humans inhabit the same or different semantic worlds as an established result.
- As One measures an LLM’s internal semantic representation, ontology, understanding, or world model.
- Faster or more direct convergence demonstrates semantic superiority, human-like reasoning, or a causal training objective.
- Identical-model self-play agreement proves correlated internal guesses.
- The result generalizes to all LLMs, all humans, all starting pairs, free choice, or every embedding.
- The exploratory ten-population ordering is confirmatory, or mixed arms provably occupy an intermediate semantic position.
- Wu-Palmer or free-association robustness holds; the claim DAG records both as unsupported.
- The selected games are the “longest and hardest” without a difficulty measure.
- PRH is confirmed, validated, supported by this paper, or claims that models have exactly the same representation.
- A JEPA language model has been tested or shown to have a different semantic world.
- A game result directly tests PRH; at most it motivates a separate representation-alignment study.

## Kill-shot tests

| Priority | Test | Cheap falsification check | Decision if it fails |
|---:|---|---|---|
| 1 | Prompt-neutral and decoding ablation | Run the same fixed starts with a neutral “choose one new word” prompt and at least two temperatures; compare path efficiency and same-response rates. | Drop the representational interpretation; retain only the observed policy difference. |
| 2 | Interface-matched human replication | Run humans and models against the same rounds, wording, timing, and first-word regime. | Remove claims comparing model and human convergence styles. |
| 3 | Length-stratified analysis | Condition on exact total rounds or match within short and long strata using existing trajectories before collecting more games. | If the effect disappears, downgrade or reject C2; do not present length as a harmless covariate. |
| 4 | Independent semantic validation | Add a preregistered dissimilarity measure or human ratings that do not reuse the three embedding families. | Keep path efficiency as an embedding-specific diagnostic, not a semantic measure. |
| 5 | Candidate/search trace | Record candidates, selected response probabilities where provider-supported, and a controlled exploration budget or role prompt. | A direct sequence without a semantic-location advantage supports the prompt/correlated-output explanation. |
| 6 | Direct PRH study | Measure representational alignment on a common stimulus set with a preregistered alignment metric and test whether alignment predicts As One behavior. | Omit PRH from the paper’s evidential claims; keep it at most as a clearly marked motivation. |
| 7 | JEPA operationalization | Freeze the predictor, latent, action rule, prompt, vocabulary, and search budget before a pilot; compare under the same interface. | If no defensible JEPA player can be frozen, record the branch as NO-GO and omit the predicted difference. |

## Pre-mortem

Twelve months from submission, a reviewer summarizes the paper as “identical language models coordinating with themselves, from human-selected fixed starts, scored by a static embedding, produce a borderline path-efficiency difference.” The title and conclusion had called that evidence about semantic worlds. The reviewer notes that the model prompt explicitly asked for a shared bridge, the historical human games used a different interface and free-choice start, the paired sample was 10–13 starts, and no representation or JEPA model was measured. The failure cascades because every later section inherits the stronger premise: “direct path” becomes “semantic navigation,” “correlated guesses” becomes the implied mechanism, and “PRH” becomes a claim the data never touched. The defensible fallback is much narrower: a reproducible behavioral benchmark with one supported GLM path-efficiency result and an open mechanistic question.

## Unresolved author decisions

1. Whether to keep “semantic world” in the title and motivation, or use “lexical-semantic convergence” throughout.
2. Whether Figure 3's ten-population ordering will receive a committed analysis or be removed; it is currently not reportable evidence.
3. Whether PRH/JEPA belongs only in a clearly labelled future-work paragraph or should be cut from this paper.
4. Whether an interface-matched human replication is required before any prose says “humans wander.”
5. Whether to add a prompt/decoding ablation before submission, or disclose the prompt correlation as an unresolved limitation.
6. Whether “shape, not just speed” can remain when C2 is limited to GLM fixed starts and C1 is exploratory.

## Root decisions

1. Keep the semantic-world question as motivation, but use “behavioral probe of lexical-semantic convergence” in the title and abstract. No result establishes a semantic world.
2. Keep Figure 3 as an explicitly exploratory descriptive display generated from committed trajectories. Do not test or describe a confirmatory population ranking.
3. Keep PRH and JEPA only in Discussion/Future Work. Describe PRH as a hypothesis about representational alignment and JEPA as an untested policy comparison.
4. Do not delay this paper for an interface-matched human replication. Disclose the historical baseline, prompt, and harness mismatch as limitations.
5. Do not add a prompt/decoding ablation in this paper. Disclose correlated same-model policy output as the leading alternative explanation.
6. Retain “directness beyond time-to-match” only for the narrow GLM fixed-start path-efficiency result. Elsewhere, say the results are consistent with different convergence profiles, not that a shape mechanism is established.
