from argparse import Namespace
from unittest import TestCase

from as_one import Game
from as_one.batch import (
    build_batch_config,
    build_summary,
    compatible_result,
    result_is_complete,
    run_game_unit,
)


class CountingPlayer:
    def __init__(self, prefix: str = "word") -> None:
        self.calls = 0
        self.prefix = prefix
        self.call_history: list[dict] = []

    def __call__(self, snapshot: dict) -> str:
        self.calls += 1
        self.call_history.append({
            "usage_present": True,
            "prompt_tokens": 10,
            "cached_tokens": 0,
            "completion_tokens": 1,
            "latency_ms": 1.0,
            "error": None,
        })
        return f"{self.prefix}{self.calls}"


class GameRoundSemanticsTests(TestCase):
    def test_identical_fixed_pair_wins_in_round_one_without_moves(self) -> None:
        game = Game(("hot", "hot"), round_cap=16)

        self.assertTrue(game.matched)
        self.assertEqual(game.matching_word, "hot")
        self.assertEqual(game.total_rounds, 1)
        self.assertEqual(game.played_rounds, 0)

    def test_fixed_pair_uses_one_of_sixteen_rounds(self) -> None:
        game = Game(("dog", "cat"), round_cap=16)

        self.assertFalse(game.matched)
        self.assertEqual(game.total_rounds, 1)
        self.assertEqual(game.snapshot()["total_rounds"], 1)

        for index in range(15):
            game.record_round(f"a{index}", f"b{index}")

        self.assertEqual(game.played_rounds, 15)
        self.assertEqual(game.total_rounds, 16)
        self.assertFalse(game.matched)

    def test_free_choice_first_submission_is_round_one(self) -> None:
        game = Game(None, round_cap=16)

        self.assertEqual(game.total_rounds, 0)
        game.record_round("dog", "cat")

        self.assertEqual(game.played_rounds, 1)
        self.assertEqual(game.total_rounds, 1)

    def test_free_choice_identical_first_words_win_round_one(self) -> None:
        game = Game(None, round_cap=16)

        round_row = game.record_round("dog", "dog")

        self.assertTrue(round_row.matched)
        self.assertTrue(game.matched)
        self.assertEqual(game.matching_word, "dog")
        self.assertEqual(game.total_rounds, 1)

    def test_markdown_uses_source_compatible_round_number(self) -> None:
        game = Game(("dog", "cat"), round_cap=16)
        game.record_round("pet", "pet")

        markdown = game.to_markdown("test")

        self.assertIn(
            'Matched on "pet" in round 2 (1 played round).',
            markdown,
        )


class BatchRoundSemanticsTests(TestCase):
    def test_fixed_pair_cap_is_total_rounds(self) -> None:
        player_a = CountingPlayer("a")
        player_b = CountingPlayer("b")
        result = run_game_unit(
            {
                "gameId": "george",
                "player1_first": "dog",
                "player2_first": "cat",
                "roundCount": 16,
                "status": "lost",
            },
            "run",
            1,
            1,
            {
                "rounds": 2,
                "retries": 1,
                "invalid_retries": 1,
            },
            lambda: (player_a, player_b),
        )

        self.assertEqual(result["status"], "draw")
        self.assertEqual(result["played_rounds"], 1)
        self.assertEqual(result["total_rounds"], 2)
        self.assertEqual(player_a.calls, 1)
        self.assertEqual(player_b.calls, 1)
        self.assertEqual(
            {decision["round"] for decision in result["decisions"]},
            {2},
        )
        self.assertTrue(result_is_complete(result))

    def test_identical_fixed_start_uses_no_model_calls(self) -> None:
        player_a = CountingPlayer()
        player_b = CountingPlayer()
        result = run_game_unit(
            {
                "gameId": "george",
                "player1_first": "hot",
                "player2_first": "hot",
                "roundCount": 1,
                "status": "won",
            },
            "run",
            1,
            1,
            {
                "rounds": 16,
                "retries": 1,
                "invalid_retries": 1,
            },
            lambda: (player_a, player_b),
        )

        self.assertEqual(result["status"], "matched")
        self.assertEqual(result["matched_word"], "hot")
        self.assertEqual(result["played_rounds"], 0)
        self.assertEqual(result["total_rounds"], 1)
        self.assertEqual(player_a.calls, 0)
        self.assertEqual(player_b.calls, 0)
        self.assertTrue(result_is_complete(result))

    def test_config_versions_total_round_semantics(self) -> None:
        args = Namespace(
            workers=1,
            retries=1,
            repetitions=1,
            repetition_limit=None,
            players_config=None,
            player_a_policy="default",
            player_b_policy="default",
            player_a_model=None,
            player_b_model=None,
            model="deepseek-v4.1-flash",
            base_url="https://ollama.com/v1",
            temperature=1.0,
            rounds=16,
            max_tokens=2048,
            reasoning_effort="none",
            invalid_retries=1,
        )

        config = build_batch_config(args)

        self.assertTrue(config["round_cap_includes_starting_pair"])

    def test_legacy_projection_preserves_raw_fields(self) -> None:
        common = {
            "status": "draw",
            "played_rounds": 16,
            "config": {"rounds": 16},
            "usage": {"estimated_cost_usd": 1.25},
        }
        identical = compatible_result({
            **common,
            "starting_pair": ["hot", "hot"],
            "played_rounds": 0,
        })
        matched_at_fifteen = compatible_result({
            **common,
            "starting_pair": ["dog", "cat"],
            "status": "matched",
            "played_rounds": 15,
        })
        matched_too_late = compatible_result({
            **common,
            "starting_pair": ["dog", "cat"],
            "status": "matched",
            "played_rounds": 16,
        })

        self.assertEqual(identical["compatible_status"], "matched")
        self.assertEqual(identical["compatible_total_rounds"], 1)
        self.assertEqual(identical["status"], "draw")
        self.assertEqual(
            matched_at_fifteen["compatible_status"], "matched",
        )
        self.assertEqual(
            matched_at_fifteen["compatible_total_rounds"], 16,
        )
        self.assertEqual(
            matched_too_late["compatible_status"], "draw",
        )
        self.assertEqual(
            matched_too_late["compatible_total_rounds"], 16,
        )
        self.assertEqual(matched_too_late["played_rounds"], 16)
        self.assertEqual(
            matched_too_late["usage"]["estimated_cost_usd"], 1.25,
        )

    def test_legacy_summary_uses_projection(self) -> None:
        legacy = {
            "schema_version": 1,
            "selection_rank": 1,
            "game_id": "george",
            "starting_pair": ["dog", "cat"],
            "status": "matched",
            "played_rounds": 16,
            "usage": {},
            "config": {"rounds": 16},
        }

        summary = build_summary("legacy", [legacy])

        self.assertEqual(summary["matches"], 0)
        self.assertEqual(summary["draws"], 1)
        self.assertEqual(summary["rounds_mean"], 16)
