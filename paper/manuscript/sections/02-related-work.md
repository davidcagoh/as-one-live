# Related Work

Human--model comparisons increasingly use psychological tasks to ask whether
language models reproduce human behavior. Binz and Schulz
[@binz2024cognitive] fitted model outputs to cognitive-experiment data and
found that a learned adaptation could compete with task-specific accounts.
Mahowald et al. [@mahowald2024dissociating] distinguish formal linguistic
competence from functional competence, cautioning that fluent performance does
not by itself establish world knowledge. In a large word-association test,
Zhang et al. [@zhang2026turing] found that judges identified AI associations
near chance. These studies establish fitted behavior and single-response
human-likeness as useful comparisons. They do not observe two players making
interdependent choices over repeated rounds, where agreement and the route to
agreement become outcomes in their own right. This paper supplies that
dyadic behavioral unit for a fixed-start lexical game.

Word-association research supplies the vocabulary and structure over which such
interaction can occur. De Deyne et al. [@dedeyne2019swow] established
large-scale human association norms, and Xiao et al. [@xiao2025mental] found
that LLM lexicons reproduce semantic relatedness while compressing association
entropy and failing to capture all human demographic variation. Cazalets and Dambre
[@cazalets2025benchmark] then turned association into the cooperative Word
Synchronization Challenge, in which players win only by emitting the same new
word in a round. The closest comparator is Cazalets et al.
[@cazalets2025human], who compare human--human and human--GPT-4o play and find
similar success but slower successful convergence with the model; partnered
humans also choose words less similar to its previous word, and partner
labeling does not change these measures. Their study establishes direct
human--LLM synchronization comparison. Its successful-game timing does not
summarize directness across the whole trajectory. We add a preregistered,
fixed-start path score and paired comparison, while retaining the historical
baseline as a comparator rather than a controlled replication.

Coordination research helps explain why this interaction cannot be reduced to
individual lexical knowledge. Selten and Warglien [@selten2007emergence] showed
that repeated interaction supports common codes whose emergence depends on the
available repertoire and the roles of the players. Kumar et al.
[@kumar2021connector] found that association models predict behavior in a
cooperative clue-and-guess game, where speakers adjust later clues in response
to earlier failures. Aharon et al. [@aharon2026tacit] found that many LLMs can
match or exceed human focal-point coordination without communication, although
performance depends on the type of salience required. In a referential task,
Wang et al. [@wang2026aligned] found near-ceiling lexical overlap for model
dyads, but real and pseudo-dyads were statistically indistinguishable and
human pairs showed more partner-specific reuse. Together, these results imply
that shared salience, task vocabulary, interaction rules, and pretrained priors
can all create agreement. The gap this paper addresses is directness across a
common fixed-start sequence in a simultaneous association-only game. Because
self-play shares prompt and model, correlated output remains a live
alternative explanation for a direct-looking path.

Behavioral word-choice measures are distinct from representation probes.
LeCun [@lecun2022path] proposed joint-embedding predictive architectures as
world models that predict target representations rather than reconstruct
observations. Grand et al. [@grand2022semantic] showed that semantic projection
over word embeddings recovers rich human feature judgments, while Assran et al.
[@assran2023ijepa] showed that I-JEPA learns useful image representations by
predicting target-block representations. Gurnee and Tegmark
[@gurnee2024space] recovered space and time information from model activations,
but explicitly noted that decodability does not establish that the model uses
that information. These approaches measure geometry, learned representations,
or accessible internal information; they do not observe dyadic word choices.
Under the Platonic Representation Hypothesis (PRH), Huh et al.
[@huh2024platonic] hypothesize increasing representational alignment across
models and modalities toward a shared statistical model of reality; they report
similar rather than identical representations and acknowledge contested
alignment metrics. JEPA has since been adapted to language training as an
early preprint [@huang2025llm-jepa], but no reviewed JEPA experiment plays this
game or links representational alignment to its trajectory score. We therefore
measure emitted words projected into external embeddings, not internal
traversal, and we test no JEPA player or PRH alignment claim.

Across these literatures, the separate lines establish human--model imitation,
model lexicon alignment, interactive synchronization, coordination mechanisms,
semantic geometry, and representational-convergence hypotheses. What they do
not jointly provide is the trajectory-level contrast used here. This paper
joins fixed-start As One to a preregistered paired whole-trajectory estimand
and asks whether measured directness differs between GLM-5.3 self-play and
matched historical human play. The inferential gap
closed is behavioral and conditional: the paper evaluates directness
under one protocol and reports its embedding-dependent evidence, including the
Word2Vec interval that crosses zero. Representation probes and a JEPA-trained
policy remain separate next questions; the present result motivates them
without adjudicating between representational and policy explanations.

<!--
AUTHOR REVIEW:
- Confirm Cazalets et al. (2025) as the closest comparator. The claimed delta
  is the preregistered fixed-start paired whole-trajectory analysis, not the
  game or the general human--LLM synchronization comparison.
- Confirm the five-paragraph funnel and theme-then-chronology ordering within
  themes; retain or trim citation clusters to the final ACL page budget.
- Confirm the historical human baseline is described as a comparator, not a
  controlled replication. Verify that later sections preserve this boundary.
- Confirm the sentence-level separation between emitted-word path measures and
  activation/embedding probes. Do not relabel path efficiency as internal
  representation or semantic-world measurement.
- Confirm PRH and JEPA remain future-work framing. The LLM-JEPA citation is a
  preprint and is included so the text does not imply that no language-oriented
  JEPA work exists.
- Recheck forward citations from Cazalets et al. before submission. This draft
  avoids first/only assertions; novelty rests on the stated trajectory contrast.
- Missing citation keys, not edited in references.bib:
  binz2024cognitive, mahowald2024dissociating, dedeyne2019swow,
  xiao2025mental, zhang2026turing, selten2007emergence,
  kumar2021connector, aharon2026tacit, wang2026aligned, lecun2022path,
  grand2022semantic, gurnee2024space, huang2025llm-jepa.
-->
