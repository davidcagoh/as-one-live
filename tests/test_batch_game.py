import io
import json
import os
import tempfile
from argparse import Namespace
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch

from as_one.batch import (
    DEFAULT_DATASET,
    build_batch_config,
    build_game_units,
    build_run_id,
    build_summary,
    estimate_cost,
    load_dataset,
    load_players_config,
    per_game_row,
    rank_games,
    resolve_player_api_keys,
    result_is_complete,
    run_game_unit,
    summarize_calls,
    write_report_files,
)
from as_one.players import LLMPlayer, build_user_message
from as_one.trace import (
    decision_record,
    runtime_compute,
    summarize_decisions,
    token_compute,
    unpriced_cost,
)


class CostTests(TestCase):
    def test_uses_separate_cached_and_output_prices(self) -> None:
        self.assertAlmostEqual(estimate_cost(1_000_000, 0, 0), 0.30)
        self.assertAlmostEqual(estimate_cost(1_000_000, 1_000_000, 0), 0.006)
        self.assertAlmostEqual(estimate_cost(0, 0, 1_000_000), 1.20)
        self.assertAlmostEqual(estimate_cost(1_000_000, 500_000, 1_000_000), 1.353)


class TokenSummaryTests(TestCase):
    def test_reasoning_tokens_are_reported_without_double_counting(self) -> None:
        usage = summarize_calls([{
            "prompt_tokens": 10,
            "cached_tokens": 2,
            "completion_tokens": 7,
            "reasoning_tokens": 5,
            "latency_ms": 1.0,
            "usage_present": True,
        }])

        self.assertEqual(usage["reasoning_tokens"], 5)
        self.assertEqual(usage["total_tokens"], 17)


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
            "reasoning_tokens": 2,
            "latency_ms": 5.0,
            "error": None,
        })
        return self.word


class GameUnitTests(TestCase):
    def test_report_csv_uses_unix_line_endings(self) -> None:
        game_data = {
            "gameId": "test-game",
            "player1_first": "Dog",
            "player2_first": "Cat",
            "roundCount": 1,
            "status": "won",
        }
        config = {"rounds": 16, "retries": 3, "invalid_retries": 3}
        result = run_game_unit(
            game_data,
            "test-run",
            1,
            1,
            config,
            lambda: (FakePlayer("pet"), FakePlayer("pet")),
        )
        with tempfile.TemporaryDirectory() as temp_dir:
            run_dir = Path(temp_dir)
            write_report_files(
                run_dir, build_summary("test-run", [result]), [result],
            )
            self.assertNotIn(b"\r\n", (run_dir / "per_game.csv").read_bytes())
            self.assertIn(
                "| Reasoning tokens | 4 |",
                (run_dir / "report.md").read_text(encoding="utf-8"),
            )
            self.assertIn(
                "| Match rate within 16 rounds | 100.0% | 100.0% |",
                (run_dir / "report.md").read_text(encoding="utf-8"),
            )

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
            1,
            config,
            lambda: (FakePlayer("pet"), FakePlayer("pet")),
        )
        self.assertEqual(result["starting_pair"], ["dog", "cat"])
        self.assertEqual(result["status"], "matched")
        self.assertEqual(result["played_rounds"], 1)
        self.assertEqual(result["usage"]["calls"], 2)
        self.assertEqual(result["usage"]["total_tokens"], 240)
        self.assertEqual(result["schema_version"], 2)
        self.assertEqual(len(result["decisions"]), 2)
        self.assertEqual(
            result["decisions"][0]["compute"]["kind"],
            "tokens",
        )
        self.assertTrue(result_is_complete(result))
        summary = build_summary("test-run", [result])
        self.assertEqual(summary["matches"], 1)
        self.assertEqual(summary["usage"]["prompt_tokens"], 200)
        self.assertEqual(summary["per_player"]["A"]["prompt_tokens"], 100)
        self.assertEqual(summary["per_player"]["B"]["prompt_tokens"], 100)
        self.assertEqual(
            summary["decision_compute"]["tokens"]["total_tokens"],
            240,
        )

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
            2,
            config,
            lambda: (SequencePlayer(["dog", "pet"]), FakePlayer("pet")),
        )
        self.assertEqual(result["status"], "matched")
        self.assertEqual(result["repetition"], 2)
        self.assertEqual(result["usage"]["calls"], 3)
        self.assertEqual(result["calls"][0]["validation_error"], "already used")
        self.assertEqual(len(result["decisions"]), 3)
        self.assertEqual(
            result["decisions"][0]["validity"]["status"],
            "invalid",
        )
        self.assertEqual(
            result["decisions"][1]["validity"]["status"],
            "valid",
        )

    def test_mixed_token_and_runtime_players_keep_compute_separate(self) -> None:
        class RuntimePlayer:
            def __init__(self) -> None:
                self.decision_history: list[dict] = []

            def __call__(self, snapshot: dict) -> str:
                self.decision_history.append(decision_record(
                    player="B",
                    round_number=1,
                    policy="centroid",
                    model=None,
                    transport_attempt=1,
                    invalid_attempt=None,
                    raw_action="pet",
                    word="pet",
                    candidates=None,
                    latency_ms=2.0,
                    compute=runtime_compute(2.0, device="cpu"),
                    cost=unpriced_cost("local_runtime"),
                ))
                return "pet"

        game_data = {
            "gameId": "mixed-game",
            "player1_first": "dog",
            "player2_first": "cat",
            "roundCount": 1,
            "status": "won",
        }
        result = run_game_unit(
            game_data,
            "test-run",
            1,
            1,
            {"rounds": 16, "retries": 3, "invalid_retries": 3},
            lambda: (FakePlayer("pet"), RuntimePlayer()),
        )

        self.assertTrue(result_is_complete(result))
        self.assertEqual(result["decisions"][0]["compute"]["kind"], "tokens")
        self.assertEqual(result["decisions"][1]["compute"]["kind"], "runtime")
        self.assertNotIn("prompt_tokens", result["decisions"][1]["compute"])
        self.assertEqual(result["decision_compute"]["tokens"]["total_tokens"], 120)
        self.assertEqual(result["decision_compute"]["runtime"]["runtime_ms"], 2.0)
        self.assertEqual(result["decision_compute"]["unpriced_attempts"], 1)

    def test_traced_transport_error_is_preserved_on_retry(self) -> None:
        class FlakyRuntimePlayer:
            def __init__(self) -> None:
                self.calls = 0
                self.decision_history: list[dict] = []

            def __call__(self, snapshot: dict) -> str:
                self.calls += 1
                self.decision_history.append(decision_record(
                    player="B",
                    round_number=1,
                    policy="centroid",
                    model=None,
                    transport_attempt=1,
                    invalid_attempt=None,
                    raw_action="pet",
                    word="pet",
                    candidates=None,
                    latency_ms=1.0,
                    compute=runtime_compute(1.0, device="cpu"),
                    cost=unpriced_cost("local_runtime"),
                ))
                if self.calls == 1:
                    raise RuntimeError("temporary failure")
                return "pet"

        result = run_game_unit(
            {
                "gameId": "retry-trace-game",
                "player1_first": "dog",
                "player2_first": "cat",
                "roundCount": 1,
                "status": "won",
            },
            "test-run",
            1,
            1,
            {"rounds": 16, "retries": 2, "invalid_retries": 3},
            lambda: (FakePlayer("pet"), FlakyRuntimePlayer()),
        )

        failed = result["decisions"][1]
        self.assertEqual(failed["error"], "RuntimeError: temporary failure")
        self.assertEqual(failed["validity"]["status"], "not_evaluated")
        self.assertEqual(result["decision_compute"]["errors"], 1)
        self.assertEqual(result["status"], "matched")

    def test_malformed_trace_returns_error_checkpoint(self) -> None:
        class MalformedPlayer:
            def __init__(self) -> None:
                self.decision_history: list[dict] = []

            def __call__(self, snapshot: dict) -> str:
                self.decision_history.append({
                    "player": "B",
                    "round": 1,
                    "transport_attempt": 1,
                    "compute": None,
                })
                return "pet"

        result = run_game_unit(
            {
                "gameId": "bad-trace-game",
                "player1_first": "dog",
                "player2_first": "cat",
                "roundCount": 1,
                "status": "won",
            },
            "test-run",
            1,
            1,
            {"rounds": 16, "retries": 1, "invalid_retries": 3},
            lambda: (FakePlayer("pet"), MalformedPlayer()),
        )

        self.assertEqual(result["status"], "error")
        self.assertTrue(result["decision_compute"]["invalid"])
        self.assertFalse(result_is_complete(result))


class RepetitionTests(TestCase):
    def test_expands_each_pair_into_checkpointed_repetitions(self) -> None:
        units = build_game_units(
            [{"gameId": "game-1"}, {"gameId": "game-2"}],
            2,
            Path("results"),
        )
        self.assertEqual(
            [(rank, repetition) for rank, repetition, _, _ in units],
            [(1, 1), (1, 2), (2, 1), (2, 2)],
        )
        self.assertEqual(
            units[1][3].name, "001-r02-game-1.json",
        )
        limited = build_game_units(
            [{"gameId": "game-1"}], 3, Path("results"), 1,
        )
        self.assertEqual(len(limited), 1)

    def test_config_hashes_role_prompts_and_repetitions(self) -> None:
        args = Namespace(
            workers=1,
            retries=3,
            repetitions=3,
            repetition_limit=None,
            player_a_policy="mirror",
            player_b_policy="bridge",
            player_a_model=None,
            player_b_model=None,
            model="deepseek-v4.1-flash",
            base_url="https://ollama.com/v1",
            temperature=1.0,
            rounds=16,
            max_tokens=2048,
            reasoning_effort="none",
            invalid_retries=3,
        )
        config = build_batch_config(args)
        self.assertEqual(config["repetitions"], 3)
        self.assertEqual(config["player_a"]["policy"], "mirror")
        self.assertEqual(config["player_b"]["policy"], "bridge")
        self.assertEqual(
            set(config["role_prompt_sha256"]), {"mirror", "bridge"},
        )

    def test_loads_mixed_provider_player_panel(self) -> None:
        panel = {
            "player_a": {
                "provider": "openai",
                "base_url": "https://api.openai.com/v1",
                "api_key_env": "OPENAI_API_KEY",
                "model": "gpt-6.2-sol",
                "policy": "default",
                "decoding": {
                    "reasoning_effort": "low",
                    "max_completion_tokens": 2048,
                    "store": False,
                },
                "pricing": {
                    "id": "openai-test",
                    "input_per_million": 2.0,
                    "cached_input_per_million": 0.1,
                    "output_per_million": 10.0,
                },
            },
            "player_b": {
                "provider": "ollama",
                "base_url": "https://ollama.com/v1",
                "api_key_env": "OLLAMA_API_KEY",
                "model": "deepseek-v4.1-flash",
                "policy": "default",
                "decoding": {
                    "temperature": 1.0,
                    "reasoning_effort": "none",
                    "max_tokens": 2048,
                },
                "pricing": {
                    "id": "ollama-test",
                    "input_per_million": 0.3,
                    "cached_input_per_million": 0.006,
                    "output_per_million": 1.2,
                },
            },
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "players.json"
            path.write_text(json.dumps(panel), encoding="utf-8")
            loaded = load_players_config(path)
        self.assertEqual(loaded["player_a"]["model"], "gpt-6.2-sol")
        self.assertEqual(loaded["player_b"]["provider"], "ollama")
        self.assertNotIn("api_key", loaded["player_a"])

    def test_mixed_panel_changes_run_identity_without_secrets(self) -> None:
        args = Namespace(
            workers=1,
            retries=3,
            repetitions=3,
            repetition_limit=None,
            players_config=(
                "experiments/cazalets-2025/model-replications/"
                "gpt-6.2-sol-vs-deepseek-v4.1-flash/"
                "players-gpt-deepseek.json"
            ),
            api_key=None,
            rounds=16,
            invalid_retries=3,
        )
        config = build_batch_config(args)
        run_id = build_run_id("a" * 64, config)

        self.assertEqual(config["player_a"]["model"], "gpt-6.2-sol")
        self.assertEqual(config["player_b"]["model"], "deepseek-v4.1-flash")
        self.assertEqual(
            config["player_a"]["pricing"]["id"],
            "openai-gpt-6.2-sol-standard-2026-12-06",
        )
        self.assertIn("gpt-6-2-sol-vs-deepseek-v4-1-flash", run_id)
        self.assertNotIn("secret", json.dumps(config).lower())

    def test_nested_credentials_and_invalid_prices_are_rejected(self) -> None:
        base = {
            "provider": "openai",
            "base_url": "https://api.openai.com/v1",
            "api_key_env": "OPENAI_API_KEY",
            "model": "gpt-6.2-sol",
            "policy": "default",
            "decoding": {
                "reasoning_effort": "low",
                "max_completion_tokens": 2048,
            },
            "pricing": {
                "id": "test",
                "input_per_million": 2.0,
                "cached_input_per_million": 0.1,
                "output_per_million": 10.0,
            },
        }
        secret = {
            **base,
            "decoding": {
                **base["decoding"],
                "api_key": "must-not-appear",
            },
        }
        negative = {
            **base,
            "pricing": {
                **base["pricing"],
                "output_per_million": -1,
            },
        }
        with tempfile.TemporaryDirectory() as directory:
            directory_path = Path(directory)
            for name, player_a in (("secret", secret), ("negative", negative)):
                path = directory_path / f"{name}.json"
                path.write_text(json.dumps({
                    "player_a": player_a,
                    "player_b": base,
                }), encoding="utf-8")
                with self.subTest(name=name), self.assertRaises(ValueError):
                    load_players_config(path)

    def test_legacy_openai_key_routes_to_openai_seat(self) -> None:
        args = Namespace(
            workers=1,
            retries=3,
            repetitions=1,
            repetition_limit=None,
            players_config=None,
            player_a_policy="default",
            player_b_policy="default",
            player_a_model=None,
            player_b_model=None,
            model="gpt-6.2-sol",
            base_url="https://api.openai.com/v1",
            temperature=1.0,
            rounds=16,
            max_tokens=2048,
            reasoning_effort="low",
            invalid_retries=3,
        )
        config = build_batch_config(args)
        with patch.dict(
            os.environ,
            {"OPENAI_API_KEY": "openai-test", "OLLAMA_API_KEY": "ollama-test"},
            clear=True,
        ):
            keys = resolve_player_api_keys(config, None)
        self.assertEqual(config["player_a"]["provider"], "openai")
        self.assertEqual(config["player_a"]["api_key_env"], "OPENAI_API_KEY")
        self.assertEqual(keys, {"A": "openai-test", "B": "openai-test"})

    def test_legacy_deepseek_accepts_openai_key_fallback(self) -> None:
        args = Namespace(
            workers=1,
            retries=3,
            repetitions=1,
            repetition_limit=None,
            players_config=None,
            player_a_policy="default",
            player_b_policy="default",
            player_a_model=None,
            player_b_model=None,
            model="deepseek-v4.1-flash",
            base_url="https://api.deepseek.com/v1",
            temperature=1.0,
            rounds=16,
            max_tokens=2048,
            reasoning_effort="none",
            invalid_retries=3,
        )
        config = build_batch_config(args)
        with patch.dict(
            os.environ,
            {"OPENAI_API_KEY": "openai-test"},
            clear=True,
        ):
            keys = resolve_player_api_keys(config, None)
        self.assertEqual(config["player_a"]["api_key_env"], "DEEPSEEK_API_KEY")
        self.assertEqual(
            config["player_a"]["api_key_env_fallbacks"],
            ["OPENAI_API_KEY"],
        )
        self.assertEqual(keys, {"A": "openai-test", "B": "openai-test"})


class PromptTests(TestCase):
    def test_retry_hint_is_added(self) -> None:
        message = build_user_message({
            "words_in_play": ("dog", "cat"),
            "used": ["dog", "cat"],
            "retry_hint": "Choose a different new word.",
        })
        self.assertTrue(message.endswith("Choose a different new word."))

    def test_role_prompts_expose_own_and_partner_words(self) -> None:
        snapshot = {
            "words_in_play": ("dog", "cat"),
            "used": ["dog", "cat"],
        }
        mirror = build_user_message(
            snapshot, role="A", policy="mirror",
        )
        bridge = build_user_message(
            snapshot, role="B", policy="bridge",
        )
        self.assertIn('Your current word is "dog"', mirror)
        self.assertIn('partner\'s current word is "cat"', mirror)
        self.assertIn('Your current word is "cat"', bridge)
        self.assertIn('partner\'s current word is "dog"', bridge)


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
        self.assertTrue(call["usage_complete"])

    def test_gpt_62_payload_omits_unsupported_parameters(self) -> None:
        body = {
            "choices": [{
                "message": {"content": "pet"},
                "finish_reason": "stop",
            }],
            "usage": {
                "prompt_tokens": 10,
                "completion_tokens": 4,
            },
        }
        response = io.BytesIO(json.dumps(body).encode())
        response.__enter__ = lambda self: self
        response.__exit__ = lambda self, *args: None
        player = LLMPlayer(
            "https://api.openai.com/v1",
            "secret",
            "gpt-6.2-sol",
            temperature=None,
            max_tokens=2048,
            max_tokens_parameter="max_completion_tokens",
            reasoning_effort="low",
            store=False,
        )
        captured = {}

        def open_request(request, timeout):
            captured.update(json.loads(request.data))
            return response

        with patch(
            "as_one.players.llm.urllib.request.urlopen",
            side_effect=open_request,
        ):
            player({
                "words_in_play": ("dog", "cat"),
                "used": ["dog", "cat"],
            })

        self.assertNotIn("temperature", captured)
        self.assertNotIn("max_tokens", captured)
        self.assertEqual(captured["max_completion_tokens"], 2048)
        self.assertEqual(captured["reasoning_effort"], "low")
        self.assertFalse(captured["store"])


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
        self.assertFalse(result_is_complete({
            "schema_version": 2,
            "status": "draw",
            "decisions": [],
        }))
        trace = decision_record(
            player="A",
            round_number=1,
            policy="default",
            model=None,
            transport_attempt=1,
            invalid_attempt=1,
            raw_action="pet",
            word="pet",
            candidates=None,
            latency_ms=1.0,
            compute=token_compute(1, 0, 1),
            cost=unpriced_cost("test"),
        )
        trace["validity"] = {"status": "valid", "reasons": []}
        second_trace = {**trace, "player": "B"}
        decision_compute = summarize_decisions([trace, second_trace])
        self.assertTrue(result_is_complete({
            "schema_version": 2,
            "decision_trace_schema_version": 1,
            "status": "matched",
            "played_rounds": 1,
            "decision_compute": decision_compute,
            "decisions": [trace, second_trace],
        }))
        self.assertFalse(result_is_complete({
            "schema_version": 2,
            "decision_trace_schema_version": 1,
            "status": "matched",
            "played_rounds": 1,
            "decision_compute": decision_compute,
            "decisions": [trace],
        }))
        self.assertFalse(result_is_complete({
            "schema_version": 2,
            "decision_trace_schema_version": 1,
            "status": "matched",
            "played_rounds": 1,
            "decision_compute": {},
            "decisions": [trace, second_trace],
        }))

    def test_old_result_config_remains_reportable(self) -> None:
        row = per_game_row({
            "selection_rank": 1,
            "game_id": "game-1",
            "starting_pair": ["dog", "cat"],
            "status": "matched",
            "played_rounds": 1,
            "usage": {},
            "config": {"model": "old-model", "system_prompt_variant": "identical"},
        })
        self.assertEqual(row["player_a_model"], "old-model")
        self.assertEqual(row["repetition"], 1)
