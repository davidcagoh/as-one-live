# Results

## Fixed-start convergence (C1)

We first asked whether dyads matched within 16 total rounds when both
players received the same fixed opening pair. After excluding four
identical normalized starts from the 87 human source games, the
comparison contained 83 nonidentical starts. The fixed pair is round 1,
and misses are censored at round 16. Figure 1 plots cumulative
convergence over this same denominator.

![Cumulative convergence on fixed starts. Across the 83 nonidentical human starting pairs, each curve shows the fraction matched by each total round. A fixed start counts as round 1, and misses are censored at the 16-round cap. Human games matched in 61/83 cases (73.5%). Sol, DeepSeek, and GLM-5.3 self-play all reached 100% within the cap. The two Sol/DeepSeek orientations also reached 100%, with cross-play showing a more gradual curve. C1 is exploratory and uses a historical human baseline from a different interface.](../assets/fig1-fixed-start-convergence.png){width=100%}

The historical human games matched in 61/83 cases (73.5%), with a
round-16 censored mean of 7.96 total rounds. Their cumulative curve
therefore reached 73.5% only by the cap. The remaining 22 starts stayed
unmatched through the observed window. This mean treats every missed start as
a 16-round observation, so every start contributes.

On the same 83 starts, all tested self-play panels reached 100%. Sol and
GLM contributed three repetitions per start, yielding 249/249 matching
units in each panel. DeepSeek contributed one unit per start and matched
83/83. After averaging repetitions within each start and giving the 83
starts equal weight, the censored means were 2.28 rounds for Sol, 2.67
for DeepSeek, and 2.98 for GLM-5.3. Their timing concentrated in
approximately the first three total rounds.

These self-play summaries do not characterize every tested model dyad.
After combining the 30 nonidentical pilot starts with a 53-start
top-up, all 83 nonidentical starts were available for both
Sol/DeepSeek orientations. Each mixed arm matched 249/249 repeated
units and averaged 4.49 rounds with Sol in seat A and 4.40 with
DeepSeek in seat A. Mixed minus Sol self-play, averaging the two mixed
orderings within each start, was 2.16 rounds slower (95% bootstrap
interval [1.81, 2.52]). It was slower on 72 starts, equal on 10, and
faster on one. GLM-containing mixed arms matched 98.8% to 100% and
averaged 3.71 to 4.44 rounds across 249 repeated units per arm. The
tested panels therefore show high match frequency with heterogeneous
timing across model mixtures.

A separate exploratory free-choice comparison supplies corroborating
context. Human games matched in 65/87 cases (74.7%, with capped mean 7.64
rounds), whereas the tested model arms matched 99.2% to 100% with capped
means from 1.79 to 4.39 rounds. Under free choice, the first words are
outcomes, and the tested model
first-word choices were concentrated on a small set of frequent words.
This comparison is therefore vulnerable to a peaked-prior confound and
does not replace the fixed-start result. One Sol/DeepSeek protocol error
is preserved but excluded from the 260 valid units. Treating it as
censored adds one unit and leaves the matches unchanged.

C1 remains exploratory and provisional. The fixed-start analysis
supports only a descriptive difference between the tested self-play
panels and the historical human sample under this protocol. It holds
opening words constant. Interface, instructions, participant population,
player harness, sampling, and repetition retain their original differences.
The result remains descriptive of these tested panels. General superiority,
a universal ranking, and internal representational differences remain
outside scope.

## Path efficiency under fixed starts (C2)

Path efficiency measures how directly a trajectory reduces semantic
distance: the net reduction from the opening pair to the terminal match
divided by total variation along the path (Methods). Higher values
indicate less backtracking for the same net progress. Figure 2
illustrates the calculation with two real MiniLM trajectories. The
GLM-5.3 self-play game moves from `one/apple` to `jam/jam` in five
rounds. Its net reduction and total variation are both 0.70, so its
path efficiency is 1.00. The human game moves from `dog/cat` to
`foot/foot` in six rounds. Its net reduction is 0.34 and total
variation is 1.58, so its path efficiency is 0.21. These single games
illustrate the metric.

![Path efficiency. Two real MiniLM trajectories. The left panel shows a GLM-5.3 self-play game moving from one/apple to jam/jam with total variation 0.70 and path efficiency 1.00. The right panel shows a human game moving from dog/cat to foot/foot, with red segments marking increases and green segments marking decreases in distance. Total variation is 1.58 and path efficiency is 0.21. A higher path efficiency means more of the observed distance reduction proceeds with fewer reversals. The games illustrate the metric across two examples.](../assets/fig2-path-efficiency-explainer.png){width=100%}

For the confirmatory contrast, we compared GLM-5.3 fixed-start
self-play with matched historical human-human play, subtracting the
human value from the GLM value. GLM repetitions were averaged within
canonical starting pair before resampling. The estimated difference was
positive for every registered embedding. Word2Vec gave +0.150 (95% CI
[-0.010, +0.318]) over 10 paired starts. GloVe gave +0.135 ([+0.010,
+0.247]) over 10 paired starts. MiniLM gave +0.198 ([+0.017,
+0.359]) over 13 paired starts. The corresponding qualifying GLM
self-play samples contained 50, 49, and 55 games, each above the
preregistered advance-gate minimum of 16.

The promotion rule required intervals excluding zero in at least two
embeddings, with MiniLM not reversing direction, together with a
passing advance gate. GloVe and MiniLM met the interval criterion.
MiniLM remained positive, and all gate counts passed. Under the frozen
rule, we therefore promoted the narrow GLM fixed-start claim. This
decision reflects unequal interval evidence across embeddings.
Word2Vec's interval includes zero and misses
the boundary by 0.010, while GloVe's lower bound clears zero by 0.010.
We report all three effects and treat the multi-embedding result as
preregistered robustness evidence under embedding-dependent measurement.

Figure 3 provides an exploratory MiniLM summary across ten
populations: historical human-human play, six directed mixed-model
populations, and three self-play populations. Each point is the mean
path efficiency over qualifying games, and each interval is a
percentile bootstrap confidence interval. Human-human play has the
lowest mean (0.555, n=34), the three self-play populations have the
highest means (0.726-0.750), and the directed mixed populations lie
between them (0.615-0.685). Unequal denominators, protocol
differences, and coverage differences limit this summary to the
described samples.

![Exploratory path efficiency across ten populations. Points show mean MiniLM path efficiency over qualifying matched games, with 95% bootstrap confidence intervals. Populations are grouped as human-human, self-play, and cross-play. Human-human play has the lowest mean (0.555, n=34). Self-play means range from 0.726 to 0.750, while mixed populations range from 0.615 to 0.685. Denominators differ across populations. This plot is exploratory and limited to these samples.](../assets/fig3-path-efficiency-populations.png){width=100%}

The supported claim is consequently narrow: GLM-5.3 fixed-start
self-play had higher measured path efficiency than matched historical
human-human games under the frozen rule. The paired samples contain only
10 to 13 starts. Qualifying games were matched and had at least four
total rounds, so the comparison conditions on success and duration and
may remain confounded by game length. Exact Word2Vec and GloVe lookup
also removes games containing out-of-vocabulary words. Their
fixed-start coverage was 74/87 human and 249/261 GLM games for Word2Vec,
and 79/87 human and 252/261 GLM games for GloVe. MiniLM covered 87/87
human and 261/261 GLM games. Finally, the human data come from a
historical interface and population. Fixed starts hold the opening
words constant. Instructions, deliberation, and broader interaction
conditions retain their original differences. The result does not establish the same
difference for other model dyads, free-choice play, or language models
generally. A semantic mechanism remains unidentified.
