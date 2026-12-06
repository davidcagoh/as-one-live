import json
import tempfile
from argparse import Namespace
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch

from as_one.batch import (
    FREE_CHOICE_SLOTS,
    build_batch_config,
    build_game_units,
    build_parser,
    build_run_id,
    build_summary,
    free_choice_dataset,
    free_choice_games,
    per_game_row,
    prepare_stage,
    result_is_complete,
    run_game_unit,
)


class FixedWordPlayer:
    def __init__(self, word: str) -> None:
        self.word = word
        self.call_history: list[dict] = []

    def __call__(self, snapshot: dict) -> str:
        self.call_history.append({
            "usage_present": True,
            "prompt_tokens": 10,
            "cached_tokens": 0,
            "completion_tokens": 1,
            "latency_ms": 1.0,
            "error": None,
        })
        return self.word


def build_args(free_choice: bool) -> Namespace:
    return Namespace(
        workers=1,
        retries=1,
        repetitions=3,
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
        free_choice=free_choice,
    )


class FreeChoiceUnitTests(TestCase):
    def test_first_submission_is_played_and_source_round_one(self) -> None:
        result = run_game_unit(
            {"gameId": "free-0001", "initialization": "free_choice"},
            "run",
            1,
            1,
            {
                "rounds": 16,
                "retries": 1,
                "invalid_retries": 1,
            },
            lambda: (
                FixedWordPlayer("dog"),
                FixedWordPlayer("dog"),
            ),
        )

        self.assertEqual(result["initialization"], "free_choice")
        self.assertIsNone(result["starting_pair_original"])
        self.assertEqual(result["starting_pair"], [])
        self.assertEqual(result["initial_words"], ["dog", "dog"])
        self.assertEqual(result["played_rounds"], 1)
        self.assertEqual(result["total_rounds"], 1)
        self.assertEqual(result["rounds"][0]["round"], 1)
        self.assertEqual(
            {decision["round"] for decision in result["decisions"]},
            {1},
        )
        self.assertTrue(result_is_complete(result))
        self.assertEqual(
            build_summary("run", [result])["initialization"],
            "free_choice",
        )
        self.assertEqual(
            per_game_row(result)["initial_words"], "dog|dog",
        )

    def test_87_slots_are_stable_and_independently_checkpointed(self) -> None:
        games = free_choice_games()

        self.assertEqual(len(games), FREE_CHOICE_SLOTS)
        self.assertEqual(games[0]["gameId"], "free-0001")
        self.assertEqual(games[-1]["gameId"], "free-0087")
        units = build_game_units(games[:2], 3, Path("r"))
        self.assertEqual(
            [path.name for _, _, _, path in units[:3]],
            [
                "001-r01-free-0001.json",
                "001-r02-free-0001.json",
                "001-r03-free-0001.json",
            ],
        )

    def test_free_choice_dataset_is_frozen(self) -> None:
        first = free_choice_dataset()
        second = free_choice_dataset()

        self.assertEqual(first, second)
        self.assertEqual(first["kind"], "generated_free_choice")
        self.assertEqual(first["count"], 87)
        self.assertEqual(first["generator"], "free_choice_slots_v1")
        self.assertEqual(len(first["sha256"]), 64)

    def test_free_and_fixed_configs_have_distinct_identity(self) -> None:
        fixed = build_batch_config(build_args(False))
        free = build_batch_config(build_args(True))

        self.assertEqual(fixed["initialization"], "fixed_start")
        self.assertEqual(free["initialization"], "free_choice")
        self.assertNotEqual(
            build_run_id("a" * 64, fixed),
            build_run_id("a" * 64, free),
        )

    def test_free_choice_cli_mode_is_exclusive_with_pairs_file(self) -> None:
        parser = build_parser()

        args = parser.parse_args(["run", "--free-choice"])
        self.assertTrue(args.free_choice)
        with self.assertRaises(SystemExit):
            parser.parse_args([
                "run", "--free-choice", "--pairs-file", "pairs.json",
            ])

    def test_free_choice_stage_writes_frozen_manifest(self) -> None:
        parser = build_parser()
        with tempfile.TemporaryDirectory() as directory:
            args = parser.parse_args([
                "run",
                "--free-choice",
                "--limit", "7",
                "--run-id", "free-test",
                "--results-root", directory,
            ])
            with patch(
                "as_one.batch.resolve_player_api_keys",
                return_value={"A": "test", "B": "test"},
            ):
                context = prepare_stage(args)

            manifest = json.loads(
                (context.results_dir.parent / "manifest.json").read_text()
            )
            self.assertEqual(len(context.pending_jobs), 7)
            self.assertEqual(manifest["initialization"], "free_choice")
            self.assertEqual(manifest["dataset"]["count"], 87)
            self.assertEqual(
                manifest["dataset"]["generator"], "free_choice_slots_v1",
            )
            self.assertEqual(
                manifest["ranked_game_ids"][:7],
                [f"free-{slot:04d}" for slot in range(1, 8)],
            )
            self.assertEqual(
                manifest["round_semantics"],
                {
                    "cap": 16,
                    "includes_starting_pair": True,
                    "free_choice_first_round": 1,
                },
            )

            rank, repetition, game, first_path = context.pending_jobs[0]
            result = run_game_unit(
                game,
                context.run_id,
                rank,
                repetition,
                context.config,
                lambda: (
                    FixedWordPlayer("dog"),
                    FixedWordPlayer("dog"),
                ),
            )
            first_path.write_text(json.dumps(result), encoding="utf-8")
            with patch(
                "as_one.batch.resolve_player_api_keys",
                return_value={"A": "test", "B": "test"},
            ):
                resumed = prepare_stage(args)
            self.assertEqual(len(resumed.pending_jobs), 6)
