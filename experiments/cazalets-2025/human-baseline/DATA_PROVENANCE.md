# Cazalets Data Provenance

## Upstream Source

- Repository: <https://github.com/Finebouche/words_synch_challenge>
- Frozen commit: `034c478f0db8d2e08d03ba4c93acf003008f6ab0`
- Source CSV: `benchmark/analysis/data/games.csv`
- Source URL:
  <https://raw.githubusercontent.com/Finebouche/words_synch_challenge/034c478f0db8d2e08d03ba4c93acf003008f6ab0/benchmark/analysis/data/games.csv>
- Source SHA-256:
  `2c63d75a0ac180470dea1d1c9323674abe0f542af2303f85b4d9cf930ac84e7d`
- Upstream license: MIT

## Extracted Files

- `data/human-first-word-pairs.json`: 87 English human-human games,
  filtered to `trueGameConfig == "human_vs_human"` and non-empty games.
- `data/human-games.jsonl`: complete English human-human word sequences.
- `data/human-bot-games.jsonl`: 193 English human-GPT-4o sequences,
  filtered to `trueGameConfig == "human_vs_bot"` and non-empty games.
- `*.manifest.json`: extraction filters, counts, hashes, mismatch
  accounting, and validation flags.

Participant identifiers were removed. Survey answers and other private
participant fields are not included. The extracted files preserve the
public game sequences and source outcome metadata needed to reproduce
the analyses.

The upstream MIT attribution and complete license text are reproduced
in the repository's
[third-party notices](../../../THIRD_PARTY_NOTICES.md).

## Citation

Please cite the upstream benchmark and associated work when using these
data. Preferred references are listed in `CITATION.cff` and the
[human baseline README](README.md).
