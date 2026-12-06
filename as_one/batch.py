#!/usr/bin/env python3
"""Run and report fixed-start or free-choice As One experiments."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import os
import statistics
import tempfile
import time
import urllib.error
from collections import Counter
from collections.abc import Callable
from concurrent.futures import FIRST_COMPLETED, Future, ThreadPoolExecutor, wait
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Protocol, cast

from as_one import DEFAULT_RULES, Game, is_valid_word
from as_one.config import (
    DEFAULT_BASE_URL,
    DEFAULT_MODEL,
    load_env_file,
)
from as_one.players import DEFAULT_MAX_TOKENS, LLMPlayer
from as_one.players.prompts import ROLE_PROMPTS
from as_one.trace import (
    DECISION_TRACE_SCHEMA_VERSION,
    decision_from_call,
    decision_record,
    summarize_decisions,
    unavailable_compute,
    unpriced_cost,
    validate_decision_trace,
)

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATASET = (
    ROOT / "experiments/cazalets-2025/human-baseline/data/"
    "human-first-word-pairs.json"
)
DEFAULT_RESULTS_ROOT = (
    ROOT / "experiments/cazalets-2025/model-replications/"
    "deepseek-v4.1-flash-r16-t1-reasoning-none/runs"
)
FREE_CHOICE_SLOTS = 87
FREE_CHOICE_GENERATOR = "free_choice_slots_v1"
INPUT_PRICE_PER_M = 0.30
CACHED_PRICE_PER_M = 0.006
OUTPUT_PRICE_PER_M = 1.20
PRICING_ID = "ollama-cloud-list-2026-12-05"
PRICING_NOTE = (
    "Cost uses Ollama Cloud list prices: "
    f"${INPUT_PRICE_PER_M:.3f}/M input, "
    f"${CACHED_PRICE_PER_M:.3f}/M cached input, "
    f"${OUTPUT_PRICE_PER_M:.2f}/M output."
)
RETRYABLE_ERRORS = (
    RuntimeError,
    urllib.error.URLError,
    TimeoutError,
    KeyError,
    IndexError,
    ValueError,
)


class TrackingPlayer(Protocol):
    def __call__(self, snapshot: dict) -> str | None: ...


PlayerFactory = Callable[[], tuple[TrackingPlayer, TrackingPlayer]]


def utc_now() -> str:
    return datetime.now(UTC).isoformat()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def free_choice_games(count: int = FREE_CHOICE_SLOTS) -> list[dict]:
    if count < 1:
        raise ValueError("free-choice slot count must be positive")
    return [
        {
            "gameId": f"free-{slot:04d}",
            "initialization": "free_choice",
        }
        for slot in range(1, count + 1)
    ]


def free_choice_dataset(count: int = FREE_CHOICE_SLOTS) -> dict:
    games = free_choice_games(count)
    encoded = json.dumps(games, sort_keys=True).encode()
    return {
        "kind": "generated_free_choice",
        "sha256": sha256_bytes(encoded),
        "count": count,
        "generator": FREE_CHOICE_GENERATOR,
    }


def load_dataset(path: Path) -> tuple[dict, list[dict]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    pairs = data.get("pairs") if isinstance(data, dict) else None
    if not isinstance(pairs, list) or not pairs:
        raise ValueError(f"{path} does not contain a non-empty pairs list")
    required = {"gameId", "player1_first", "player2_first", "roundCount"}
    for game in pairs:
        if not required.issubset(game):
            missing = sorted(required - set(game))
            raise ValueError(f"Dataset game missing {missing}: {game}")
    return data, pairs


def rank_games(games: list[dict]) -> list[dict]:
    return sorted(
        games,
        key=lambda game: hashlib.sha256(game["gameId"].encode()).hexdigest(),
    )


def normalized_pair(game: dict) -> tuple[str, str]:
    return (
        game["player1_first"].strip().lower(),
        game["player2_first"].strip().lower(),
    )


def estimate_cost(prompt_tokens: int, cached_tokens: int,
                  completion_tokens: int) -> float:
    return estimate_cost_with_prices(
        prompt_tokens,
        cached_tokens,
        completion_tokens,
        (INPUT_PRICE_PER_M, CACHED_PRICE_PER_M, OUTPUT_PRICE_PER_M),
    )


def estimate_cost_with_prices(prompt_tokens: int, cached_tokens: int,
                              completion_tokens: int,
                              prices: tuple[float, float, float]) -> float:
    input_price, cached_price, output_price = prices
    cached = min(max(cached_tokens, 0), max(prompt_tokens, 0))
    uncached = max(prompt_tokens - cached, 0)
    return (
        uncached * input_price
        + cached * cached_price
        + max(completion_tokens, 0) * output_price
    ) / 1_000_000


def percentile(values: list[float], quantile: float) -> float | None:
    if not values:
        return None
    ordered = sorted(values)
    index = round((len(ordered) - 1) * quantile)
    return ordered[index]


def atomic_write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(dir=path.parent, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as target:
            json.dump(data, target, indent=2, sort_keys=True)
            target.write("\n")
        os.replace(temporary, path)
    except BaseException:
        try:
            os.unlink(temporary)
        except OSError:
            pass
        raise


def summarize_calls(calls: list[dict]) -> dict:
    prompt = sum(int(call.get("prompt_tokens") or 0) for call in calls)
    cached = sum(int(call.get("cached_tokens") or 0) for call in calls)
    completion = sum(int(call.get("completion_tokens") or 0) for call in calls)
    reasoning = sum(int(call.get("reasoning_tokens") or 0) for call in calls)
    latencies = [
        float(call["latency_ms"])
        for call in calls
        if call.get("latency_ms") is not None
    ]
    materialized_cost = sum(
        float(call["estimated_cost_usd"])
        for call in calls
        if call.get("estimated_cost_usd") is not None
    )
    has_materialized_cost = any(
        call.get("estimated_cost_usd") is not None for call in calls
    )
    return {
        "calls": len(calls),
        "usage_present_calls": sum(bool(c.get("usage_present")) for c in calls),
        "error_calls": sum(bool(c.get("error")) for c in calls),
        "prompt_tokens": prompt,
        "cached_tokens": cached,
        "completion_tokens": completion,
        "reasoning_tokens": reasoning,
        "total_tokens": prompt + completion,
        "estimated_cost_usd": (
            materialized_cost
            if has_materialized_cost
            else estimate_cost(prompt, cached, completion)
        ),
        "latency_ms_mean": statistics.mean(latencies) if latencies else None,
        "latency_ms_p95": percentile(latencies, 0.95),
    }


def result_estimated_cost(result: dict) -> float:
    if result.get("schema_version") == 2:
        decision_compute = result.get("decision_compute") or {}
        return float(decision_compute.get("estimated_cost_usd") or 0)
    return float((result.get("usage") or {}).get("estimated_cost_usd") or 0)


def _decision_summary(decisions: list[dict]) -> tuple[dict, str | None]:
    try:
        for decision in decisions:
            validate_decision_trace(decision)
    except (TypeError, ValueError) as exc:
        message = f"{type(exc).__name__}: {exc}"
        return {"invalid": True, "error": message}, message
    return summarize_decisions(decisions), None


def _history(player: TrackingPlayer, name: str) -> list[dict]:
    value = getattr(player, name, None)
    return value if isinstance(value, list) else []


def player_prices(player: TrackingPlayer) -> tuple[float, float, float]:
    values = (
        getattr(player, "input_price_per_million", None),
        getattr(player, "cached_input_price_per_million", None),
        getattr(player, "output_price_per_million", None),
    )
    if any(value is None for value in values):
        return INPUT_PRICE_PER_M, CACHED_PRICE_PER_M, OUTPUT_PRICE_PER_M
    return (
        float(cast(float, values[0])),
        float(cast(float, values[1])),
        float(cast(float, values[2])),
    )


def player_pricing_id(player: TrackingPlayer) -> str:
    return str(getattr(player, "pricing_id", None) or PRICING_ID)


def _capture_decisions(
    player: TrackingPlayer,
    *,
    call_history: list[dict],
    decision_history: list[dict],
    call_start: int,
    decision_start: int,
    started: float,
    word: str | None,
    error: str | None,
    player_name: str,
    round_number: int,
    transport_attempt: int,
) -> list[dict]:
    new_calls = call_history[call_start:]
    new_decisions = decision_history[decision_start:]
    if not new_decisions and new_calls:
        policy = str(getattr(player, "policy", "default"))
        model = getattr(player, "model", None)
        prices = player_prices(player)
        pricing_id = player_pricing_id(player)
        new_decisions = [
            decision_from_call(
                call,
                player=player_name,
                round_number=round_number,
                transport_attempt=transport_attempt,
                policy=policy,
                model=model,
                prices=prices,
                pricing_id=pricing_id,
            )
            for call in new_calls
        ]
    if not new_decisions:
        new_decisions = [decision_record(
            player=player_name,
            round_number=round_number,
            policy=str(getattr(player, "policy", "default")),
            model=getattr(player, "model", None),
            transport_attempt=transport_attempt,
            invalid_attempt=None,
            raw_action=None,
            word=word,
            candidates=None,
            latency_ms=round((time.perf_counter() - started) * 1000, 3),
            compute=unavailable_compute("player_did_not_report_compute"),
            cost=unpriced_cost("player_did_not_report_cost"),
            diagnostics={"source": "runner_fallback"},
            error=error,
        )]
    for decision in new_decisions:
        decision["player"] = player_name
        decision["round"] = round_number
        decision["transport_attempt"] = transport_attempt
        if error is not None:
            decision["error"] = error
            decision["validity"] = {
                "status": "not_evaluated",
                "reasons": [],
            }
    action = new_decisions[-1].get("action")
    if word is not None and isinstance(action, dict) and action.get("word") is None:
        action["word"] = word
    return new_decisions


def _annotate_calls(calls: list[dict], player: TrackingPlayer,
                    player_name: str, round_number: int,
                    transport_attempt: int) -> None:
    prices = player_prices(player)
    for call in calls:
        call.update(
            player=player_name,
            round=round_number,
            transport_attempt=transport_attempt,
            pricing_id=player_pricing_id(player),
            estimated_cost_usd=estimate_cost_with_prices(
                int(call.get("prompt_tokens") or 0),
                int(call.get("cached_tokens") or 0),
                int(call.get("completion_tokens") or 0),
                prices,
            ),
        )


def call_transport(player: TrackingPlayer, snapshot: dict, sink: list[dict],
                   decisions: list[dict], player_name: str, round_number: int,
                   retries: int) -> str | None:
    call_history = _history(player, "call_history")
    decision_history = _history(player, "decision_history")
    for attempt in range(1, retries + 1):
        history_start = len(call_history)
        decision_start = len(decision_history)
        started = time.perf_counter()
        try:
            word = player(snapshot)
        except RETRYABLE_ERRORS as error:
            new_calls = call_history[history_start:]
            _annotate_calls(
                new_calls, player, player_name, round_number, attempt,
            )
            sink.extend(new_calls)
            decisions.extend(_capture_decisions(
                player,
                call_history=call_history,
                decision_history=decision_history,
                call_start=history_start,
                decision_start=decision_start,
                started=started,
                word=None,
                error=f"{type(error).__name__}: {error}",
                player_name=player_name,
                round_number=round_number,
                transport_attempt=attempt,
            ))
            if attempt == retries:
                raise
            time.sleep(min(2 ** (attempt - 1), 4))
            continue
        new_calls = call_history[history_start:]
        _annotate_calls(
            new_calls, player, player_name, round_number, attempt,
        )
        sink.extend(new_calls)
        decisions.extend(_capture_decisions(
            player,
            call_history=call_history,
            decision_history=decision_history,
            call_start=history_start,
            decision_start=decision_start,
            started=started,
            word=word,
            error=None,
            player_name=player_name,
            round_number=round_number,
            transport_attempt=attempt,
        ))
        return word
    raise RuntimeError(f"{player_name} exhausted retries")


def call_valid_word(
    player: TrackingPlayer, snapshot: dict, sink: list[dict],
    decisions: list[dict], player_name: str, round_number: int,
    used: set[str], retries: int, invalid_retries: int,
) -> str | None:
    current_snapshot = dict(snapshot)
    for invalid_attempt in range(1, invalid_retries + 1):
        decision_start = len(decisions)
        word = call_transport(
            player, current_snapshot, sink, decisions, player_name,
            round_number, retries,
        )
        new_decisions = decisions[decision_start:]
        new_calls = _history(player, "call_history")
        last_call = new_calls[-1] if new_calls else None
        if last_call is None:
            last_call = {}
        last_call["invalid_attempt"] = invalid_attempt
        for decision in new_decisions:
            decision["invalid_attempt"] = invalid_attempt
        if is_valid_word(word, used):
            new_decisions[-1]["validity"] = {
                "status": "valid",
                "reasons": [],
            }
            return word
        reason = "already used" if word in used else "empty or unparseable"
        last_call["validation_error"] = reason
        new_decisions[-1]["validity"] = {
            "status": "invalid",
            "reasons": [reason],
        }
        if invalid_attempt == invalid_retries:
            raise RuntimeError(
                f"{player_name} returned an invalid word "
                f"{invalid_retries} times: {reason}"
            )
        preview = word or "(empty response)"
        current_snapshot = {
            **snapshot,
            "retry_hint": (
                f"Your previous answer {preview!r} was invalid because "
                f"it was {reason}. Choose a different new word."
            ),
        }
    raise RuntimeError(f"{player_name} exhausted invalid-word retries")


def _pair_metadata(game_data: dict, starting_pair: tuple[str, str] | None,
                   game: Game) -> dict:
    return {
        "starting_pair_original": (
            None
            if starting_pair is None
            else [
                game_data["player1_first"],
                game_data["player2_first"],
            ]
        ),
        "starting_pair": [] if starting_pair is None else list(starting_pair),
        "initial_words": (
            [game.log[0].a_word, game.log[0].b_word]
            if starting_pair is None and game.log
            else None
        ),
    }


def run_game_unit(game_data: dict, run_id: str, selection_rank: int,
                  repetition: int, config: dict,
                  player_factory: PlayerFactory) -> dict:
    initialization = game_data.get("initialization", "fixed_start")
    starting_pair = (
        None
        if initialization == "free_choice"
        else normalized_pair(game_data)
    )
    game = Game(starting_pair=starting_pair,
                round_cap=int(config["rounds"]))
    player_a, player_b = player_factory()
    calls: list[dict] = []
    decisions: list[dict] = []
    rounds: list[dict] = []
    error: str | None = None
    try:
        while not game.matched and game.total_rounds < game.round_cap:
            round_number = game.total_rounds + 1
            snapshot = game.snapshot()
            a_word = call_valid_word(
                player_a, snapshot, calls, decisions, "A", round_number,
                game.used_set, int(config["retries"]),
                int(config["invalid_retries"]),
            )
            b_word = call_valid_word(
                player_b, snapshot, calls, decisions, "B", round_number,
                game.used_set, int(config["retries"]),
                int(config["invalid_retries"]),
            )
            played = game.record_round(a_word, b_word)
            rounds.append({
                "round": played.number,
                "a_word": played.a_word,
                "b_word": played.b_word,
                "a_valid": played.a_valid,
                "b_valid": played.b_valid,
                "matched": played.matched,
            })
    except Exception as exc:  # noqa: BLE001 - error records are checkpoints
        error = f"{type(exc).__name__}: {exc}"

    decision_compute, trace_error = _decision_summary(decisions)
    if trace_error:
        error = trace_error if error is None else f"{error}; {trace_error}"
    if error:
        status = "error"
    elif game.matched:
        status = "matched"
    else:
        status = "draw"
    usage = summarize_calls(calls)
    return {
        "schema_version": 2,
        "decision_trace_schema_version": DECISION_TRACE_SCHEMA_VERSION,
        "run_id": run_id,
        "selection_rank": selection_rank,
        "repetition": repetition,
        "created_at": utc_now(),
        "game_id": game_data["gameId"],
        "source_status": game_data.get("status"),
        "source_round_count": game_data.get("roundCount"),
        "initialization": initialization,
        **_pair_metadata(game_data, starting_pair, game),
        "config": config,
        "status": status,
        "matched_word": game.matching_word,
        "played_rounds": game.played_rounds,
        "total_rounds": game.total_rounds,
        "rounds": rounds,
        "decisions": decisions,
        "decision_compute": decision_compute,
        "calls": calls,
        "usage": usage,
        "error": error,
        "board_markdown": game.to_markdown(
            "Live As One game: free choice"
            if starting_pair is None
            else (
                f"Live As One game: {starting_pair[0]} vs "
                f"{starting_pair[1]}"
            )
        ),
    }


def result_is_complete(result: dict) -> bool:
    if result.get("schema_version") == 2:
        return _v2_result_is_complete(result)
    return (
        result.get("schema_version") == 1
        and result.get("status") in {"matched", "draw"}
        and isinstance(result.get("usage"), dict)
    )


def _v2_result_is_complete(result: dict) -> bool:
    if result.get("decision_trace_schema_version") != (
        DECISION_TRACE_SCHEMA_VERSION
    ):
        return False
    if result.get("status") not in {"matched", "draw"}:
        return False
    starting_pair = result.get("starting_pair")
    if (
        result.get("status") == "matched"
        and result.get("played_rounds") == 0
        and isinstance(starting_pair, list)
        and len(starting_pair) == 2
        and starting_pair[0] == starting_pair[1]
    ):
        return True
    decisions = _valid_decisions(result.get("decisions"))
    if decisions is None:
        return False
    if result.get("decision_compute") != summarize_decisions(decisions):
        return False
    first_round = (
        2
        if isinstance(starting_pair, list) and len(starting_pair) == 2
        else 1
    )
    return _decision_round_coverage(
        decisions, result.get("played_rounds"), first_round,
    )


def _valid_decisions(value: object) -> list[dict] | None:
    if not isinstance(value, list) or not value:
        return None
    try:
        for decision in value:
            validate_decision_trace(decision)
    except (TypeError, ValueError):
        return None
    return value


def _decision_round_coverage(
    decisions: list[dict], played_rounds: object, first_round: int = 1,
) -> bool:
    if type(played_rounds) is not int or played_rounds < 1:
        return False
    accepted = {
        (decision["player"], decision["round"])
        for decision in decisions
        if decision["validity"]["status"] == "valid"
    }
    required = {
        (player, round_number)
        for round_number in range(first_round, first_round + played_rounds)
        for player in ("A", "B")
    }
    return accepted == required


def read_result(path: Path) -> dict | None:
    try:
        result = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    return result if isinstance(result, dict) else None


def compatible_result(result: dict) -> dict:
    """Project a raw result onto Cazalets' total-round convention."""
    projected = dict(result)
    pair = result.get("starting_pair")
    identical = (
        isinstance(pair, list)
        and len(pair) == 2
        and pair[0] == pair[1]
    )
    config = result.get("config") or {}
    corrected = bool(config.get("round_cap_includes_starting_pair"))
    raw_played = result.get("played_rounds")
    played = raw_played if type(raw_played) is int else 0
    if corrected:
        status = result.get("status")
        total = result.get("total_rounds")
        total = total if type(total) is int else played + (1 if pair else 0)
    elif identical:
        status = "matched"
        total = 1
    else:
        cap = int(config.get("rounds") or 16)
        total = min(played + (1 if pair else 0), cap)
        status = result.get("status")
        if status == "matched" and played >= cap:
            status = "draw"
    projected["compatible_status"] = status
    projected["compatible_total_rounds"] = total
    projected["compatible_matched_word"] = (
        pair[0]
        if status == "matched" and identical
        else result.get("matched_word") if status == "matched" else None
    )
    return projected


def normalize_player_definition(value: object, label: str) -> dict:
    if not isinstance(value, dict):
        raise TypeError(f"{label} must be an object")
    required = {"provider", "base_url", "api_key_env", "model", "policy",
                "decoding", "pricing"}
    optional = {"api_key_env_fallbacks"}
    _exact_definition_fields(
        value, required=required, allowed=required | optional, label=label,
    )
    if value["policy"] not in {"default", *ROLE_PROMPTS}:
        raise ValueError(f"{label} has unknown policy {value['policy']!r}")
    normalized = {
        "provider": str(value["provider"]),
        "base_url": str(value["base_url"]).rstrip("/"),
        "api_key_env": str(value["api_key_env"]),
        "model": str(value["model"]),
        "policy": str(value["policy"]),
        "decoding": _normalized_decoding(value["decoding"], label),
        "pricing": _normalized_pricing(value["pricing"], label),
    }
    fallbacks = value.get("api_key_env_fallbacks", [])
    if not isinstance(fallbacks, list) or not all(
        isinstance(item, str) and item for item in fallbacks
    ):
        raise TypeError(f"{label}.api_key_env_fallbacks must be strings")
    if fallbacks:
        normalized["api_key_env_fallbacks"] = fallbacks
    return normalized


def _exact_definition_fields(
    value: dict, *, required: set[str], allowed: set[str], label: str,
) -> None:
    forbidden = {"api_key", "apiKey", "token", "secret"}
    if forbidden & set(value):
        raise ValueError(f"{label} must reference credentials by environment name")
    missing = sorted(required - set(value))
    if missing:
        raise ValueError(f"{label} missing {missing}")
    extra = sorted(set(value) - allowed)
    if extra:
        raise ValueError(f"{label} has unsupported fields {extra}")


def _normalized_decoding(decoding: object, label: str) -> dict:
    if not isinstance(decoding, dict):
        raise TypeError(f"{label}.decoding must be an object")
    decoding_allowed = {
        "temperature", "max_tokens", "max_completion_tokens",
        "reasoning_effort", "store",
    }
    decoding_extra = sorted(set(decoding) - decoding_allowed)
    if decoding_extra:
        raise ValueError(f"{label}.decoding has unsupported fields {decoding_extra}")
    cap_keys = {"max_tokens", "max_completion_tokens"} & set(decoding)
    if len(cap_keys) != 1:
        raise ValueError(f"{label}.decoding needs exactly one token cap")
    return dict(decoding)


def _normalized_pricing(pricing: object, label: str) -> dict:
    if not isinstance(pricing, dict):
        raise TypeError(f"{label}.pricing must be an object")
    pricing_required = {
        "id", "input_per_million",
        "cached_input_per_million", "output_per_million",
    }
    if not pricing_required.issubset(pricing):
        raise ValueError(f"{label}.pricing is incomplete")
    pricing_extra = sorted(set(pricing) - pricing_required)
    if pricing_extra:
        raise ValueError(f"{label}.pricing has unsupported fields {pricing_extra}")
    if not isinstance(pricing["id"], str) or not pricing["id"]:
        raise ValueError(f"{label}.pricing.id must be non-empty")
    numeric_prices = {}
    for key in (
        "input_per_million",
        "cached_input_per_million",
        "output_per_million",
    ):
        price = float(pricing[key])
        if not math.isfinite(price) or price < 0:
            raise ValueError(f"{label}.pricing.{key} must be finite and non-negative")
        numeric_prices[key] = price
    return {"id": pricing["id"], **numeric_prices}


def load_players_config(path: str | Path) -> dict:
    value = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise TypeError("Player configuration must be an object")
    return {
        "player_a": normalize_player_definition(
            value.get("player_a"), "player_a",
        ),
        "player_b": normalize_player_definition(
            value.get("player_b"), "player_b",
        ),
    }


def resolve_player_api_keys(config: dict, fallback: str | None) -> dict[str, str]:
    keys = {}
    for role in ("A", "B"):
        player = config[f"player_{role.lower()}"]
        environment_names = [
            player["api_key_env"],
            *player.get("api_key_env_fallbacks", []),
        ]
        value = fallback or next(
            (
                os.environ[name]
                for name in environment_names
                if os.environ.get(name)
            ),
            None,
        )
        if not value:
            raise RuntimeError(
                f"No API key for player {role}. Set one of "
                f"{environment_names} in .env."
            )
        keys[role] = value
    return keys


def build_player_factory(config: dict,
                         api_keys: dict[str, str]) -> PlayerFactory:
    def factory() -> tuple[TrackingPlayer, TrackingPlayer]:
        def player(role: str) -> LLMPlayer:
            role_config = config[f"player_{role.lower()}"]
            decoding = role_config["decoding"]
            pricing = role_config["pricing"]
            max_parameter = (
                "max_completion_tokens"
                if "max_completion_tokens" in decoding
                else "max_tokens"
            )
            return LLMPlayer(
                base_url=role_config["base_url"],
                api_key=api_keys[role],
                model=role_config["model"],
                temperature=decoding.get("temperature"),
                max_tokens=decoding.get(max_parameter),
                max_tokens_parameter=max_parameter,
                reasoning_effort=decoding.get("reasoning_effort"),
                store=decoding.get("store"),
                pricing_id=pricing["id"],
                input_price_per_million=pricing["input_per_million"],
                cached_input_price_per_million=pricing[
                    "cached_input_per_million"
                ],
                output_price_per_million=pricing["output_per_million"],
                role=role,
                policy=role_config["policy"],
            )
        return player("A"), player("B")

    return factory


def build_run_id(dataset_hash: str, config: dict) -> str:
    models = [
        "".join(
            char if char.isalnum() else "-"
            for char in config[f"player_{role.lower()}"]["model"]
        )
        for role in ("A", "B")
    ]
    label = models[0] if models[0] == models[1] else f"{models[0]}-vs-{models[1]}"
    config_hash = hashlib.sha256(
        json.dumps(config, sort_keys=True).encode()
    ).hexdigest()[:8]
    prefix = (
        "free-choice"
        if config.get("initialization") == "free_choice"
        else "cazalets"
    )
    return (
        f"{prefix}-{label}-r{config['rounds']}-"
        f"{dataset_hash[:8]}-{config_hash}"
    )


def write_log(path: Path, message: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as log:
        log.write(f"{utc_now()} {message}\n")


def prepare_manifest(run_dir: Path, run_id: str, dataset: dict,
                     games: list[dict],
                     ranked: list[dict], config: dict) -> None:
    manifest_path = run_dir / "manifest.json"
    manifest = {
        "schema_version": 2,
        "decision_trace_schema_version": DECISION_TRACE_SCHEMA_VERSION,
        "pricing": {
            role: config[f"player_{role.lower()}"]["pricing"]
            for role in ("A", "B")
        },
        "run_id": run_id,
        "created_at": utc_now(),
        "dataset": dataset,
        "config": config,
        "initialization": config["initialization"],
        "round_semantics": {
            "cap": config["rounds"],
            "includes_starting_pair": True,
            "free_choice_first_round": 1,
        },
        "selection_rule": (
            "slot ID ascending; stage is a prefix"
            if config["initialization"] == "free_choice"
            else "SHA-256(gameId), ascending; stage is a prefix"
        ),
        "ranked_game_ids": [game["gameId"] for game in ranked],
    }
    if manifest_path.exists():
        existing = json.loads(manifest_path.read_text(encoding="utf-8"))
        if existing.get("dataset") != manifest["dataset"]:
            raise RuntimeError("Dataset changed; use a fresh run id")
        if existing.get("config") != manifest["config"]:
            raise RuntimeError("Configuration changed; use a fresh run id")
        return
    atomic_write_json(manifest_path, manifest)


@dataclass
class StageContext:
    run_id: str
    config: dict
    factory: PlayerFactory
    results_dir: Path
    log_path: Path
    pending_jobs: list[tuple[int, int, dict, Path]]
    completed_cost: float
    selected_count: int


def build_batch_config(args: argparse.Namespace) -> dict:
    """Validate and freeze the exact player and run configuration."""
    if args.workers < 1 or args.retries < 1:
        raise ValueError("workers and retries must be positive")
    if args.repetitions < 1:
        raise ValueError("repetitions must be positive")
    if args.repetition_limit is not None and not (
        1 <= args.repetition_limit <= args.repetitions
    ):
        raise ValueError(
            "repetition-limit must be between 1 and repetitions"
        )
    players, players_source = _configured_players(args)
    player_a = players["player_a"]
    player_b = players["player_b"]
    config = {
        **players,
        "rounds": args.rounds,
        "round_cap_includes_starting_pair": True,
        "initialization": (
            "free_choice"
            if getattr(args, "free_choice", False)
            else "fixed_start"
        ),
        "retries": args.retries,
        "invalid_retries": args.invalid_retries,
        "repetitions": args.repetitions,
        "system_prompt_variant": (
            f"{player_a['policy']}/{player_b['policy']}"
        ),
        "base_system_prompt_sha256": hashlib.sha256(
            DEFAULT_RULES.encode()
        ).hexdigest(),
        "role_prompt_sha256": {
            policy: hashlib.sha256(text.encode()).hexdigest()
            for policy, text in ROLE_PROMPTS.items()
            if policy in {player_a["policy"], player_b["policy"]}
        },
        "decision_trace_schema_version": DECISION_TRACE_SCHEMA_VERSION,
    }
    if players_source is not None:
        config["players_source"] = players_source
    return config


def _configured_players(
    args: argparse.Namespace,
) -> tuple[dict, dict | None]:
    players_path = getattr(args, "players_config", None)
    if players_path:
        if args.api_key:
            raise ValueError("--api-key is ambiguous with --players-config")
        players = load_players_config(players_path)
        source = Path(players_path).resolve()
        try:
            source_name = str(source.relative_to(ROOT))
        except ValueError:
            source_name = str(source)
        players_source = {
            "path": source_name,
            "sha256": sha256_file(source),
        }
    else:
        if args.player_a_policy not in {"default", *ROLE_PROMPTS}:
            raise ValueError(f"Unknown player policy: {args.player_a_policy}")
        if args.player_b_policy not in {"default", *ROLE_PROMPTS}:
            raise ValueError(f"Unknown player policy: {args.player_b_policy}")
        default_pricing = {
            "id": PRICING_ID,
            "input_per_million": INPUT_PRICE_PER_M,
            "cached_input_per_million": CACHED_PRICE_PER_M,
            "output_per_million": OUTPUT_PRICE_PER_M,
        }
        provider, api_key_envs = legacy_provider(args.base_url)
        players = {
            "player_a": {
                "provider": provider,
                "base_url": args.base_url,
                "api_key_env": api_key_envs[0],
                "api_key_env_fallbacks": api_key_envs[1:],
                "model": args.player_a_model or args.model,
                "policy": args.player_a_policy,
                "decoding": {
                    "temperature": args.temperature,
                    "max_tokens": args.max_tokens,
                    "reasoning_effort": args.reasoning_effort,
                },
                "pricing": default_pricing,
            },
            "player_b": {
                "provider": provider,
                "base_url": args.base_url,
                "api_key_env": api_key_envs[0],
                "api_key_env_fallbacks": api_key_envs[1:],
                "model": args.player_b_model or args.model,
                "policy": args.player_b_policy,
                "decoding": {
                    "temperature": args.temperature,
                    "max_tokens": args.max_tokens,
                    "reasoning_effort": args.reasoning_effort,
                },
                "pricing": default_pricing,
            },
        }
        players_source = None
    return players, players_source


def legacy_provider(base_url: str) -> tuple[str, list[str]]:
    lowered = base_url.lower()
    if "ollama.com" in lowered:
        return "ollama", ["OLLAMA_API_KEY"]
    if "deepseek.com" in lowered:
        return "deepseek", ["DEEPSEEK_API_KEY", "OPENAI_API_KEY"]
    if "openai.com" in lowered:
        return "openai", ["OPENAI_API_KEY"]
    return "openai-compatible", [
        "OPENAI_API_KEY",
        "DEEPSEEK_API_KEY",
        "OLLAMA_API_KEY",
    ]


def build_game_units(
    games: list[dict], repetitions: int, results_dir: Path,
    repetition_limit: int | None = None,
) -> list[tuple[int, int, dict, Path]]:
    """Expand starting pairs into checkpointed stochastic game units."""
    execution_limit = repetition_limit or repetitions
    return [
        (
            rank,
            repetition,
            game,
            results_dir / (
                f"{rank:03d}-r{repetition:02d}-{game['gameId']}.json"
            ),
        )
        for rank, game in enumerate(games, start=1)
        for repetition in range(1, execution_limit + 1)
    ]


def prepare_stage(args: argparse.Namespace) -> StageContext:
    free_choice = bool(getattr(args, "free_choice", False))
    if free_choice:
        if not 1 <= args.limit <= FREE_CHOICE_SLOTS:
            raise ValueError(
                f"free-choice limit must be between 1 and "
                f"{FREE_CHOICE_SLOTS}"
            )
        games = free_choice_games()
        ranked = games
        selected = games[:args.limit]
        dataset = free_choice_dataset()
        dataset_hash = dataset["sha256"]
    else:
        dataset_path = Path(args.pairs_file).resolve()
        _, games = load_dataset(dataset_path)
        ranked = rank_games(games)
        selected = ranked[:args.limit]
        dataset_hash = sha256_file(dataset_path)
        dataset = {
            "path": str(dataset_path.relative_to(ROOT)),
            "sha256": dataset_hash,
            "count": len(games),
        }
    load_env_file(ROOT / ".env")
    config = build_batch_config(args)
    api_keys = resolve_player_api_keys(config, args.api_key)
    run_id = args.run_id or build_run_id(dataset_hash, config)
    run_dir = Path(args.results_root).resolve() / run_id
    prepare_manifest(
        run_dir, run_id, dataset, games, ranked, config
    )
    results_dir = run_dir / "results"
    results_dir.mkdir(parents=True, exist_ok=True)
    log_path = run_dir / "run.log"
    write_log(
        log_path,
        f"stage={args.stage_label} "
        f"{'slots' if free_choice else 'pairs'}={len(selected)} "
        f"target_repetitions={args.repetitions} "
        f"execution_repetitions={args.repetition_limit or args.repetitions} "
        f"dataset={len(games)} workers={args.workers}",
    )
    pending_jobs: list[tuple[int, int, dict, Path]] = []
    completed_cost = 0.0
    for rank, repetition, game, path in build_game_units(
        selected, args.repetitions, results_dir, args.repetition_limit,
    ):
        existing = read_result(path) if path.exists() else None
        if existing and result_is_complete(existing):
            completed_cost += result_estimated_cost(existing)
        else:
            pending_jobs.append((rank, repetition, game, path))
    selected_units = len(selected) * (
        args.repetition_limit or args.repetitions
    )
    print(
        f"run={run_id} stage={args.stage_label} "
        f"{'slots' if free_choice else 'pairs'}={len(selected)} "
        f"units={selected_units} "
        f"pending={len(pending_jobs)}"
    )
    return StageContext(
        run_id=run_id,
        config=config,
        factory=build_player_factory(config, api_keys),
        results_dir=results_dir,
        log_path=log_path,
        pending_jobs=pending_jobs,
        completed_cost=completed_cost,
        selected_count=selected_units,
    )


def execute_stage(context: StageContext, args: argparse.Namespace) -> None:
    completed_cost = context.completed_cost
    factory = context.factory
    iterator = iter(context.pending_jobs)
    futures: dict[Future, tuple[int, int, dict, Path]] = {}
    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        def submit_next() -> bool:
            try:
                rank, repetition, game, path = next(iterator)
            except StopIteration:
                return False
            future = executor.submit(
                run_game_unit, game, context.run_id, rank,
                repetition, context.config, factory,
            )
            futures[future] = (rank, repetition, game, path)
            return True

        for _ in range(args.workers):
            submit_next()
        while futures:
            done, _ = wait(futures, return_when=FIRST_COMPLETED)
            for future in done:
                rank, repetition, game, path = futures.pop(future)
                result = future.result()
                atomic_write_json(path, result)
                result_cost = result_estimated_cost(result)
                completed_cost += result_cost
                write_log(
                    context.log_path,
                    f"game={game['gameId']} rank={rank} "
                    f"repetition={repetition} "
                    f"status={result['status']} "
                    f"rounds={result['played_rounds']} "
                    f"cost={result_cost:.8f}",
                )
                print(
                    f"[{rank}/r{repetition}] {game['gameId']} "
                    f"{result['status']} rounds={result['played_rounds']} "
                    f"cost=${result_cost:.6f}"
                )
                if completed_cost > args.max_estimated_cost_usd:
                    raise RuntimeError(
                        f"Estimated spend ${completed_cost:.4f} exceeded "
                        f"${args.max_estimated_cost_usd:.2f}"
                    )
                submit_next()
    write_log(context.log_path, f"stage={args.stage_label} complete")
    print(f"Results: {context.results_dir}")


def run_stage(args: argparse.Namespace) -> None:
    context = prepare_stage(args)
    execute_stage(context, args)


def load_run_results(run_dir: Path, limit: int | None) -> list[dict]:
    results = []
    for path in sorted((run_dir / "results").glob("*.json")):
        result = read_result(path)
        if result is None:
            continue
        if limit is None or int(result.get("selection_rank", 0)) <= limit:
            results.append(compatible_result(result))
    return results


def human_baseline(results: list[dict]) -> dict:
    source_games = len(results)
    source_won = sum(r.get("source_status") == "won" for r in results)
    source_in_progress = sum(
        r.get("source_status") == "in_progress" for r in results
    )
    source_won_at_16 = sum(
        r.get("source_status") == "won"
        and int(r.get("source_round_count") or 0) <= 16
        for r in results
    )
    available = source_won + source_in_progress > 0
    return {
        "available": available,
        "games": source_games,
        "won": source_won,
        "in_progress": source_in_progress,
        "won_at_cap_16": source_won_at_16,
        "won_rate_raw": (
            source_won / source_games if available and source_games else None
        ),
        "won_rate_at_cap_16": (
            source_won_at_16 / source_games
            if available and source_games else None
        ),
    }


def build_summary(run_id: str, results: list[dict]) -> dict:
    results = [compatible_result(result) for result in results]
    complete = [r for r in results if result_is_complete(r)]
    errors = [r for r in results if r.get("status") == "error"]
    calls = [
        call for result in complete for call in result.get("calls", [])
    ]
    decisions = [
        decision
        for result in complete
        for decision in result.get("decisions", [])
    ]
    usage = summarize_calls(calls)
    rounds = [int(r["compatible_total_rounds"]) for r in complete]
    latencies = [
        float(call["latency_ms"])
        for call in calls
        if call.get("latency_ms") is not None and not call.get("error")
    ]
    config = results[0].get("config", {}) if results else {}
    pricing = {
        role: config.get(f"player_{role.lower()}", {}).get("pricing")
        for role in ("A", "B")
    }
    summary = {
        "run_id": run_id,
        "initialization": (
            config.get("initialization")
            or results[0].get("initialization", "fixed_start")
            if results else "fixed_start"
        ),
        "generated_at": utc_now(),
        "games_selected": len(results),
        "games_complete": len(complete),
        "errors": len(errors),
        "matches": sum(
            r["compatible_status"] == "matched" for r in complete
        ),
        "draws": sum(
            r["compatible_status"] == "draw" for r in complete
        ),
        "match_rate": (
            sum(
                r["compatible_status"] == "matched" for r in complete
            ) / len(complete)
            if complete else None
        ),
        "rounds_mean": statistics.mean(rounds) if rounds else None,
        "rounds_median": statistics.median(rounds) if rounds else None,
        "latency_ms_mean": statistics.mean(latencies) if latencies else None,
        "latency_ms_median": statistics.median(latencies) if latencies else None,
        "latency_ms_p95": percentile(latencies, 0.95),
        "usage": usage,
        "decision_compute": (
            summarize_decisions(decisions) if decisions else None
        ),
        "repetitions": len({
            int(result.get("repetition") or 1) for result in complete
        }),
        "per_repetition": {
            str(repetition): summarize_calls([
                call
                for result in complete
                if int(result.get("repetition") or 1) == repetition
                for call in result.get("calls", [])
            ])
            for repetition in sorted({
                int(result.get("repetition") or 1) for result in complete
            })
        },
        "per_player": {
            player: summarize_calls([
                call for call in calls if call.get("player") == player
            ])
            for player in ("A", "B")
        },
        "round_distribution": dict(sorted(Counter(rounds).items())),
        "human_baseline": human_baseline(complete),
        "pricing": pricing,
    }
    return summary


def per_game_row(result: dict) -> dict:
    result = compatible_result(result)
    usage = result["usage"]
    config = result["config"]
    player_a = config.get("player_a", {
        "model": config.get("model", ""),
        "policy": config.get("system_prompt_variant", "identical"),
    })
    player_b = config.get("player_b", player_a)
    return {
        "selection_rank": result["selection_rank"],
        "repetition": result.get("repetition", 1),
        "game_id": result["game_id"],
        "starting_pair": "|".join(result["starting_pair"]),
        "initial_words": "|".join(result.get("initial_words") or []),
        "player_a_model": player_a["model"],
        "player_a_policy": player_a["policy"],
        "player_b_model": player_b["model"],
        "player_b_policy": player_b["policy"],
        "source_status": result.get("source_status"),
        "source_rounds": result.get("source_round_count"),
        "model_status": result["compatible_status"],
        "model_rounds": result["compatible_total_rounds"],
        "model_played_rounds": result.get("played_rounds"),
        "matched_word": result.get("compatible_matched_word") or "",
        "calls": usage.get("calls", 0),
        "usage_present_calls": usage.get("usage_present_calls", 0),
        "error_calls": usage.get("error_calls", 0),
        "prompt_tokens": usage.get("prompt_tokens", 0),
        "cached_tokens": usage.get("cached_tokens", 0),
        "completion_tokens": usage.get("completion_tokens", 0),
        "reasoning_tokens": usage.get("reasoning_tokens", 0),
        "total_tokens": usage.get("total_tokens", 0),
        "estimated_cost_usd": usage.get("estimated_cost_usd", 0),
        "latency_ms_mean": usage.get("latency_ms_mean") or "",
        "latency_ms_p95": usage.get("latency_ms_p95") or "",
    }


def top_cost_games(results: list[dict]) -> list[dict]:
    return sorted(
        results,
        key=lambda result: result["usage"].get("estimated_cost_usd", 0),
        reverse=True,
    )[:5]


def _result_initial_words(result: dict) -> list[str]:
    return (
        result.get("initial_words")
        or result.get("starting_pair")
        or ["free choice"]
    )


def spend_lines(summary: dict) -> list[str]:
    lines = [
        "## Player spend",
        "",
        "| Player | Calls | Prompt | Cached | Completion | Reasoning | Cost |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for player in ("A", "B"):
        usage = summary["per_player"][player]
        lines.append(
            f"| {player} | {usage['calls']} | "
            f"{usage['prompt_tokens']:,} | {usage['cached_tokens']:,} | "
            f"{usage['completion_tokens']:,} | "
            f"{usage['reasoning_tokens']:,} | "
            f"${usage['estimated_cost_usd']:.6f} |"
        )
    lines.extend([
        "",
        "## Repetition spend",
        "",
        "| Repetition | Calls | Tokens | Reasoning | Cost |",
        "|---|---:|---:|---:|---:|",
    ])
    for repetition, usage in summary["per_repetition"].items():
        lines.append(
            f"| {repetition} | {usage['calls']} | "
            f"{usage['total_tokens']:,} | "
            f"{usage['reasoning_tokens']:,} | "
            f"${usage['estimated_cost_usd']:.6f} |"
        )
    return lines


def report_lines(summary: dict, results: list[dict]) -> list[str]:
    usage = summary["usage"]
    human = summary["human_baseline"]
    top_games = top_cost_games(results)
    human_available = human["available"]
    human_games = human["games"] if human_available else "-"
    human_won = human["won"] if human_available else "-"
    human_won_cap = human["won_at_cap_16"] if human_available else "-"
    human_rate = (
        f"{human['won_rate_raw']:.1%}" if human_available else "-"
    )
    human_cap_rate = (
        f"{human['won_rate_at_cap_16']:.1%}" if human_available else "-"
    )
    lines = [
        f"# As One Run: {summary['run_id']}",
        "",
        f"Generated: `{summary['generated_at']}`",
        "",
        "## Outcomes",
        "",
        "| Metric | Model | Human baseline |",
        "|---|---:|---:|",
        f"| Games | {summary['games_complete']} | {human_games} |",
        f"| Wins/matches | {summary['matches']} | {human_won} |",
        (
            f"| Wins within 16 rounds | {summary['matches']} | "
            f"{human_won_cap} |"
        ),
        (
            f"| Match rate within 16 rounds | {summary['match_rate']:.1%} | "
            f"{human_cap_rate} |"
        ),
        (
            f"| Match rate | {summary['match_rate']:.1%} | "
            f"{human_rate} |"
        ),
        f"| Mean rounds | {summary['rounds_mean']:.2f} | - |",
        "",
        (
            "Human baseline uses the source status as recorded. "
            f"{human['in_progress']} source games remain in progress."
        ) if human_available else "Human baseline: not applicable.",
        "",
        "## Token spend",
        "",
        "| Metric | Value |",
        "|---|---:|",
        f"| LLM calls | {usage['calls']} |",
        f"| Prompt tokens | {usage['prompt_tokens']:,} |",
        f"| Cached prompt tokens | {usage['cached_tokens']:,} |",
        f"| Completion tokens | {usage['completion_tokens']:,} |",
        f"| Reasoning tokens | {usage['reasoning_tokens']:,} |",
        f"| Total tokens | {usage['total_tokens']:,} |",
        f"| Estimated cost | ${usage['estimated_cost_usd']:.6f} |",
        f"| Mean latency | {summary['latency_ms_mean']:.1f} ms |",
        f"| p95 latency | {summary['latency_ms_p95']:.1f} ms |",
        "",
    ]
    lines.extend(spend_lines(summary))
    lines.extend([
        "",
        "## Highest-cost games",
        "",
        "| Game | Pair | Rounds | Tokens | Cost |",
        "|---|---|---:|---:|---:|",
    ])
    for result in top_games:
        result_usage = result["usage"]
        compatible = compatible_result(result)
        initial = _result_initial_words(result)
        lines.append(
            f"| `{result['game_id']}` | {' / '.join(initial)} | "
            f"{compatible['compatible_total_rounds']} | "
            f"{result_usage['total_tokens']:,} | "
            f"${result_usage['estimated_cost_usd']:.6f} |"
        )
    lines.extend(pricing_lines(summary.get("pricing") or {}))
    return lines


def pricing_lines(pricing: dict) -> list[str]:
    if not any(pricing.values()):
        return ["", PRICING_NOTE, ""]
    lines = ["", "## Pricing", ""]
    for player in ("A", "B"):
        player_pricing = pricing.get(player) or {}
        if not player_pricing:
            continue
        lines.append(
            f"- Player {player}: {player_pricing['id']}: "
            f"${player_pricing['input_per_million']:.3f}/M input, "
            f"${player_pricing['cached_input_per_million']:.3f}/M cached, "
            f"${player_pricing['output_per_million']:.2f}/M output"
        )
    lines.append("")
    return lines


def write_report_files(run_dir: Path, summary: dict,
                       results: list[dict]) -> list[Path]:
    atomic_write_json(run_dir / "summary.json", summary)
    csv_path = run_dir / "per_game.csv"
    rows = [per_game_row(result) for result in results]
    with csv_path.open("w", newline="", encoding="utf-8") as target:
        writer = csv.DictWriter(
            target, fieldnames=list(rows[0]), lineterminator="\n",
        )
        writer.writeheader()
        writer.writerows(rows)
    report_path = run_dir / "report.md"
    report_path.write_text(
        "\n".join(report_lines(summary, results)),
        encoding="utf-8",
    )
    return [report_path, csv_path, run_dir / "summary.json"]


def report_run(args: argparse.Namespace) -> None:
    run_dir = Path(args.results_root).resolve() / args.run_id
    manifest_path = run_dir / "manifest.json"
    if not manifest_path.exists():
        raise RuntimeError(f"Missing manifest: {manifest_path}")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    limit = args.limit or manifest["dataset"]["count"]
    results = load_run_results(run_dir, limit)
    if not results:
        raise RuntimeError("No result records found")
    summary = build_summary(args.run_id, results)
    paths = write_report_files(run_dir, summary, results)
    print(summary)
    for path in paths:
        print(path)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    run = subparsers.add_parser("run")
    source = run.add_mutually_exclusive_group()
    source.add_argument("--pairs-file", default=str(DEFAULT_DATASET))
    source.add_argument(
        "--free-choice",
        action="store_true",
        help="Use deterministic free-choice slots instead of fixed pairs.",
    )
    run.add_argument("--results-root", default=str(DEFAULT_RESULTS_ROOT))
    run.add_argument("--run-id")
    run.add_argument("--stage-label", default="manual")
    run.add_argument("--limit", type=int, default=87)
    run.add_argument("--workers", type=int, default=1)
    run.add_argument("--rounds", type=int, default=16)
    run.add_argument("--temperature", type=float, default=1.0)
    run.add_argument("--max-tokens", type=int, default=DEFAULT_MAX_TOKENS)
    run.add_argument(
        "--reasoning-effort", choices=["none", "low", "high", "max"],
        default="none",
    )
    run.add_argument("--retries", type=int, default=3)
    run.add_argument("--invalid-retries", type=int, default=3)
    run.add_argument("--max-estimated-cost-usd", type=float, default=5.0)
    run.add_argument("--base-url", default=DEFAULT_BASE_URL)
    run.add_argument("--api-key")
    run.add_argument(
        "--players-config",
        help="JSON player-panel configuration for mixed providers.",
    )
    run.add_argument("--model", default=DEFAULT_MODEL)
    run.add_argument("--player-a-model")
    run.add_argument("--player-b-model")
    run.add_argument(
        "--player-a-policy", choices=["default", *ROLE_PROMPTS],
        default="default",
    )
    run.add_argument(
        "--player-b-policy", choices=["default", *ROLE_PROMPTS],
        default="default",
    )
    run.add_argument("--repetitions", type=int, default=1)
    run.add_argument(
        "--repetition-limit", type=int,
        help="Execute only this many of the frozen repetitions.",
    )
    run.set_defaults(handler=run_stage)
    report = subparsers.add_parser("report")
    report.add_argument("--results-root", default=str(DEFAULT_RESULTS_ROOT))
    report.add_argument("--run-id", required=True)
    report.add_argument("--limit", type=int)
    report.set_defaults(handler=report_run)
    return parser


def main() -> int:
    args = build_parser().parse_args()
    args.handler(args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
