### Path efficiency under fixed starts

Path efficiency measures how directly a trajectory reduces semantic distance:
the net reduction from the opening pair to the terminal match divided by total
variation along the path (Methods). Higher values indicate less backtracking
for the same net progress. Figure 2 illustrates the calculation with two real
MiniLM trajectories from the same fixed starting pair, `robot/star`. The
human-human game reaches `mars/mars` in round 7 after moving away from the
initial separation; its total variation is 1.93 and its path efficiency is
0.52. The GLM-5.3 self-play game reaches `empire/empire` in round 4, with total
variation 1.05 and path efficiency 0.95. These single games explain the metric;
they are not a population comparison.

For the confirmatory contrast, we compared GLM-5.3 fixed-start self-play with
matched historical human-human play, subtracting the human value from the GLM
value. GLM repetitions were averaged within canonical starting pair before
resampling. The estimated difference was positive for every registered
embedding. Word2Vec gave +0.150 (95% CI [-0.010, +0.318]) over 10 paired
starts; GloVe gave +0.135 ([+0.010, +0.247]) over 10 paired starts; and MiniLM
gave +0.198 ([+0.017, +0.359]) over 13 paired starts. The corresponding
qualifying GLM self-play samples contained 50, 49, and 55 games, each above the
preregistered advance-gate minimum of 16.

The promotion rule required intervals excluding zero in at least two
embeddings, with MiniLM not reversing direction, together with a passing
advance gate. GloVe and MiniLM met the interval criterion; MiniLM remained
positive; and all gate counts passed. Under the frozen rule, we therefore
promoted the narrow GLM fixed-start claim. This decision does not mean that all
three embeddings provided equally strong interval evidence. Word2Vec's interval
includes zero and misses the boundary by 0.010, while GloVe's lower bound clears
zero by 0.010. We report all three effects and treat the multi-embedding result
as preregistered robustness evidence, not as a claim that the effect is
embedding-independent.

Figure 3 provides an exploratory MiniLM display across ten populations:
historical human-human play, six directed mixed-model populations, and three
self-play populations. Each dot represents one source game after repeated runs
are averaged within the game. Human-human values are generally lower and
self-play values are generally higher in this descriptive sample, while the
mixed rows overlap broadly. The display includes no error bars and is not used
to rank the populations confirmatorily. Unequal denominators, protocol
differences, and coverage differences mean that the figure neither establishes
a universal ordering nor promotes the C2 claim beyond the frozen paired
contrast.

The supported claim is consequently narrow: GLM-5.3 fixed-start self-play had
higher measured path efficiency than matched historical human-human games under
the frozen rule. The paired samples contain only 10 to 13 starts. Qualifying
games were matched and had at least four total rounds, so the comparison
conditions on success and duration and may remain confounded by game length.
Exact Word2Vec and GloVe lookup also removes games containing out-of-vocabulary
words. Their fixed-start coverage was 74/87 human and 249/261 GLM games for
Word2Vec, and 79/87 human and 252/261 GLM games for GloVe; MiniLM covered 87/87
human and 261/261 GLM games. Finally, the human data come from a historical
interface and population. Fixed starts hold the opening words constant, not
the instructions, deliberation, or broader interaction conditions. The result
does not establish the same difference for other model dyads, free-choice
play, or language models generally, nor does it identify a semantic mechanism.
