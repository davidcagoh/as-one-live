import io
import json
from unittest import TestCase
from unittest.mock import patch

from as_one.batch import (
    DEFAULT_DATASET,
    build_summary,
    estimate_cost,
    load_dataset,
    rank_games,
    result_is_complete,
    run_game_unit,
)
from as_one.players import LLMPlayer, build_user_message


class CostTests(TestCase):
    def test_uses_separate_cached_and_output_prices(self) -> None:
        self.assertAlmostEqual(estimate_cost(1_000_000, 0, 0), 0.30)
        self.assertAlmostEqual(estimate_cost(1_000_000, 1_000_000, 0), 0.006)
        self.assertAlmostEqual(estimate_cost(0, 0, 1_000_000), 1.20)
        self.assertAlmostEqual(estimate_cost(1_000_000, 500_000, 1_000_000), 1.353)


class DatasetTests(TestCase):
    def test_rank_order_is_stable_and_preserves_every_game(self) -> None:
        _, games = load_dataset(DEFAULT_DATASET)
        first = rank_games(games)
        second = rank_games(list(reversed(games)))
        self.assertEqual(len(first), 87)
        self.assertEqual(
            [game["gameId"] for game in first],
            [game["gameId"] for game in second],
        )


class FakePlayer:
    def __init__(self, word: str) -> None:
        self.word = word
        self.call_history: list[dict] = []

    def __call__(self, snapshot: dict) -> str:
        self.call_history.append({
            "usage_present": True,
            "prompt_tokens": 100,
            "cached_tokens": 10,
            "completion_tokens": 20,
            "latency_ms": 5.0,
            "error": None,
        })
        return self.word


class GameUnitTests(TestCase):
    def test_tracks_match_and_token_usage(self) -> None:
        game_data = {
            "gameId": "test-game",
            "player1_first": "Dog",
            "player2_first": "Cat",
            "roundCount": 2,
            "status": "won",
        }
        config = {"rounds": 16, "retries": 3, "invalid_retries": 3}
        result = run_game_unit(
            game_data,
            "test-run",
            1,
            config,
            lambda: (FakePlayer("pet"), FakePlayer("pet")),
        )
        self.assertEqual(result["starting_pair"], ["dog", "cat"])
        self.assertEqual(result["status"], "matched")
        self.assertEqual(result["played_rounds"], 1)
        self.assertEqual(result["usage"]["calls"], 2)
        self.assertEqual(result["usage"]["total_tokens"], 240)
        self.assertTrue(result_is_complete(result))
        summary = build_summary("test-run", [result])
        self.assertEqual(summary["matches"], 1)
        self.assertEqual(summary["usage"]["prompt_tokens"], 200)
        self.assertEqual(summary["per_player"]["A"]["prompt_tokens"], 100)
        self.assertEqual(summary["per_player"]["B"]["prompt_tokens"], 100)

    def test_invalid_word_is_retried_with_feedback(self) -> None:
        class SequencePlayer(FakePlayer):
            def __init__(self, words: list[str]) -> None:
                super().__init__("")
                self.words = iter(words)

            def __call__(self, snapshot: dict) -> str:
                self.word = next(self.words)
                return super().__call__(snapshot)

        game_data = {
            "gameId": "retry-game",
            "player1_first": "dog",
            "player2_first": "cat",
            "roundCount": 1,
            "status": "won",
        }
        config = {"rounds": 16, "retries": 3, "invalid_retries": 3}
        result = run_game_unit(
            game_data,
            "test-run",
            1,
            config,
            lambda: (SequencePlayer(["dog", "pet"]), FakePlayer("pet")),
        )
        self.assertEqual(result["status"], "matched")
        self.assertEqual(result["usage"]["calls"], 3)
        self.assertEqual(result["calls"][0]["validation_error"], "already used")


class PromptTests(TestCase):
    def test_retry_hint_is_added(self) -> None:
        message = build_user_message({
            "words_in_play": ("dog", "cat"),
            "used": ["dog", "cat"],
            "retry_hint": "Choose a different new word.",
        })
        self.assertTrue(message.endswith("Choose a different new word."))


class LLMUsageTests(TestCase):
    def test_successful_response_records_usage(self) -> None:
        body = {
            "choices": [{
                "message": {"content": "pet"},
                "finish_reason": "stop",
            }],
            "usage": {
                "prompt_tokens": 12,
                "completion_tokens": 3,
                "prompt_tokens_details": {"cached_tokens": 2},
            },
        }
        response = io.BytesIO(json.dumps(body).encode())
        response.__enter__ = lambda self: self
        response.__exit__ = lambda self, *args: None
        player = LLMPlayer("https://example.test/v1", "secret", "test-model")
        with patch(
            "as_one.players.llm.urllib.request.urlopen",
            return_value=response,
        ):
            self.assertEqual(player({
                "words_in_play": ("dog", "cat"),
                "used": ["dog", "cat"],
            }), "pet")
        call = player.call_history[0]
        self.assertEqual(call["prompt_tokens"], 12)
        self.assertEqual(call["completion_tokens"], 3)
        self.assertEqual(call["cached_tokens"], 2)
        self.assertTrue(call["usage_present"])


class ReportTests(TestCase):
    def test_error_results_are_not_resume_complete(self) -> None:
        self.assertFalse(result_is_complete({
            "schema_version": 1,
            "status": "error",
            "usage": {},
        }))
        self.assertTrue(result_is_complete({
            "schema_version": 1,
            "status": "draw",
            "usage": {},
        }))
