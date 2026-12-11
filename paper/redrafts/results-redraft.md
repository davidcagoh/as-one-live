# Results (redraft)

> Notes for David. Restructured 8 December 2026 to the standard Results
> template, and reframed per your call: Sol, DeepSeek, and GLM self-play
> and cross-play are treated as equally legitimate evidence, and C1 and
> C2 are both the paper's findings, with no preregistration or
> confirmatory apparatus in the framing. The section opens with a short
> roadmap and the sample and exclusions stated once, then reports C1 and
> C2 in hypothesis order, each opening with the finding in plain words.
> Numbers appear once, in the subsection they belong to. "Pair"
> throughout, no "dyad". Numbers match the verified record. Figures are
> the three paper PNGs. Figure 1: act1-cumulative-convergence-v4.png.
> Figure 2: path-efficiency-explainer-labeled.png. Figure 3:
> path-efficiency-dotplot-three-embedding-v3.png.

## Results

We find support for both hypotheses: compared to pairs of humans playing As One, pairs of LLM players converged more often and more rapidly within the 16-round cap. Moreover, the embedding distances between words chosen by LLMs shrank along more direct trajectories. These results were strongest when the LLMs played against copies of themselves, as opposed to playing against different models.

### **Convergence Results**

**Hypothesis 1.** Pairs of large language models will take fewer rounds to
output matching words than human players in As One. The space of word
embeddings is continuous, which should allow a model to determine
"middle words" as good guesses. They should reach As One more quickly
than humans, whose answers rely on word associations that can be highly
personal. This advantage should be strongest when a large language model
is playing against a copy of itself.

From Cazalets and colleagues’ dataset, our baseline of human games reports 65 matches in 87 games (74.7%, capped mean 7.64 rounds). In contrast, our experiment with LLM players
matched 99.2% to 100% with capped means from 1.79 to 4.39 rounds.

As in Parikh [@parikh2026oneword] (see Section 2), we find that LLM players’ first-round outputs concentrated on a small set of frequent words, suggesting a peaked-prior confound to the superior convergence behavior.

This leads us to the findings of our fixed-start experiments, where the LLM-player games are initialized with fixed words identical to the human games in Cazalets’ benchmark. After removing the games where the first-round words are already identical, humans matched in 61 of 83 cases (73.5%), with a round-16 censored mean of 7.96 total rounds. On the same 83 starts, 100% of LLM games converged within the 16-round cap.

Games where both players were run by the same model: the censored means were 2.28 rounds for GPT 6.2 Sol, 2.67 for DeepSeek 4.1 Flash, and 2.98 for GLM-5.3, after averaging repetitions within each start and giving the 83 starts equal weight.

Games where different LLMs played on either side were slower than self-play but remained faster than human play. Going off all 83 starts, Sol/DeepSeek games averaged 4.49 and 4.40 rounds (since games were repeated swapping the models in Player A and Player B designations). This is an average of 2.16 rounds slower (95% bootstrap interval [1.81, 2.52]) than Sol-Sol games, slower on 72 starts, equal on 10, and faster on 1. Swapping the models between seats made little difference (0.08 rounds on average, interval crossing zero). Games with GLM 5.3 matched 98.8% to 100% and averaged 3.71 to 4.44 rounds across 249 repeated units per arm.

Figure 1. Cumulative convergence on fixed starts. Across the 83
nonidentical human starting pairs, each curve shows the fraction matched
by each total round. Human games matched in 61 of 83 cases (73.5%).
Sol, DeepSeek, and GLM-5.3 self-play all reached 100% within the cap.
Cross-play reached 100% more gradually, both orientations by round 15.

### Path efficiency results

**Hypothesis 2.** Distances in embedding space allow us to directly observe
the convergence behavior of the output words of LLMs compared to the
output words of humans. This would support our belief that LLMs receive
an advantage from the fact that they see words in continuous embedding
spaces. If the behavior remains pronounced when the players are two
different LLMs, this offers support for the Platonic Representation
Hypothesis that there exists a shared universal semantic world that LLMs
learn.

As in Section 3, we compute path efficiency as the net reduction from the opening pair to the terminal match, divided by total variation along the path. In this manner, higher values
indicate less backtracking for the same net progress.

Figure 2. Path efficiency explainer. Two real MiniLM trajectories. The
left panel shows a GLM-5.3 self-play game moving from one/apple to
jam/jam with total variation 0.70 and path efficiency 1.00. The right
panel shows a human game moving from dog/cat to foot/foot, with total
variation 1.58 and path efficiency 0.21. A higher path efficiency means
more of the observed distance reduction proceeds with fewer reversals.

For this computation, we excluded games with words that did not exist in the vocabularies of Word2Vec and GloVe. 74 of 87 human and 249 of 261 GLM games qualified for Word2Vec, 79 of 87 human and 252 of 261 GLM games qualified for GloVe, while MiniLM had embeddings for all games’ words.

We also ruled that games had to have at least four rounds for our calculation to avoid short games contributing trivial path efficiency measurements to our analysis. Across our 9 game configurations (3 self-play and 6 cross-model play), qualifying games numbered from 10 to 130 per configuration on MiniLM.

Our experiments find that model trajectories are more direct than human trajectories. Pairing each model population against the human baseline by starting pair, after averaging repetitions within a pair and resampling, the paired difference was positive for 26 of the 27 population-by-embedding comparisons, ranging from +0.012 to +0.493, with 18 of the 27 intervals excluding zero. The difference was largest in self-play, reaching +0.493 for Sol-Sol on MiniLM, though the largest differences rest on only 2 to 4 paired starts, since few self-play games run long enough to qualify. Cross-play differences were smaller, from +0.012 to +0.172, and their intervals often crossed zero.

Figure 3 shows the same comparison descriptively across all ten populations, with humans lowest in every embedding and the self-play advantage clearest in MiniLM and Word2Vec. Human-human play has the lowest
mean in every embedding (MiniLM 0.555, n=34; Word2Vec 0.577, n=28; GloVe
0.467, n=30). Self-play means are highest in MiniLM (0.726 to 0.750) and
nearly so in Word2Vec (0.753 to 0.844, against a mixed range of 0.682 to
0.755). In GloVe the ordering is less clean, since GLM self-play falls
inside the mixed range at 0.573 and Sol/DeepSeek cross-play is lowest
among the models at 0.527 to 0.533.

Figure 3. Path efficiency across ten populations, in MiniLM, Word2Vec,
and GloVe. Each point shows mean path efficiency over qualifying matched
games, with a 95% bootstrap confidence interval, and rows share the
MiniLM order. Human-human play has the lowest mean in every panel
(MiniLM 0.555, n=34; Word2Vec 0.577, n=28; GloVe 0.467, n=30).
Self-play means are highest in MiniLM and Word2Vec, while in GloVe GLM
self-play falls inside the mixed range. Denominators differ across panels
because Word2Vec and GloVe exclude games with words missing from their
vocabularies.
