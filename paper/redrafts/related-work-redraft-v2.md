# Related Work (redraft v2)

> Notes for David. Redraft attempt, 8 December 2026, built from your
> edited version plus the literature update. Structure: four threads,
> PRH, the game, tacit coordination (new), then word-association norms.
> The coordination thread opens with your line. Each thread ends with
> an "Unlike this thread, our work ..." sentence, as in your version.
> Two typos fixed from your file: "from of five" is now "from five",
> and the em dash in the party-game sentence is now a comma. Flags:
> the new citation keys below are placeholders and need real bib
> entries, as does Hall 2014, which is still `[@hall2014mindmeld]`.
> As One publication year is unresolved, Noble Knight lists 2024 while
> your text says 2025, so verify before submitting. Treat every claim
> below as unchecked until you have confirmed it against the paper it
> cites, per the SPUR Lab guide.

## Related Work

In this section, we outline a few threads of related academic work.

**Representations and the Platonic Representation Hypothesis (PRH).**
The PRH is a machine learning idea suggesting that as AI models grow larger and more capable, their internal ways of representing information converge toward a shared, underlying "map" of reality, across different models and modalities [@huh2024platonic]. LeCun [@lecun2022path] proposed joint-embedding predictive architectures (JEPA) as world models that predict target representations in latent space, with the proposed advantage that it directly learns representations corresponding to a universally shared statistical model of reality. JEPA has been adapted to language training as an early preprint [@huang2025llm-jepa]. 

We argue that word-association behaviors help us test support for the PRH in the language realm, which has been debated of late: while Grand and colleagues [@grand2022semantic] showed that semantic projection over word embeddings recovers rich human feature judgments, Gröger and colleagues [@groger2026aristotelian] show that after permutation-based null calibration, global spectral convergence largely disappears and only local neighbourhood similarity survives. (They propose an Aristotelian view where networks converge to shared local neighbourhood relationships rather than global geometry.) Complicating the picture, Koepke and colleagues [@koepke2026plato] find that cross-modal alignment is coarse and saturates with model strength, while Herbst and colleagues [@herbst2026alignment] reply that alignment persists with clean captions and peaks in later layers. 

Back to JEPAs, Balestriero and LeCun [@balestriero2026platonic] prove that JEPAs trained on different modalities learn the same representation up to one rotation when positive pairs are good views of one scene. They argue that next-token prediction is a JEPA with bad views. (This directly motivates a JEPA player as a natural follow-up for this paper.) We leave a more focused investigation of JEPA players and PRH alignment as follow-ups for this study. Unlike this thread, our work tests the hypothesis behaviourally rather than representationally, through the words players output over rounds instead of a direct comparison of internal representations.

**The board game As One.** Earlier described as the improv comedy exercise Convergence or Mind Meld (Hall, 2014) [@hall2014mindmeld], Clarendon Games published As One as a party game in 2025, where players choose a word from five random word cards, play them simultaneously, and must shout a word "linking them", getting up to three tries to shout the same word to score a point. This was popularized in the TikTok trend "Running a lap until we say the same word" in late 2026.

**LLMs in games of tacit coordination.** As One is an example of a tacit coordination problem, specifically Schelling's focal-point problem, where picks are expected to be focal, salient, or obvious [@schelling1960strategy]. Aharon and colleagues [@aharon2026tacit] give the first large-scale focal-point evaluation of LLMs, testing more than twenty models on cooperative and competitive games with human baselines. They find that LLMs often match or outperform humans while failing on numerical and culturally nuanced salience. Unlike their focus on games that are single-shot with multiple-choice focal points, we test iterative word convergence in As One. 

In the word association space, De Deyne and colleagues [@dedeyne2019swow] established large-scale human association norms, while Xiao and colleagues [@xiao2025mental] found that LLM lexicons reproduce semantic relatedness, finding that the same lexicons compress association entropy while missing some human demographic variation. Our work naturally extends this line of questioning. 

**Word synchronization and convention-forming behaviors by LLMs.&#32;**Baselines for human-and-LLM-comparison arise from Cazalets and Dambre [@cazalets2025benchmark] (revised in January 2026), who work with an adaptation of As One they call the Word Synchronization Challenge. Cazalets and colleagues [@cazalets2025human] further compare human-human and human-GPT-4o play, where human-LLM games converged less often and saw LLM players choose words more similar to the partner's previous word. In some coordination games, LLMs do worse than humans, as Gevers and Daelemans [@gevers2026concept] demonstrate on the board game Concept, and in other cases, they outperform humans as a trainable skill, as Deshpande and colleagues [@deshpande2026codenames] show in the game Codenames. Unlike this thread, our work pertains to the trajectories of the words output over the rounds of the game. This illuminates the round-wise dynamics of human and LLM As One players beyond the fact of convergence itself.

**Null models and confounds.&#32;**Parikh [@parikh2026oneword] supplies the null model to our experiment, finding that across 105 models on single-turn "pick a word" prompts, one answer takes 80 percent or more in 28 of 96 categories. That is, shared modal priors alone can produce convergence without any mutual adjustment. Rodriguez and colleagues [@rodriguez2026lexicon] show that LLM word associations mirror human frequency and concreteness trends across temperatures, while larger models emulate a single prototypical human and higher temperature increases variability. Hence, temperature settings must be reported alongside claims of convergence.

The naming-game literature shows the same coordination logic at population scale, since Ashery and colleagues [@ashery2025conventions] find that LLM populations spontaneously converge on conventions, while Barrie and Törnberg [@barrie2025leakage] object that such emergent behaviours are observationally equivalent to data leakage. (This objection applies to our emergent-convergence claim as well; we thus report our result as a behavioral finding.) Unlike this thread, our work tests coordination iteratively rather than in a single shot, and we control for initial convergence with fixed-pair experiments.