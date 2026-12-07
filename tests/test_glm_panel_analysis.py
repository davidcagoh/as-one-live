from unittest import TestCase

from as_one.analysis.glm_panel import (
    first_word_distribution,
    summarize_results,
)


def result(
    status: str,
    total_rounds: int,
    *,
    game_id: str = "game",
    initial_words: list[str] | None = None,
    cost: float = 0.0,
) -> dict:
    return {
        "game_id": game_id,
        "status": status,
        "total_rounds": total_rounds,
        "played_rounds": max(total_rounds - 1, 0),
        "starting_pair": [],
        "initial_words": initial_words,
        "config": {"round_cap_includes_starting_pair": True},
        "calls": [{
            "player": "A",
            "prompt_tokens": 10,
            "cached_tokens": 0,
            "completion_tokens": 2,
            "reasoning_tokens": 0,
            "latency_ms": 100,
            "estimated_cost_usd": cost,
        }] if cost else [],
    }


class GLMPanelAnalysisTests(TestCase):
    def test_outcomes_censor_errors_and_report_complete_case(self) -> None:
        summary = summarize_results([
            result("matched", 1, game_id="a", cost=0.01),
            result("draw", 16, game_id="b", cost=0.02),
            result("error", 4, game_id="c", cost=0.03),
        ])

        self.assertEqual(summary["units"], 3)
        self.assertEqual(summary["errors"], 1)
        self.assertEqual(summary["matches_within_16"], 1)
        self.assertAlmostEqual(summary["match_rate"], 1 / 3)
        self.assertAlmostEqual(summary["capped_mean_rounds"], 11)
        self.assertEqual(summary["capped_median_rounds"], 16)
        self.assertEqual(summary["round_1_matches"], 1)
        self.assertEqual(summary["complete_case"]["units"], 2)
        self.assertAlmostEqual(summary["complete_case"]["match_rate"], 0.5)
        self.assertAlmostEqual(
            summary["usage"]["estimated_cost_usd"], 0.06,
        )

    def test_first_words_are_normalized_and_counted_by_seat(self) -> None:
        distribution = first_word_distribution([
            result("matched", 2, initial_words=["Apple", "water"]),
            result("matched", 2, initial_words=["apple", "stone"]),
            result("draw", 16, initial_words=["ocean", "Apple"]),
        ])

        self.assertEqual(distribution["openings"], 6)
        self.assertEqual(distribution["distinct_words"], 4)
        self.assertEqual(distribution["distinct_opening_pairs"], 3)
        self.assertEqual(distribution["top_words"][0], {
            "word": "apple",
            "count": 3,
        })
        self.assertEqual(
            distribution["top_seat_a_words"][0],
            {"word": "apple", "count": 2},
        )
        self.assertEqual(
            distribution["top_seat_b_words"][0],
            {"word": "apple", "count": 1},
        )

    def test_allowed_ids_filter_fixed_start_units(self) -> None:
        summary = summarize_results([
            result("matched", 2, game_id="keep"),
            result("draw", 16, game_id="exclude"),
        ], {"keep"})

        self.assertEqual(summary["units"], 1)
        self.assertEqual(summary["matches_within_16"], 1)
        self.assertAlmostEqual(summary["match_rate"], 1.0)
