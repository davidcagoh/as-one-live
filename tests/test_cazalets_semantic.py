import csv
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

import numpy as np

from as_one.analysis.cazalets_semantic import (
    extract_human_bot_records,
    extract_records,
    model_sequences,
    parse_word_sequence,
)
from as_one.analysis.semantic import (
    balancing_distances,
    calibrated_timing_index,
    largest_drop_share,
    late_retention_area,
    mirroring_distances,
    nonterminal_mean_ratio,
    normalized_pre_match_curve,
    pair_distances,
    path_efficiency,
    reduction_timing_index,
    summarize_trajectory,
    terminal_collapse_fraction,
    zero_exact_match_distances,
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


class HumanBotExtractionTests(TestCase):
    def test_extracts_valid_sequences_and_flags_round_mismatch(self) -> None:
        fieldnames = [
            "gameId", "language", "roundCount", "trueGameConfig", "status",
            "wordsPlayed1", "wordsPlayed2", "player1Id", "player2Id",
            "botId", "gameConfigPlayer1", "surveyAnswers1",
        ]
        stream = io.StringIO()
        writer = csv.DictWriter(stream, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerow({
            "gameId": "bot-1",
            "language": "en",
            "roundCount": "3",
            "trueGameConfig": "human_vs_bot",
            "status": "won",
            "wordsPlayed1": "['Dog', 'pet']",
            "wordsPlayed2": "['Cat', 'pet']",
            "player1Id": "private-human",
            "player2Id": "",
            "botId": "gpt-4o",
            "gameConfigPlayer1": "human_vs_bot_(bot_shown)",
            "surveyAnswers1": "private-survey",
        })
        writer.writerow({
            "gameId": "bot-2",
            "language": "en",
            "roundCount": "0",
            "trueGameConfig": "human_vs_bot",
            "status": "in_progress",
            "wordsPlayed1": "[]",
            "wordsPlayed2": "[]",
            "player1Id": "private-human-2",
            "player2Id": "",
            "botId": "gpt-4o",
            "gameConfigPlayer1": "human_vs_bot_(human_shown)",
            "surveyAnswers1": "private-survey-2",
        })
        writer.writerow({
            "gameId": "human-1",
            "language": "en",
            "roundCount": "2",
            "trueGameConfig": "human_vs_human",
            "status": "won",
            "wordsPlayed1": "['a', 'b']",
            "wordsPlayed2": "['c', 'b']",
            "player1Id": "private-human-3",
            "player2Id": "private-human-4",
            "botId": "",
            "gameConfigPlayer1": "human_vs_human_(human_shown)",
            "surveyAnswers1": "",
        })
        records, validation = extract_human_bot_records(
            stream.getvalue().encode(),
        )
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["bot_id"], "gpt-4o")
        self.assertEqual(records[0]["visibility"], "bot_shown")
        self.assertNotIn("player1Id", records[0])
        self.assertNotIn("surveyAnswers1", records[0])
        self.assertEqual(validation["excluded_empty_rounds"], 1)
        self.assertEqual(
            validation["excluded_non_human_bot_or_non_english"], 1,
        )
        self.assertEqual(len(validation["round_count_mismatches"]), 1)


class SemanticMetricTests(TestCase):
    def test_pair_mirroring_and_balancing_distances(self) -> None:
        player_a = np.array([[1, 0], [0, 1], [1, 1]], dtype=float)
        player_b = np.array([[0, 1], [1, 0], [1, 1]], dtype=float)
        distance = pair_distances(player_a, player_b)
        self.assertAlmostEqual(float(distance[0]), 1.0)
        self.assertAlmostEqual(float(distance[-1]), 0.0)
        mirror_a, mirror_b = mirroring_distances(player_a, player_b)
        self.assertEqual(mirror_a.shape, (2,))
        balance_a, balance_b = balancing_distances(player_a, player_b)
        summary = summarize_trajectory(
            distance, mirror_a, mirror_b, balance_a, balance_b,
        )
        self.assertEqual(summary["rounds"], 3)
        self.assertAlmostEqual(summary["terminal_distance"], 0.0)

    def test_exact_match_zeroing_and_terminal_collapse(self) -> None:
        pairs = [("dog", "cat"), ("pet", "animal"), ("fur", "hair"),
                 ("tail", "tail")]
        distances = np.array([0.8, 0.7, 0.6, 1e-16])
        cleaned = zero_exact_match_distances(pairs, distances)
        self.assertEqual(float(cleaned[-1]), 0.0)
        self.assertAlmostEqual(
            terminal_collapse_fraction(pairs, distances), 0.75,
        )
        self.assertAlmostEqual(
            nonterminal_mean_ratio(pairs, distances), 0.875,
        )

    def test_terminal_collapse_requires_three_transitions(self) -> None:
        pairs = [("dog", "cat"), ("pet", "animal"), ("hair", "hair")]
        self.assertIsNone(terminal_collapse_fraction(
            pairs, np.array([0.8, 0.7, 0.0]),
        ))

    def test_whole_path_shape_metrics(self) -> None:
        pairs = [("a", "b")] * 4 + [("same", "same")]
        abrupt = np.array([1.0, 1.0, 1.0, 1.0, 0.0])
        gradual = np.array([1.0, 0.75, 0.5, 0.25, 0.0])
        self.assertEqual(
            normalized_pre_match_curve(pairs, abrupt).shape, (11,),
        )
        self.assertGreater(
            late_retention_area(pairs, abrupt),
            late_retention_area(pairs, gradual),
        )
        self.assertGreater(
            largest_drop_share(pairs, abrupt),
            largest_drop_share(pairs, gradual),
        )
        self.assertAlmostEqual(path_efficiency(pairs, gradual), 1.0)

        wandering = np.array([1.0, 0.4, 0.9, 0.3, 0.0])
        self.assertLess(path_efficiency(pairs, wandering), 1.0)

    def test_reduction_timing_index_extremes_and_calibration(self) -> None:
        pairs = [("a", "b")] * 4 + [("same", "same")]
        late = np.array([1.0, 1.0, 1.0, 1.0, 0.0])
        uniform = np.array([1.0, 0.75, 0.5, 0.25, 0.0])
        self.assertAlmostEqual(reduction_timing_index(pairs, late), 1.0)
        self.assertAlmostEqual(reduction_timing_index(pairs, uniform), 0.0)
        self.assertAlmostEqual(
            calibrated_timing_index(0.7, [0.2, 0.3, 0.4]), 0.4,
        )

    def test_model_sequence_prepends_starting_pair(self) -> None:
        with TemporaryDirectory() as directory:
            run = Path(directory)
            results = run / "results"
            results.mkdir()
            (run / "manifest.json").write_text(
                json.dumps({"run_id": "run", "config": {}}),
                encoding="utf-8",
            )
            (results / "001.json").write_text(json.dumps({
                "game_id": "game-1",
                "starting_pair": ["dog", "cat"],
                "played_rounds": 1,
                "source_round_count": 2,
                "status": "matched",
                "rounds": [{"a_word": "pet", "b_word": "pet"}],
            }), encoding="utf-8")
            _, _, sequences = model_sequences(run)
        self.assertEqual(
            sequences["game-1"]["pairs"],
            [("dog", "cat"), ("pet", "pet")],
        )
