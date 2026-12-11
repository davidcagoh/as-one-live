# Discussion (redraft)

> Notes for David. Redone 8 December 2026 in your voice, following your
> redrafts of the introduction, related work, and methods: flowing
> sentences with reasons inline, concrete parenthetical examples, and
> "we" as the actor, instead of the staccato one-idea-per-sentence
> style. Template: findings restatement, interpretation with competing
> explanations, the metric's inferential boundary, limitations, future
> work. "Pair" throughout, no "dyad". C1 and C2 are both the paper's
> findings, per your 8 December call: Sol, DeepSeek, and GLM self-play
> and cross-play are treated as equally legitimate evidence, with no
> preregistration or confirmatory apparatus in the framing. The
> future-work direction is the JEPA-trained player and PRH, per your
> settled open question.

## Discussion

We find that As One games where LLMs played against copies of themselves matched more often and sooner than the human baseline. Performance-wise, games played by two different LLMs fell between self-play and human-play. The same pattern is true of path-efficiency, the metric we define for whether LLMs take direct paths to a convergent answer compared to humans. 

The results suggest that different LLMs might have different internal representations for the same words, or different search/convergence policies for this word synchronization game. Perhaps when both players are the same LLM, they have immediate access to a salient bridge word, more stable successive guesses due to correlated distributions, or simply require less exploratory movement before coordination. More cynically, if both players sample under the
same prompt and snapshot, correlated outputs or prompt-conditioned
preferences can make agreement and direct paths more likely. Further work could measure internal states or investigate the effect of search/reasoning budgets with the goal of identifying a causal mechanism. This would complement our computed metric of path efficiency, which describes movement in an external, embedding-defined space rather than an internal activations or states. 

### Limitations

The experimental harness held constant the prompt and configurations for LLM calls in our experiment. We also ensured that fixed-start games had models starting off with the Round-1 words as the human baselines. That said, broader interaction conditions retain their original differences, such as the precise interface and instructions the humans received. Our Model players receive an explicit instruction to choose a new linking word and allow for a different retry and error environment for entries that cannot be parsed. Given these differences in task delivery, we may not declare a general superiority of LLMs to humans in the As One game. 

As discussed in Section 4, the fact that some games are played by a model against a copy of itself presents a source of confounding in the form of prompt and decoding correlation. The shared conditions received by two model instances (game progress and default prompt,
temperature, and generation settings) can produce similar lexical preferences and early agreement even when a common human-like semantic geometry is absent. The design has no
neutral-prompt condition, temperature series, seed manipulation, or
response-distribution control that would separate semantic similarity
from correlated policy output. We run mixed-model games as useful context but do not yet isolate causal mechanisms for the high path-efficiency of self-play games. 

We also acknowledge that the path efficiency result is constrained by the need for games with at least four total rounds, and thus may be confounded by the length of the game. 

Finally, in selecting three different embeddings (Word2Vec, GloVe and MiniLM), we provide support for the robustness of our result; however, some games had words absent from Word2Vec or GloVe and so we could not include those in our path efficiency computations. Moreover, Word2Vec's 95% interval crossed zero. 

### Future work

Further work investigating causal mechanisms with rigor should separate policy from representation. A controlled program could vary prompt neutrality, decoding temperature, seeds,
candidate access, and exploration instructions while holding fixed starts
and response constraints constant. A new human baseline can also be rerun with a precise matching interface identical to how we presented the game to LLMs. 

At the representation level, the current scores are only a bridge to
stronger questions. A future study could compare As One behavior with measures of cross-model representational alignment in word tokens (such as Procrustes) or on
common stimuli and test whether either entails the other. Studying internal representations strengthens interrogation of The Platonic
Representation Hypothesis, which posits increasing alignment toward a
shared statistical model of reality [@huh2024platonic] beyond the behaviors we describe.

JEPA offers another future comparison [@assran2023ijepa]. A defensible
test could implement a JEPA-based player with a fixed predictor, latent
target, action rule, vocabulary, prompt, and search budget, then compare
it with next-token LLMs under the same interface. This can test whether the JEPA learning objective indeed impacts As One convergence behavior as would be expected of a model with a good-view advantage. Measuring the alignment of internal representations and prospectively linking them to behavioral trajectories would be an even stronger test for the PRH.  