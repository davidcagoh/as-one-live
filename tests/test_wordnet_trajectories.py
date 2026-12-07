import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from as_one.analysis.wordnet_trajectories import (
    _measure_population,
    analyze_measure,
)


class FakeSynset:
    def __init__(self, name: str, similarities: dict[str, float | None]):
        self.name = name
        self.similarities = similarities

    def path_similarity(self, other: "FakeSynset") -> float | None:
        return self.similarities.get(other.name)

    def wup_similarity(self, other: "FakeSynset") -> float | None:
        return self.similarities.get(other.name)


class FakeWordNet:
    NOUN = "n"

    def __init__(self, synsets: dict[str, list[FakeSynset]]):
        self._synsets = synsets

    def synsets(self, word: str, pos: str) -> list[FakeSynset]:
        self.asserted_pos = pos
        return self._synsets.get(word, [])


def sequence(
    game_id: str,
    pairs: list[tuple[str, str]],
    population: str = "sol-sol",
) -> dict:
    return {
        "population": population,
        "game_id": game_id,
        "unit_id": f"{game_id}:r01",
        "repetition": 1,
        "status": "matched",
        "source_rounds": len(pairs),
        "visibility": None,
        "pairs": pairs,
    }


class WordNetTrajectoryTests(TestCase):
    def test_uses_first_noun_synset_and_converts_similarity(self) -> None:
        dog = FakeSynset("dog.1", {"cat.1": 0.75})
        dog_second = FakeSynset("dog.2", {"cat.1": 1.0})
        cat = FakeSynset("cat.1", {"dog.1": 0.75})
        wordnet = FakeWordNet({"dog": [dog, dog_second], "cat": [cat]})

        rows, summary = _measure_population(
            [sequence("game-1", [("dog", "cat")])],
            {word: synsets[0] for word, synsets in wordnet._synsets.items()},
            "path_similarity",
        )

        self.assertEqual(len(rows), 1)
        self.assertAlmostEqual(rows[0]["distance"], 0.25)
        self.assertEqual(summary["games_included"], 1)

    def test_missing_noun_excludes_whole_game(self) -> None:
        dog = FakeSynset("dog.1", {})
        rows, summary = _measure_population(
            [sequence("game-1", [("dog", "missing"), ("dog", "dog")])],
            {"dog": dog},
            "path_similarity",
        )

        self.assertEqual(rows, [])
        self.assertEqual(summary["games_excluded_missing_words"], 1)
        self.assertEqual(summary["missing_words"], ["missing"])
        self.assertEqual(
            summary["excluded_reasons"]["missing_noun_synset"], 1,
        )

    def test_missing_similarity_excludes_whole_game(self) -> None:
        dog = FakeSynset("dog.1", {"cat.1": None})
        cat = FakeSynset("cat.1", {"dog.1": None})
        rows, summary = _measure_population(
            [sequence("game-1", [("dog", "cat")])],
            {"dog": dog, "cat": cat},
            "wup_similarity",
        )

        self.assertEqual(rows, [])
        self.assertEqual(summary["games_excluded_missing_similarity"], 1)
        self.assertEqual(
            summary["excluded_reasons"]["missing_similarity"], 1,
        )

    def test_output_columns_and_manifest(self) -> None:
        dog = FakeSynset("dog.1", {"cat.1": 0.5})
        cat = FakeSynset("cat.1", {"dog.1": 0.5})
        wordnet = FakeWordNet({"dog": [dog], "cat": [cat]})
        sequences = [sequence("game-1", [("dog", "cat")])]

        with TemporaryDirectory() as temporary:
            output = analyze_measure(
                sequences, "wordnet-path", Path(temporary), wordnet,
            )
            with (output / "trajectories.csv").open(newline="") as source:
                reader = csv.DictReader(source)
                rows = list(reader)
                self.assertEqual(reader.fieldnames, [
                    "population",
                    "unit_id",
                    "round_index",
                    "player_a_word",
                    "player_b_word",
                    "distance",
                ])
            self.assertEqual(rows, [{
                "population": "sol-sol",
                "unit_id": "game-1:r01",
                "round_index": "0",
                "player_a_word": "dog",
                "player_b_word": "cat",
                "distance": "0.5",
            }])
            manifest = json.loads(
                (output / "manifest.json").read_text(encoding="utf-8")
            )
            self.assertEqual(manifest["measure"], "wordnet-path")
            self.assertEqual(manifest["wordnet_version"], "3.0")
            self.assertEqual(manifest["per_population"]["sol-sol"], {
                "games": 1,
                "games_included": 1,
                "games_excluded_missing_words": 0,
                "games_excluded_missing_similarity": 0,
                "unique_words": 2,
                "missing_words": [],
                "excluded_reasons": {
                    "missing_noun_synset": 0,
                    "missing_similarity": 0,
                },
            })
