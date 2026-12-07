# Bibliography Role Map

## Verification standard

Metadata below was checked against an authoritative publisher, proceedings,
arXiv, official software repository, or pinned model-card record on 2026-12-07.
Existing keys are preserved. Entries whose metadata cannot be verified are not
added to `references.bib`.

Status values:

- `verified`: metadata and locator agree with the authoritative record.
- `unresolved`: do not add or cite until the source is verified.

## Citation roles

| Key | Status | Planned role | Paper location | Verified metadata and locator |
|---|---|---|---|---|
| `cazalets2025human` | verified | Human-human baseline, source procedure, historical comparison | Methods, Results C1, Limitations | Cazalets, Janssens, Belpaeme, Dambre. "Human Alignment: How Much Do We Adapt to {LLMs}?" ACL 2025 Short Papers, pp. 603-613. DOI `10.18653/v1/2025.acl-short.47`. https://aclanthology.org/2025.acl-short.47/ |
| `cazalets2025benchmark` | verified | Word Synchronization Challenge benchmark and game context | Introduction and Methods | Cazalets and Dambre. "Word Synchronization Challenge: A Benchmark for Word Association Responses for Large Language Models." HCII 2025, LNCS 15770, pp. 3-19, Springer, 2025. DOI `10.1007/978-3-031-93864-1_1`. https://link.springer.com/chapter/10.1007/978-3-031-93864-1_1 |
| `finebouche2025word` | verified | Public game implementation/artifact provenance, not empirical evidence | Methods or artifact appendix only if implementation provenance is discussed | `Finebouche/words_synch_challenge`, commit `034c478f0db8d2e08d03ba4c93acf003008f6ab0`, verified by GitHub API. https://github.com/Finebouche/words_synch_challenge/tree/034c478f0db8d2e08d03ba4c93acf003008f6ab0 |
| `huh2024platonic` | verified | Definition and motivation for the Platonic Representation Hypothesis | Discussion, Future Work | Huh, Cheung, Wang, Isola. "Position: The Platonic Representation Hypothesis." ICML 2024, PMLR 235:20617-20642. https://proceedings.mlr.press/v235/huh24a.html |
| `assran2023ijepa` | verified | Definition of JEPA and rationale for a future prediction-based model comparison | Future Work | Assran et al. "Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture." CVPR 2023, pp. 15619-15629. DOI `10.1109/CVPR52729.2023.01499`. https://arxiv.org/abs/2301.08243 |
| `mikolov2013wordvec` | verified | Word2Vec representation method used for one registered trajectory analysis | Methods | Mikolov, Chen, Corrado, Dean. "Efficient Estimation of Word Representations in Vector Space." arXiv:1301.3781v3, 2013. DOI `10.48550/arXiv.1301.3781`. https://arxiv.org/abs/1301.3781 |
| `pennington2014glove` | verified | GloVe representation method used for one registered trajectory analysis | Methods | Pennington, Socher, Manning. "GloVe: Global Vectors for Word Representation." EMNLP 2014, pp. 1532-1543. DOI `10.3115/v1/D14-1162`. https://aclanthology.org/D14-1162/ |
| `sentence_transformers_minilm` | verified | Exact representation model, revision, and cosine-distance extraction used for the MiniLM analysis | Methods; data/code appendix | `sentence-transformers/all-MiniLM-L6-v2`, revision `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`, Apache-2.0, created 2022-03-02, Hugging Face API. https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/tree/1110a243fdf4706b3f48f1d95db1a4f5529b4d41 |
| `binz2024cognitive` | verified | Background on fitting model behavior to human cognitive-experiment data | Related Work | Binz and Schulz. "Turning Large Language Models into Cognitive Models." ICLR 2024. https://proceedings.iclr.cc/paper_files/paper/2024/hash/84b686f7cc7b7751e9aaac0da74f755a-Abstract-Conference.html |
| `mahowald2024dissociating` | verified | Boundary between formal language behavior and functional or world knowledge | Related Work, Discussion boundary | Mahowald, Ivanova, Blank, Kanwisher, Tenenbaum, Fedorenko. "Dissociating Language and Thought in Large Language Models." Trends in Cognitive Sciences 28(6), pp. 517-540, 2024. DOI `10.1016/j.tics.2024.01.011`. |
| `zhang2026turing` | verified | Large-scale human-model comparison for single-response word association | Related Work | Zhang et al. "Turing-Like Tests for Language and Vision Demonstrate a Narrowing Gap Between Humans and AI." Nature Human Behaviour, 2026. DOI `10.1038/s41562-026-02590-6`. https://www.nature.com/articles/s41562-026-02590-6 |
| `dedeyne2019swow` | verified | Human word-association norms and association structure | Related Work | De Deyne, Navarro, Perfors, Brysbaert, Storms. "The Small World of Words English Word Association Norms for Over 12,000 Cue Words." Behavior Research Methods 51(3), pp. 987-1006, 2019. DOI `10.3758/s13428-018-1115-7`. |
| `xiao2025mental` | verified | Human-likeness and demographic limits of LLM association lexicons | Related Work | Xiao, Duan, Haslett, Cai. "Human-Likeness of LLMs in the Mental Lexicon." CoNLL 2025, pp. 586-601. DOI `10.18653/v1/2025.conll-1.38`. https://aclanthology.org/2025.conll-1.38/ |
| `selten2007emergence` | verified | Emergence of common codes in repeated coordination | Related Work | Selten and Warglien. "The Emergence of Simple Languages in an Experimental Coordination Game." PNAS 104(18), pp. 7361-7366, 2007. DOI `10.1073/pnas.0702077104`. |
| `kumar2021connector` | verified | Cooperative word game used to study semantic search | Related Work | Kumar, Steyvers, Balota. "Semantic Memory Search and Retrieval in a Novel Cooperative Word Game." Cognitive Science 45(10), e13053, 2021. DOI `10.1111/cogs.13053`. |
| `aharon2026tacit` | verified | Human-model comparison for hidden simultaneous coordination | Related Work | Aharon, La Malfa, Wooldridge, Kraus. "Tacit Coordination of Large Language Models." Findings of EMNLP 2026, pp. 42863-42899. DOI `10.18653/2026.findings-emnlp.2015`. https://aclanthology.org/2026.findings-emnlp.2015/ |
| `wang2026aligned` | verified | Lexical alignment, pseudo-dyads, and partner-specific reuse | Related Work, Discussion alternative explanation | Wang, Mishra, Ozyurek, Rubio-Fernandez, Ghaleb. "Aligned but Not Partner-Specific: How Multimodal LLM Agents Succeed in Reference Games Without Forming Conceptual Pacts." EMNLP 2026, pp. 45006-45023. DOI `10.18653/2026.emnlp-main.1978`. https://aclanthology.org/2026.emnlp-main.1978/ |
| `lecun2022path` | verified | Origin and definition of JEPA | Related Work, Future Work | LeCun. "A Path Towards Autonomous Machine Intelligence." Version 0.9.2, OpenReview, 2022. https://openreview.net/pdf?id=BZ5a1r-kVsf |
| `grand2022semantic` | verified | Embedding geometry as a model of human feature judgments | Related Work | Grand, Blank, Pereira, Fedorenko. "Semantic Projection Recovers Rich Human Knowledge of Multiple Object Features from Word Embeddings." Nature Human Behaviour 6(7), pp. 975-987, 2022. DOI `10.1038/s41562-022-01316-8`. |
| `gurnee2024space` | verified | Representation probes and the limit that decodability does not show use | Related Work, Discussion boundary | Gurnee and Tegmark. "Language Models Represent Space and Time." ICLR 2024. https://proceedings.iclr.cc/paper_files/paper/2024/hash/0a6059857ae5c82ea9726ee9282a7145-Abstract-Conference.html |
| `huang2025llm-jepa` | verified | Preprint applying JEPA-style objectives to language training | Related Work, Future Work | Huang, LeCun, Balestriero. "LLM-JEPA: Large Language Models Meet Joint Embedding Predictive Architectures." arXiv:2509.14252, 2025. DOI `10.48550/arXiv.2509.14252`. https://arxiv.org/abs/2509.14252 |

## Citation boundaries

- `cazalets2025human` supports the source study and human baseline. It does not
  support a controlled model-versus-human replication because the interface,
  population, and execution differ.
- `cazalets2025benchmark` supports the benchmark/game context. It should not be
  cited as evidence that this repository's 16-round source convention validates
  every benchmark scoring choice.
- `finebouche2025word` is an implementation locator. It is not evidence for the
  empirical claims.
- `huh2024platonic` and `assran2023ijepa` define concepts and motivate future
  work. No current result tests PRH or a JEPA-trained language model.
- `mikolov2013wordvec`, `pennington2014glove`, and
  `sentence_transformers_minilm` support representation construction only.
  Semantic distance remains a secondary diagnostic and conclusions depend on
  embedding choice and OOV coverage.

## Unresolved citation gaps

| Topic | Status | Why not added |
|---|---|---|
| Wu-Palmer robustness | unresolved/not needed unless the claim returns | The current paper decision is to drop the unsupported Wu-Palmer robustness claim. Adding a method citation would not create the missing empirical artifact. |
| Free-association robustness | unresolved/not needed unless the claim returns | No free-association analysis exists. A citation cannot supply evidence. |
| Exact source/license record for the local `word2vec-google-news-300` and `glove-wiki-gigaword-100` downloaded vectors | unresolved | Manifests identify the model names but do not record a checksum, download URL, or local license record for the binary vector files. The method papers are verified; the exact local vector artifacts are not fully provenance-locked. |

## Verification locators

- ACL Anthology BibTeX and DOI record:
  https://aclanthology.org/2025.acl-short.47/
- SpringerLink/Crossref chapter record:
  https://link.springer.com/chapter/10.1007/978-3-031-93864-1_1
- PMLR article and BibTeX:
  https://proceedings.mlr.press/v235/huh24a.html
- CVPR/IEEE DOI metadata:
  https://doi.org/10.1109/CVPR52729.2023.01499
- ACL Anthology GloVe record:
  https://aclanthology.org/D14-1162/
- arXiv Word2Vec record:
  https://arxiv.org/abs/1301.3781
- Pinned Hugging Face model record:
  https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/tree/1110a243fdf4706b3f48f1d95db1a4f5529b4d41
- GitHub API commit record:
  https://api.github.com/repos/Finebouche/words_synch_challenge/commits/034c478f0db8d2e08d03ba4c93acf003008f6ab0
