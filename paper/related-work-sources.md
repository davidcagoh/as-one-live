# Related Work Source Dossier

## Scope and use

This is an author-review packet, not Related Work prose. It is selective: a source
earns a place only if it establishes a research line, marks a major advance, is the
current best comparator, or supplies a necessary reviewer-risk caveat.

Target framing comes from `docs/venue-selection.md`: ACL 2027 long paper, with a
working budget of roughly 0.6 page for Related Work. The later draft should therefore
use a compact five-paragraph funnel and cite the broader work in clusters.

Hard claim boundaries come from `paper/claim-dag.md` and
`paper/assumption-ledger.md`:

- C1 is exploratory: tested model dyads matched more often than the historical human
  baseline on nonidentical fixed starts; capped timing is supported separately by the
  free-choice comparison.
- C2 is narrow: GLM-5.3 fixed-start self-play exceeds matched historical human
  human-human path efficiency under the frozen rule. Word2Vec includes zero, and the
  paired sample has 10-13 starts.
- Path efficiency is an embedding-specific behavioral diagnostic. It is not an
  internal-representation probe.
- PRH and JEPA belong to Discussion/Future Work. Current results do not test either.

The existing bibliography was read at `paper/manuscript/references.bib`. There is no
root `references.bib`. This packet does not modify the bibliography.

## Recommended gap structure

| Order | Theme | Prior-work move | Gap this paper can defend | Closeness |
|---|---|---|---|---|
| 1 | Human-versus-model behavioral comparison | Fit human choices, compare language competence, or test whether single responses look human | These designs rarely observe two players selecting simultaneously over repeated lexical rounds | Background |
| 2 | Word association and synchronization | Build human association norms; compare model lexicons; run human-human, LLM-LLM, and human-LLM synchronization | No reviewed source reports the registered paired whole-trajectory efficiency contrast used here | Closest competitor is `cazalets2025human` |
| 3 | Convergence and coordination games | Study shared codes, cooperative semantic search, focal points, common ground, and adaptive group coordination | These tasks establish convergence or coordination but generally score outcome, turns, or lexical overlap rather than directness across a fixed-start semantic trajectory | Adjacent/current |
| 4 | Semantic trajectories and representation probes | Recover semantic geometry with projection or probe internal activations | Representation probes do not measure dyadic behavior; a behavioral path in a chosen embedding is not an observed internal trajectory | Boundary |
| 5 | PRH/JEPA framing | Hypothesize representational convergence and propose latent predictive architectures | No reviewed JEPA experiment plays As One or links representational alignment to its trajectory score | Future-work frame |

**One-sentence contribution boundary for author review:** prior work has studied
human-model word association, human-LLM synchronization, tacit coordination, common
ground, and representational convergence; this paper adds a preregistered,
paired, whole-trajectory comparison for fixed-start As One dyads and treats that
comparison as a behavioral diagnostic, not evidence of a semantic world.

## Source matrix

### Human-versus-LLM behavioral comparison

| Year / source | Role | Verified claim | Locator | Limit and gap left |
|---|---|---|---|---|
| 2024, Binz & Schulz, `binz2024cognitive` | Major advance: turn an LLM into a fitted cognitive model | Unfine-tuned LLaMA did not capture human behavior well. After fitting a linear layer on cognitive-experiment data, CENTaUR outperformed traditional cognitive models in two decision-making domains, represented individual differences, and predicted a held-out task after training on two tasks. | ICLR PDF pp. 1-3, Abstract, Introduction, Methods, Results | The result depends on task-specific human behavioral training. It is not a live two-agent interaction, semantic association, or evidence of a latent semantic world. |
| 2024, Mahowald et al., `mahowald2024dissociating` | Boundary: language behavior is not equivalent to functional or world knowledge | The review distinguishes formal linguistic competence from functional linguistic competence. It argues that LLMs are strong on many formal language benchmarks, while functional competence is uneven and often needs fine-tuning or external modules. It explicitly warns against inferring thought or real-world competence from fluent language alone. | Trends in Cognitive Sciences 28(6), pp. 517-519 and 528-535 | This is a conceptual synthesis, not an empirical dyadic task. Cite it to bound interpretation, not to establish an empirical comparator. |
| 2026, Zhang et al., `zhang2026turing` | Current best large-scale human/model imitation comparison | Across language and vision, the study collected responses from 636 humans and 37 AI agents and ran 72,191 Turing-like tests with 1,916 human judges. In the word-association task, human judges identified human associations as human 58% of the time and AI associations as AI only 47% of the time, the latter not significant. | Article main text; Fig. 1c; Results, "AI models are close to passing"; Methods, "Word associations" | Word association is a single cue-response judgment, not a multi-turn dyad. Models tested are historical Word2Vec/GPT-2/GPT-3 variants. It measures detectability, not coordination or path directness. |

### Word association and synchronization

| Year / source | Role | Verified claim | Locator | Limit and gap left |
|---|---|---|---|---|
| 2019, De Deyne et al., `dedeyne2019swow` | Started line: large normative association resource | SWOW-EN contains 12,292 cues and responses from 88,722 volunteers. Participants supplied their first three associates. The authors report that spreading-activation measures derived from these norms predict similarity judgments and lexical behavior. | Behavior Research Methods 51, pp. 987-990, Abstract, Introduction, Method | Static norms reveal shared association structure but contain no dyad, turn-by-turn adaptation, competitive strategic instruction, or trajectory efficiency. |
| 2025, Xiao et al., `xiao2025mental` | Major advance/current comparator: human-likeness of model lexicons | GPT-4o and Llama-3.1 correlate with human semantic relatedness but have lower association entropy, more clustering, and significant distributional divergence. Model networks do not capture human demographic variation fully. GPT generally looked more human-like than Llama. | CoNLL 2025, pp. 590-593, §§3.3-3.6, Figs. 5-6 | Uses a prompt-based word-association norm, not simultaneous play. Demographic prompts may not recover internal organization, and the study does not test behavioral convergence. |
| 2025, Song et al., `song2025mental` | Current best comparison across association task types; conditional use | Across five word-association tasks, neither static vectors, pretrained token embeddings, nor prompted LLMs matched human norms on every task. LLMs did better on retrieval/similarity-dominant tasks; static word-type embeddings did better on relatedness-dominant concept pairing. | IWCS 2025, pp. 208-216, Abstract, §§2-5, Conclusion and Limitations | The source compares evaluation methods as well as model families: cosine similarity for embeddings versus prompting for LLMs. It has no interactive convergence measure. Use only if the draft claims a unified human-likeness ranking. |
| 2025, Cazalets & Dambre, `cazalets2025benchmark` | Started line for interactive WSC | Players repeatedly submit words and win only by producing the same new word in a round; words may not be reused. The LLM-LLM simulation used a 20-round cap and a random first word. Success ranged from 50% to 100% across tested GPT pairs; self-play by the stronger model performed best. The authors warn that easy first words can inflate synchronization and may reflect co-occurrence or statistical agreement rather than mutual understanding. | HCI 2025, §3.1 Game Description, §3.2 Prompting/Dataset, Table 2, §5.1 | The reported results are LLM-LLM only. Starting-word bias is explicit. There is no human trajectory, preregistered path metric, fixed-start control, or paired human/model test. |
| 2025, Cazalets et al., `cazalets2025human` | Closest competitor and current best for human-LLM WSC | In a 2x2 design with 20 L1-English participants and GPT-4o, valid data comprised 89 human-human and 139 human-LLM games. Success rates did not differ significantly, but successful human-human games took 6.4 rounds on average versus 8.4 for human-LLM games. When partnered with the LLM, humans chose words less similar to the partner's previous word. Labeling the partner as AI versus human did not change these measures. | ACL 2025, pp. 603-607, Table 1, §3.3, p. 608 Limitations | Small, narrow sample; one LLM; successful-game timing only; the authors flag vocabulary-frequency mismatch and the inability of their metrics to capture richer adaptation. Most importantly, it already owns the basic human-LLM synchronization comparison. |

### Convergence and coordination games

| Year / source | Role | Verified claim | Locator | Limit and gap left |
|---|---|---|---|---|
| 2007, Selten & Warglien, `selten2007emergence` | Started line: common codes in a coordination game | 152 participants played at least 60 rounds in pairs, assigning strings of costly letters to geometric figures. In the pooled treatments, 28 of 57 pairs reached a common code; with the smallest letter repertoire, only 5 of 19 did. Role asymmetry and code efficiency aided coordination, while compositional grammars helped under novelty. | PNAS 104(18), pp. 7361-7365, Table 1, Fig. 3, Tables 2-4 | Artificial codes, repeated feedback, and human participants only. It establishes convergence as a coordination phenomenon but not model behavior, lexical free association, or embedding-defined directness. |
| 2021, Kumar et al., `kumar2021connector` | Major advance: cooperative semantic search | Connector is a two-player clue-and-guess game over a word board. Random-walk association models predicted speaker responses, guesser accuracy, and response times better than GloVe or Word2Vec in several analyses. Speakers adjusted later clues toward the word the guesser missed, and the adjustment predicted later success. | Cognitive Science 45(10), e13053, Abstract, §§4.2-4.5, Tables 7-8, §5.4 | Participants are human-human; associative and distributional models are used as predictors, not as live players. The task's clue/board mechanics differ substantially from simultaneous As One moves. |
| 2026, Aharon et al., `aharon2026tacit` | Current best for human/model tacit coordination | Across more than 20 open and closed LLMs, models often matched or exceeded human coordination in games requiring focal points without communication. They nonetheless failed on numerical common sense and culturally nuanced salience. More reasoning did not reliably improve coordination; scale and explicit salience prompting helped in some settings. | Findings of EMNLP 2026, pp. 42863-42871, Abstract, §§4.1-4.2, Limitations | Tasks use discrete payoff games, bargaining, and search-and-rescue coordinates, not lexical trajectories. Human baselines are from prior studies with specific populations. It shows shared salience can aid coordination, not that models share a human semantic world. |
| 2026, Maini et al., `maini2026coordination` | Current mechanistic comparison; conditional use | In a 15-round Group Binary Search game with 2-17 players, humans benefited from numerical feedback and improved across repeated games. LLM groups adapted less, switched more often even near the solution, and did not improve merely from mixing model families. | COLM 2026, pp. 1-10, Table 1, §§3.1-3.3, §§4.2-4.5 | Numeric group coordination under aggregate feedback, not lexical association or dyadic semantic search. Use it as current evidence about switching/adaptation, not as an As One comparator. |
| 2026, Wang et al., `wang2026aligned` | Current best caveat: lexical alignment can be non-partner-specific | Comparing 45 MLLM dyads (905 rounds) with 42 human dyads (3,288 rounds), agents had high task success and near-ceiling lexical overlap, but real and pseudo-dyads were statistically indistinguishable. Humans reduced effort and developed partner-specific lexical reuse; agents used verbose, pretrained-prior-driven descriptions. | EMNLP 2026, pp. 45006-45017, Abstract, §§4.1-4.3, Limitations | Multimodal tangram reference task; agent-agent versus human-human only; one main MLLM. It is not As One or a human-model mixed-panel result, but it directly motivates controlling for shared vocabulary and prior response correlation. |

### Semantic trajectories and representation probes

| Year / source | Role | Verified claim | Locator | Limit and gap left |
|---|---|---|---|---|
| 2022, Grand et al., `grand2022semantic` | Major advance: recover context-dependent human judgments from embedding geometry | Across 52 category-feature experiments and 1,400 human participants, semantic projection recovered human judgments better than overall word-vector proximity. The reported median correlation was `r = 0.47`; the adjusted median correlation was `0.52`. Performance varied substantially, and some category-feature pairs failed. | Nature Human Behaviour 6, pp. 975-979, Abstract, Results, Table 1, Figs. 2-5, Discussion | Static GloVe geometry plus offline human ratings. It neither observes dyadic word choice nor establishes that internal model representations are being used. |
| 2024, Gurnee & Tegmark, `gurnee2024space` | Current best representation-probe anchor | Linear probes on Llama-2 activations recover latitude/longitude and time across six datasets and three model scales; nonlinear probes add little. The authors explicitly state that decodability does not prove the model uses the representation and that space/time coordinates are not themselves a dynamic causal world model. | ICLR 2024, pp. 1-3, §2.2 Probing, §§3-4, Discussion pp. 9-10 | One representation family and supervised probe targets. It is a representation diagnostic, not a behavioral benchmark. It provides the cleanest evidence against equating path efficiency with internal traversal. |

### PRH/JEPA framing

| Year / source | Role | Verified claim | Locator | Limit and gap left |
|---|---|---|---|---|
| 2022, LeCun, `lecun2022path` | Started line for JEPA framing | The position paper proposes JEPA as a non-generative predictive architecture: encode observations, predict target representations rather than reconstruct inputs, optionally condition on latent variables, and use hierarchical JEPA components in a proposed world-model/planning system. | OpenReview primary PDF, pp. 2-3, 31-34, 46; primary-page claims recorded in `paper/assumption-ledger.md` | A position/blueprint paper, not an empirical language-model or game result. The live OpenReview PDF endpoint now challenges automated access; this dossier relies on the prior primary-PDF audit already recorded in the assumption ledger. |
| 2023, Assran et al., `assran2023ijepa` | Major advance: empirical JEPA | I-JEPA predicts target-block image representations from a context block rather than reconstructing pixels. It learns useful image representations without handcrafted view augmentations and improves several downstream vision tasks. The implementation is vision-only. | CVPR 2023, pp. 1-3, Fig. 2, §3 Method, §§5-10 | No language, dialogue, semantic association, or human comparison. It supports the architecture's feasibility, not the paper's semantic-world hypothesis. |
| 2024, Huh et al., `huh2024platonic` | Current theoretical framing; position, not confirmed law | The authors argue that deep-network representations are becoming more aligned across architectures, objectives, and modalities, and hypothesize convergence toward a shared statistical model of reality. Their limitations say models arrive at "similar but not the same" representations, different modalities can lack equivalent information, alignment metrics are debated, and a reported cross-modal alignment score of `0.16` leaves the interpretation open. | ICML 2024, pp. 1-2, §2, §6 Counterexamples and Limitations, p. 9 | Positional evidence and representation-alignment measurements, not behavior or causal world-model validation. It does not claim that models literally share human semantic worlds. |
| 2025, Huang, LeCun & Balestriero, `huang2025llm-jepa` | Forward-edge correction; optional/conditional citation | The preprint proposes a JEPA-style embedding-space objective for LLM training and fine-tuning using paired views such as text and code, and reports gains on several tasks. It explicitly calls this a first step and notes the need for non-trivial views and extra training cost. | arXiv:2509.14252v2, pp. 1-3, §§1-3, §5, Limitations | Preprint; no peer-reviewed venue verified. It does not play As One and does not measure semantic-world behavior. It does mean the final text must say "no JEPA player in this study," not "JEPA for language does not exist." |

## Closest-competitor register

| Source | Why close | Defensible differentiation | Unsupported differentiation to avoid |
|---|---|---|---|
| `cazalets2025human` | Same cooperative word-synchronization paradigm; compares human-human with human-GPT-4o adaptation | This paper uses a frozen, preregistered paired trajectory estimand across model panels and fixed starts, reports the Word2Vec miss, and keeps behavioral directness separate from representation alignment | "First human-versus-LLM study of word synchronization"; "prior work only studies individual responses"; "humans wander and models walk straight" as a general claim |
| `cazalets2025benchmark` | Directly introduced WSC and reports LLM-LLM synchronization | This paper adds human-model fixed-start pairing, a whole-path metric, explicit selection rules, and a cross-embedding promotion rule | "Novel cooperative word game"; treating the benchmark's LLM success rates as a human comparator |
| `zhang2026turing` | Large current human/model word-association comparison | It judges single cue-response pairs for human-likeness; this paper observes a multi-turn dyadic sequence and measures progress toward lexical agreement | "Prior work has not compared human and model word associations" |
| `aharon2026tacit` | Current large-scale human/model coordination without communication | It evaluates focal-point choice in payoff games; this paper uses unconstrained lexical association, simultaneous moves, and an embedding-defined path score | "Prior work has not tested model coordination without communication" |
| `wang2026aligned` | Strongest recent warning that lexical overlap may reflect shared pretrained priors rather than partner-specific grounding | This paper's behavioral comparison is explicitly not treated as partner-specific understanding; correlated model output is a live alternative explanation | "High lexical agreement demonstrates shared representations"; "models form common ground" |
| `kumar2021connector` | Cooperative word game and semantic search with association and embedding models | Connector uses clues over a board and human-human dyads; As One uses simultaneous association-only moves and directly compares human/model trajectory directness | "No cooperative word games have been used to study semantic search" |

## Paragraph-by-paragraph brief for the later author/agent draft

### Paragraph 1: Orient from human-model comparison to dyadic behavior

- **Purpose:** establish that direct behavioral comparison is legitimate, while
  preventing a leap from task performance to cognition or semantic worlds.
- **Order:** `binz2024cognitive` -> `mahowald2024dissociating` -> `zhang2026turing`.
- **Synthesis to land:** fitting an LLM to human choices and testing whether a single
  response looks human are established approaches; they do not observe two players
  adapting to one another under a shared lexical objective.
- **Quantitative anchor available:** Zhang et al.'s 150 cues, 2,050 judge responses,
  and 58%/47% association judgments.
- **Pivot:** interaction and trajectory are separate measurement problems.
- **Do not say:** passing a human-likeness test demonstrates a shared world model.

### Paragraph 2: Word association and synchronization

- **Purpose:** move from static association structure to interactive convergence and
  identify the closest competitor explicitly.
- **Order:** `dedeyne2019swow` -> `xiao2025mental` -> `cazalets2025benchmark` ->
  `cazalets2025human`. Use `song2025mental` only if the paragraph claims no model
  family dominates across association tasks.
- **Synthesis to land:** static norms establish what associates are available;
  recent models reproduce much semantic relatedness but not human frequency,
  diversity, or demographic structure. WSC turns association into a repeated
  coordination problem, and the 2025 human study already shows measurable
  human-LLM adaptation.
- **Credit the competitor:** state that Cazalets et al. established the human-LLM
  synchronization comparison and found slower successful convergence with GPT-4o.
- **Explicit delta:** this paper's target is not "whether" humans and models differ;
  it is whether a registered whole-path score adds directness information beyond
  success/turns under a fixed-start paired design.
- **Avoid overclaim:** do not compare 6.4 versus 8.4 successful-game rounds with the
  new fixed-start capped-round estimand as if they were the same quantity.

### Paragraph 3: Coordination, shared salience, and partner specificity

- **Purpose:** position As One among coordination games and introduce the strongest
  alternative explanation for high model-model agreement.
- **Minimum order:** `selten2007emergence` -> `kumar2021connector` ->
  `aharon2026tacit` or `maini2026coordination` -> `wang2026aligned`.
- **Synthesis to land:** convergence depends on shared salience/common ground and on
  the interaction mechanism, not merely on individual competence. Lexical overlap
  can arise from a shared task vocabulary or pretrained priors; it need not imply
  partner-specific grounding.
- **Most important citation:** `wang2026aligned`, because its pseudo-dyad control
  directly supports the paper's leading alternative: same-model output correlation
  may produce direct-looking trajectories without a shared semantic world.
- **Pivot:** As One controls the word history but not the model's pretrained prior,
  prompting, or decoding; its path-efficiency result is therefore behavioral and
  conditional.
- **Compression:** if the 0.6-page budget binds, keep Selten/Warglien as the line's
  origin, Aharon et al. as the current LLM coordination comparator, and Wang et al.
  as the interpretive warning. Use Connector only if a cooperative semantic-search
  example is needed.

### Paragraph 4: Semantic trajectories and representation probes

- **Purpose:** separate behavioral path scores from representation evidence and set
  up the PRH/JEPA discussion honestly.
- **Order:** `grand2022semantic` -> `gurnee2024space` -> `lecun2022path` ->
  `assran2023ijepa` -> `huh2024platonic`. Add `huang2025llm-jepa` only with its
  preprint status.
- **Synthesis to land:** embedding geometry can recover human judgments, and internal
  activations can encode structured information; both are evidence about
  representation or decodability. As One instead observes emitted words and projects
  them onto an external space.
- **PRH boundary:** PRH hypothesizes increasing alignment toward a shared statistical
  model of reality; it reports similar, not identical, representations and leaves
  metric interpretation open. As One does not measure cross-model alignment.
- **JEPA boundary:** LeCun proposed the architecture, I-JEPA demonstrated it in
  vision, and LLM-JEPA is an early language-training instantiation. None plays As One;
  the paper's JEPA proposal remains future work.
- **Avoid conflating:** "semantic trajectory" means the word sequence plotted in a
  chosen embedding, not a measured sequence of internal states.

### Paragraph 5: Gap pivot

- **Purpose:** close on the exact contribution without an empty "first" claim.
- **Synthesis to land:** the reviewed literature separately establishes human-model
  imitation, model lexicon alignment, interactive synchronization, coordination
  mechanisms, semantic geometry, and representational-convergence hypotheses.
- **Explicit contribution:** this paper joins the fixed-start As One protocol to a
  preregistered paired trajectory contrast and tests whether a whole-path score adds
  information about convergence directness. It reports the null/inconclusive
  Word2Vec interval and limits the inference to GLM-5.3 fixed-start self-play against
  historical human-human play.
- **Final pivot:** the result motivates representation- and policy-level follow-up;
  it does not adjudicate between them.

## Required bibliography work before drafting

### Blocking additions

The recommended brief cites these records and they are absent from
`paper/manuscript/references.bib`:

| Proposed key | Verified record |
|---|---|
| `binz2024cognitive` | Binz, Marcel; Schulz, Eric. "Turning Large Language Models into Cognitive Models." ICLR 2024. https://proceedings.iclr.cc/paper_files/paper/2024/hash/84b686f7cc7b7751e9aaac0da74f755a-Abstract-Conference.html |
| `mahowald2024dissociating` | Mahowald et al. "Dissociating language and thought in large language models." *Trends in Cognitive Sciences* 28(6), 517-540. DOI `10.1016/j.tics.2024.01.011`. |
| `dedeyne2019swow` | De Deyne et al. "The 'Small World of Words' English word association norms for over 12,000 cue words." *Behavior Research Methods* 51, 987-1006. DOI `10.3758/s13428-018-1115-7`. |
| `xiao2025mental` | Xiao et al. "Human-likeness of LLMs in the Mental Lexicon." CoNLL 2025, 586-601. DOI `10.18653/v1/2025.conll-1.38`. |
| `zhang2026turing` | Zhang et al. "Turing-like tests for language and vision demonstrate a narrowing gap between humans and AI." *Nature Human Behaviour*, published 2026-10-26. DOI `10.1038/s41562-026-02590-6`. |
| `selten2007emergence` | Selten, Reinhard; Warglien, Massimo. "The emergence of simple languages in an experimental coordination game." *PNAS* 104(18), 7361-7366. DOI `10.1073/pnas.0702077104`. |
| `kumar2021connector` | Kumar, Abhilasha A.; Steyvers, Mark; Balota, David A. "Semantic Memory Search and Retrieval in a Novel Cooperative Word Game." *Cognitive Science* 45(10), e13053. DOI `10.1111/cogs.13053`. |
| `aharon2026tacit` | Aharon et al. "Tacit Coordination of Large Language Models." Findings of EMNLP 2026, 42863-42899. DOI `10.18653/2026.findings-emnlp.2015`. |
| `wang2026aligned` | Wang et al. "Aligned but Not Partner-Specific: How Multimodal LLM Agents Succeed in Reference Games Without Forming Conceptual Pacts." EMNLP 2026, 45006-45023. DOI `10.18653/2026.emnlp-main.1978`. |
| `grand2022semantic` | Grand et al. "Semantic projection recovers rich human knowledge of multiple object features from word embeddings." *Nature Human Behaviour* 6, 975-987. DOI `10.1038/s41562-022-01316-8`. |
| `gurnee2024space` | Gurnee, Wes; Tegmark, Max. "Language Models Represent Space and Time." ICLR 2024. https://proceedings.iclr.cc/paper_files/paper/2024/hash/0a6059857ae5c82ea9726ee9282a7145-Abstract-Conference.html |
| `lecun2022path` | LeCun, Yann. "A Path Towards Autonomous Machine Intelligence." Version 0.9.2, 2022-06-27. OpenReview. |

### Conditional additions

| Proposed key | Add if |
|---|---|
| `song2025mental` | The draft says no model family consistently matches human association norms across task types. IWCS 2025, 208-230. |
| `maini2026coordination` | The coordination paragraph needs a second current result on switching/adaptation rather than focal points. COLM 2026, "High Volatility and Action Bias Distinguish LLMs from Humans in Group Coordination." |
| `huang2025llm-jepa` | The draft mentions language JEPA at all, or risks implying no JEPA-style LLM exists. arXiv:2509.14252v2, preprint. |
| `blevins2026accommodation` | The draft discusses model linguistic convergence beyond lexical agreement. EACL 2026, 791-807. DOI `10.18653/v1/2026.eacl-long.34`. |
| `zeng2026grounding` | The draft claims human and model dyads have not been compared in multi-turn lexical grounding. ACL 2026, 9061-9087. DOI `10.18653/v1/2026.acl-long.410`. |
| `cheng2026agency` | Full text is obtained and the draft makes a claim about non-linguistic human-AI coordination matching. Current status is unresolved below. |

## Reviewer-risk register

| Risk | Why a reviewer could raise it | Required handling |
|---|---|---|
| Same-game prior work | `cazalets2025human` already studies human-human and human-LLM WSC | Name it as the closest comparator. Claim the registered paired path-efficiency analysis, not the game or general human-LLM comparison. |
| Broad word-association prior work | `zhang2026turing`, `xiao2025mental`, and `song2025mental` already compare humans and models extensively | Reserve novelty for dynamic dyadic trajectories; do not claim first association comparison. |
| Tacit coordination prior work | `aharon2026tacit` evaluates human and LLM coordination without communication across many models | Do not claim first model coordination study. Distinguish discrete focal-point games from lexical free association and path directness. |
| Alignment without grounding | `wang2026aligned` shows near-identical agent labels even in pseudo-dyads with no shared history | Cite as support for correlated-prior and shared-vocabulary alternatives. Do not infer partner-specific grounding or shared meaning from lexical overlap. |
| Representation/behavior conflation | `grand2022semantic` and `gurnee2024space` show that geometry and activation probes answer representation questions | Describe path efficiency as an external-embedding behavioral diagnostic. Do not call it an internal trajectory or semantic-world measurement. |
| PRH overstatement | Huh et al. explicitly describe a hypothesis and report similar, not identical, representations with contested metrics | Say PRH hypothesizes convergence; never say this paper confirms it or that PRH claims exact identity. |
| JEPA overstatement | I-JEPA is vision-only; LLM-JEPA is an early language-training preprint; neither plays As One | Say "no JEPA player was tested here," not "JEPA for language is untested." |
| Historical human mismatch | C1/C2 use historical Cazalets human games under a different interface and execution environment | Keep the historical comparator visible in the same sentence as the result; avoid a controlled-replication claim. |
| Path sample and embedding dependence | C2 has 10-13 paired starts and includes a null Word2Vec interval; OOV coverage varies | Report these qualifiers. Do not summarize all three embeddings as uniformly significant. |
| Selective matched-game sample | C2 conditions on matched games with at least four rounds and may confound with game length | Say exactly "matched games with at least four total rounds"; never call them longest or hardest without a difficulty measure. |

## Sources actually checked

Checked as full primary text, with claims above tied to the cited sections or pages:

- `binz2024cognitive` — ICLR conference PDF.
- `mahowald2024dissociating` — publisher manuscript PDF.
- `dedeyne2019swow` — Springer/Behavior Research Methods PDF.
- `xiao2025mental` — ACL Anthology PDF.
- `song2025mental` — ACL Anthology PDF.
- `cazalets2025benchmark` — Ghent University open accepted manuscript plus Springer metadata.
- `cazalets2025human` — ACL Anthology PDF.
- `zhang2026turing` — author-hosted published Nature Human Behaviour PDF; publisher DOI metadata checked.
- `selten2007emergence` — university-hosted published-article PDF; PubMed/PMC metadata checked.
- `kumar2021connector` — author-hosted full article PDF and publisher page.
- `aharon2026tacit` — ACL Anthology PDF.
- `maini2026coordination` — COLM 2026 proceedings PDF.
- `wang2026aligned` — ACL Anthology PDF.
- `grand2022semantic` — publisher-formatted author PDF.
- `gurnee2024space` — ICLR conference PDF.
- `assran2023ijepa` — arXiv/CVPR PDF.
- `huh2024platonic` — PMLR PDF.
- `huang2025llm-jepa` — arXiv PDF.

Checked relevant primary sections but not used as verified source claims:

- `blevins2026accommodation` — ACL Anthology PDF, relevant results and limitations.
- `zeng2026grounding` — ACL Anthology PDF, relevant results and limitations.
- LeCun, `lecun2022path` — prior primary-PDF audit is recorded in
  `paper/assumption-ledger.md`; a fresh automated fetch was blocked by the live
  OpenReview challenge page.

## Unresolved source gaps

1. **`cheng2026agency`, "The Agency Gap" (CogSci 2026).** Primary metadata and abstract
   are visible, but the eScholarship full text could not be retrieved without
   JavaScript/browser verification. Do not cite claims beyond the abstract until the
   full paper is read. It may be a direct coordination comparator because it compares
   human-human and human-AI pairs, but its task is explicitly non-linguistic.
2. **Exact local Word2Vec and GloVe vector provenance.** The method papers are
   verified, but the repository still lacks a checksum, download URL, and local
   license record for the exact binary vectors, as recorded in
   `paper/bibliography-role-map.md`.
3. **Exhaustive forward-citation closure.** This dossier checked the 2025-2026
   ACL/EMNLP/EACL neighborhood and the principal theory papers, but it is not a
   systematic forward/backward citation database. Re-run a citation search from
   `cazalets2025human` immediately before submission.
4. **Final venue scope.** ACL 2027 has not yet made every future program decision, and
   CogSci 2027 remains a branch rather than a concurrent venue. Recheck the eventual
   venue's page budget and publication history before selecting the compressed
   citation set.

## Audit notes

- Theme ordering is explicit; chronology is respected inside each theme.
- Every core claim in the matrix comes from a primary page, not a title or abstract
  alone.
- The dossier does not draft final Related Work prose and does not modify
  `references.bib`, LaTeX, manuscript sections, or experiment artifacts.
