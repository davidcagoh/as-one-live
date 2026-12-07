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
