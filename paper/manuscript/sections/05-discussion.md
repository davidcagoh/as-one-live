# Discussion

The two analyses have different evidential status. C1 is exploratory: on
nonidentical fixed starts, tested model self-play panels matched more often and
sooner than the historical human sample, but no held-out confirmatory
behavioral panel isolates a general model effect. C2 is narrower: under the
frozen path-efficiency rule, GLM-5.3 fixed-start self-play had higher measured
path efficiency than matched historical human-human games. That supported
result does not extend automatically to mixed dyads, free-choice play, or
other models. The broader convergence pattern does not become confirmatory
because one dense model condition also produced a more direct trajectory.

Together, the results are consistent with different convergence profiles or
search policies. Model self-play often reached agreement quickly, while the
GLM fixed-start trajectories backtracked less in distance than their paired
human comparators. A possible search explanation is immediate access to a
salient bridge word, more stable successive guesses, or less exploratory
movement before coordination. Same-model self-play provides another
explanation: both players sample under the same prompt and snapshot, so
correlated outputs or prompt-conditioned preferences can make agreement and
direct paths more likely. We did not measure candidate sets, search budgets,
response probabilities, or internal states, so the data cannot distinguish
among these accounts. They do not identify a causal mechanism or a shared or
divergent semantic world.

Path efficiency also has a specific inferential boundary. The metric projects
emitted word pairs into Word2Vec, GloVe, or MiniLM and compares their cosine
distances. It therefore describes movement in an external, embedding-defined
space, not how a player internally traversed that space. A higher score means
less backtracking relative to net distance reduction; it does not identify internal representations.
A behavioral difference alone cannot locate a representational difference.
Moreover, the convergence comparison is not evidence of general LLM superiority.
Mixed model dyads were slower than their self-play baselines in the tested
panels, and the human data came from a different historical setting.

## Limitations

The leading confound for self-play is prompt and decoding correlation. Two GLM
instances receive the same snapshot and default prompt, temperature, and
generation settings. These shared conditions can produce similar lexical
preferences and early agreement even without a common human-like semantic
geometry. The design has no neutral-prompt condition, temperature series,
seed manipulation, or response-distribution control that would separate
semantic similarity from correlated policy output. Mixed-model arms are useful
context, but they do not isolate the cause of self-play directness.

The human comparison retains a historical harness mismatch. Those games used
the original interface, instructions, timing, population, and free
first-word procedure. Fixed starts hold opening words constant but do not
equate the rest of the interaction. Model players instead receive an explicit
instruction to choose a new linking word under a different retry and error
environment. Human-model differences therefore mix possible semantic or
search differences with differences in task delivery and participation.

Selection and sample size further limit C2. The confirmatory sample contains
matched games with at least four total rounds, paired by canonical starting
pair. Requiring a match excludes uncoordinated play, while the minimum-length
rule conditions on duration; path efficiency may therefore remain confounded
by game length. The GLM advance-gate samples were larger, but the paired
contrasts used only 10 Word2Vec, 10 GloVe, and 13 MiniLM starts. This small
paired n makes interval boundaries fragile and does not support a
population-level effect for model or human dyads generally. C1 is also
exploratory, and its mixed-dyad results do not form a uniform ranking.

Embedding choice and coverage add another boundary. Exact Word2Vec coverage
was 74/87 human games and 249/261 GLM units; GloVe coverage was 79/87 and
252/261. MiniLM covered all 87 human and 261 GLM units. Word2Vec produced a
positive difference of 0.150, but its 95% interval crossed zero, from -0.010 to
0.318. GloVe and MiniLM excluded zero under the frozen rule. This promotion
does not make the effect embedding-independent, and no independent human
similarity judgment validates the metric.

## Future Work

The next step should separate policy from representation. A controlled program
could vary prompt neutrality, decoding temperature, seeds, candidate access,
and exploration instructions while holding fixed starts and response
constraints constant. An interface-matched human replication could test
whether the difference survives equal instructions, timing, and participation
conditions. Length-stratified or exact-length analyses are also needed before
path efficiency is treated as independent of selection.

At the representation level, the current scores are only a bridge to stronger
questions. A future study could compare As One behavior with preregistered
measures of cross-model representational alignment on common stimuli, without
assuming that either entails the other. The Platonic Representation Hypothesis
hypothesizes increasing alignment toward a shared statistical model of reality
[@huh2024platonic]. The present study does not test the Platonic Representation Hypothesis.
Its dependent measures are word choices and embedding-defined paths, not
alignment between internal representations.

JEPA offers another future comparison [@assran2023ijepa]. A defensible test
would implement a JEPA-based player with a fixed predictor, latent target,
action rule, vocabulary, prompt, and search budget, then compare it with
next-token players under the same interface. This could ask whether a
different learning objective changes convergence or search behavior. It would
not by itself test PRH unless a separate representation-alignment measurement
were linked prospectively to behavioral trajectories. Until those components
exist, the present evidence supports a narrow behavioral finding and leaves
internal representations, search mechanisms, semantic worlds, and
representational convergence open.
