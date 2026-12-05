from unittest import TestCase

import numpy as np

from as_one.analysis.dyad_trajectories import (
    analyze_population,
    comparison_rows,
    normalized_vector_map,
    paired_comparison_rows,
    static_word_vector,
)


class StaticEmbeddingTests(TestCase):
    def test_token_average_fallback_is_explicit(self) -> None:
        model = {
            "sit": np.array([1.0, 0.0]),
            "up": np.array([0.0, 1.0]),
        }
        self.assertIsNone(static_word_vector(model, "sit up", False))
        vector = static_word_vector(model, "sit up", True)
        self.assertIsNotNone(vector)
        self.assertAlmostEqual(float(vector[0]), 0.5)
        vectors, missing = normalized_vector_map(
            ["dog", "sit up"], model, True,
        )
        self.assertIn("sit up", vectors)
        self.assertEqual(missing, ["dog"])


class PopulationMetricTests(TestCase):
    def setUp(self) -> None:
        self.vectors = {
            "dog": np.array([1.0, 0.0]),
            "cat": np.array([0.0, 1.0]),
            "pet": np.array([0.7, 0.7]),
            "animal": np.array([1.0, 0.0]),
            "fur": np.array([0.0, 1.0]),
            "hair": np.array([1.0, 0.0]),
            "tail": np.array([0.7, 0.7]),
        }

    def test_exact_match_is_zero_and_short_games_are_excluded(self) -> None:
        sequences = [{
            "population": "human",
            "game_id": "game-1",
            "unit_id": "game-1",
            "repetition": 1,
            "status": "won",
            "source_rounds": 4,
            "visibility": None,
            "pairs": [
                ("dog", "cat"), ("pet", "animal"),
                ("fur", "hair"), ("tail", "tail"),
            ],
        }]
        metrics, trajectories, coverage = analyze_population(
            sequences, self.vectors,
        )
        self.assertEqual(float(trajectories[-1]["distance"]), 0.0)
        self.assertIsNotNone(metrics[0]["terminal_collapse_fraction"])
        self.assertEqual(coverage["games_complete"], 1)

    def test_oov_is_excluded_instead_of_becoming_distance(self) -> None:
        sequences = [{
            "population": "human",
            "game_id": "game-1",
            "unit_id": "game-1",
            "repetition": 1,
            "status": "won",
            "source_rounds": 2,
            "visibility": None,
            "pairs": [("dog", "missing"), ("dog", "dog")],
        }]
        metrics, _, coverage = analyze_population(sequences, self.vectors)
        self.assertEqual(metrics, [])
        self.assertEqual(coverage["games_excluded_oov"], 1)

    def test_comparison_keeps_human_human_as_baseline(self) -> None:
        metrics = [
            {
                "population": "human-human",
                "starting_pair": f"dog|cat-{index}",
                "terminal_collapse_fraction": value,
            }
            for index, value in enumerate((0.9, 0.8, 1.0))
        ]
        metrics.extend({
            "population": "human-bot",
            "starting_pair": f"dog|cat-bot-{index}",
            "terminal_collapse_fraction": value,
        } for index, value in enumerate((0.7, 0.6)))
        rows = comparison_rows(metrics)
        self.assertEqual(rows[0]["baseline"], "human-human")
        self.assertGreater(rows[0]["difference"], 0)

    def test_paired_comparison_resamples_starting_pairs(self) -> None:
        metrics = []
        for pair, control, mirror in (
            ("dog|cat", 0.8, 0.7),
            ("hot|ice", 0.9, 0.8),
        ):
            metrics.extend([
                {
                    "population": "pilot-bridge-bridge",
                    "starting_pair": pair,
                    "terminal_collapse_fraction": control,
                },
                {
                    "population": "pilot-mirror-bridge",
                    "starting_pair": pair,
                    "terminal_collapse_fraction": mirror,
                },
            ])
        rows = paired_comparison_rows(metrics)
        self.assertEqual(rows[0]["comparison_type"], "paired")
        self.assertEqual(rows[0]["baseline_n"], 2)
        self.assertAlmostEqual(rows[0]["difference"], 0.1)
