import csv
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from as_one.analysis.cazalets_semantic import (
    extract_records,
    parse_word_sequence,
)


class SequenceParsingTests(TestCase):
    def test_normalizes_words_and_rejects_empty_lists(self) -> None:
        self.assertEqual(
            parse_word_sequence("[' Dog ', 'CAT']", "test"),
            ["dog", "cat"],
        )
        with self.assertRaises(ValueError):
            parse_word_sequence("[]", "test")

    def test_rejects_non_string_words(self) -> None:
        with self.assertRaises(TypeError):
            parse_word_sequence("[1, 2]", "test")


class ExtractionTests(TestCase):
    def test_filters_and_validates_against_packet(self) -> None:
        fieldnames = [
            "gameId", "language", "roundCount", "trueGameConfig", "status",
            "wordsPlayed1", "wordsPlayed2", "player1Id", "player2Id",
        ]
        with TemporaryDirectory() as directory:
            root = Path(directory)
            packet = root / "packet.json"
            packet.write_text(json.dumps({
                "pairs": [{
                    "gameId": "human-1",
                    "player1_first": "Dog",
                    "player2_first": "Cat",
                }]
            }), encoding="utf-8")
            stream = io.StringIO()
            writer = csv.DictWriter(stream, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerow({
                "gameId": "human-1",
                "language": "en",
                "roundCount": 2,
                "trueGameConfig": "human_vs_human",
                "status": "won",
                "wordsPlayed1": "['Dog', 'pet']",
                "wordsPlayed2": "['Cat', 'pet']",
                "player1Id": "private-a",
                "player2Id": "private-b",
            })
            writer.writerow({
                "gameId": "empty-1",
                "language": "en",
                "roundCount": 0,
                "trueGameConfig": "human_vs_human",
                "status": "in_progress",
                "wordsPlayed1": "[]",
                "wordsPlayed2": "[]",
                "player1Id": "private-c",
                "player2Id": "private-d",
            })
            writer.writerow({
                "gameId": "bot-1",
                "language": "en",
                "roundCount": 1,
                "trueGameConfig": "human_vs_bot",
                "status": "won",
                "wordsPlayed1": "['a']",
                "wordsPlayed2": "['a']",
                "player1Id": "private-e",
                "player2Id": "",
            })
            records, validation = extract_records(
                stream.getvalue().encode(),
                packet,
            )
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["player_a_words"], ["dog", "pet"])
        self.assertEqual(records[0]["player_b_words"], ["cat", "pet"])
        self.assertNotIn("player1Id", records[0])
        self.assertEqual(validation["excluded_empty_rounds"], 1)
        self.assertEqual(validation["excluded_non_human_or_non_english"], 1)
