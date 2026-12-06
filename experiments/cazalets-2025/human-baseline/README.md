# Human Baseline: Cazalets et al.

The replication protocol is defined in
[`../protocol.md`](../protocol.md).

Exact source hashes, extraction filters, de-identification, and license
attribution are recorded in
[`DATA_PROVENANCE.md`](DATA_PROVENANCE.md). The repository-wide
third-party notice is [`THIRD_PARTY_NOTICES.md`](../../../THIRD_PARTY_NOTICES.md).

## Source

The human data comes from the Word Synchronization Challenge project:

- Repository: [Finebouche/words_synch_challenge](https://github.com/Finebouche/words_synch_challenge)
- Extraction: `benchmark/analysis/data/games.csv`
- Filter: `trueGameConfig == "human_vs_human"`

Related publications:

- [Human Alignment: How Much Do We Adapt to LLMs?](https://aclanthology.org/2025.acl-short.47/)
  by Cazalets, Janssens, Belpaeme, and Dambre, ACL 2025.
- [Word Synchronization Challenge: A Benchmark for Word Association
  Responses for Large Language Models](https://doi.org/10.1007/978-3-031-93864-1_1)
  by Cazalets and Dambre, HCII 2025.

## Protocol

In the ACL study, participants played 16 games: eight against another
human and eight against an AI, in random order. Each game begins with
each player freely choosing a word. Players then submit words
simultaneously. The goal is to submit the same new word; previously
used words are not allowed.

The human source uses free-choice first words. The model replication
uses each observed first-word pair as a frozen starting pair. It is
therefore a controlled starting-pair replication, not a replay of the
full human interaction protocol.

## Round Cap

The public project is not internally consistent about the terminal
round:

- The participant instruction says a game exceeding 15 turns is lost.
- `website/src/routes/player_game.js` sets `MAX_NUMBER_OF_ROUNDS = 15`.
- `benchmark/toy_example.py` uses `max_rounds=16`.
- The analysis clamps counts above 16 and marks count 16 as a loss.
- The raw CSV contains long outliers and in-progress games, including
  a 180-round record.

This replication follows the source `roundCount` convention of **16
total rounds including the starting words**. A fixed starting pair is
round 1, so it permits at most 15 later submissions. A match in round
16 counts as a win. An identical fixed starting pair is already
matched in round 1 and requires no model calls.

## Dataset

`data/human-first-word-pairs.json` contains:

- 87 human-human games
- 78 games recorded as won
- 9 games recorded as in progress
- 85 unique unordered starting pairs
- Two distinct `bumble`/`bumble` games
- Source round counts from 1 to 180

The file is kept unchanged from the supplied extracted JSON.

`data/derived/fixed-start-nonidentical-83.json` is the comparison
derivative. It removes the `hot`/`hot` record and all three
`bumble`/`bumble` records, leaving 83 nonidentical starts. The
adjacent manifest records all four exclusions, both hashes, and the
selection rule.

## Human-GPT-4o Sequences

`data/human-bot-games.jsonl` contains 193 valid English
human-`gpt-4o` games from the same source commit. It includes the full
simultaneous word sequences, source status, bot-shown/human-shown
visibility condition, and sequence length. Participant identifiers and
survey answers are removed.

One zero-round record is excluded. Two won records have a source
`roundCount` that disagrees with their equal sequence lengths; the
manifest records both mismatches and the analysis uses sequence length.
