We use As One, a cooperative word-association game, as a behavioral probe
of lexical-semantic convergence in human and language-model dyads. On 83
nonidentical human starting pairs, historical human games matched within
16 total rounds in 61 cases (73.5%), whereas the tested Sol, DeepSeek,
and GLM-5.3 self-play panels matched more often and all reached a match.
Because this convergence comparison uses a historical baseline, we treat
it as exploratory.

We then ask whether matched games learned by GLM-5.3 self-play had
higher path efficiency, measured as net reduction in embedding distance
divided by total variation. Against matched human games, the
GLM-minus-human path-efficiency difference was +0.150 (95% CI
[-0.010, +0.318]) in Word2Vec, +0.135 ([+0.010, +0.247]) in GloVe, and
+0.198 ([+0.017, +0.359]) in MiniLM, over 10, 10, and 13 paired starts.
The preregistered rule promoted the claim because two intervals excluded
zero and MiniLM did not reverse direction.

The results support a narrow GLM-5.3 fixed-start result and an
exploratory convergence pattern. They are consistent with different
convergence profiles, but they do not establish general LLM
superiority, an internal representation, or a semantic-world
difference.
