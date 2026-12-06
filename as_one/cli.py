#!/usr/bin/env python3
"""Run one live game of As One between two players.

Examples:
    # OLLAMA_API_KEY is loaded from the project .env
    python -m as_one.cli --pair dog,cat --out live-game-dog-cat.md
    python -m as_one.cli --free --out live-game-free-1.md
    python -m as_one.cli --pair cake,dog --player-b human --out live-game-human.md
    python -m as_one.cli --pair dog,cat --base-url https://api.openai.com/v1 \
        --player-a-model gpt-4o-mini --player-b-model gpt-4o-mini

The markdown file is rewritten after every round, so you can watch
it live. The API key comes from the environment or the project .env.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from as_one import Game
from as_one.config import (
    DEFAULT_BASE_URL,
    DEFAULT_MODEL,
    load_env_file,
    resolve_api_key,
)
from as_one.players import DEFAULT_MAX_TOKENS, HumanPlayer, LLMPlayer


def parse_starting_pair(value: str | None) -> tuple[str, str] | None:
    if not value:
        return None
    parts = [part.strip().lower() for part in value.split(",")]
    if len(parts) != 2 or not all(parts):
        sys.exit('--pair takes exactly two words, e.g. "dog,cat".')
    return (parts[0], parts[1])


def build_player(kind: str, model: str, extra_system: str,
                 base_url: str, api_key: str, temperature: float,
                 max_tokens: int, reasoning_effort: str | None,
                 name: str):
    if kind == "human":
        return HumanPlayer(name)
    return LLMPlayer(
        base_url=base_url,
        api_key=api_key,
        model=model,
        extra_system=extra_system,
        temperature=temperature,
        max_tokens=max_tokens,
        reasoning_effort=reasoning_effort,
    )


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description=__doc__)
    group = p.add_mutually_exclusive_group(required=True)
    group.add_argument("--pair", help='Starting pair, e.g. "dog,cat".')
    group.add_argument("--free", action="store_true",
                       help="Free choice: each player picks its own "
                            "first word.")
    p.add_argument("--rounds", type=int, default=10,
                   help="Cap on total source rounds, including fixed "
                        "starting words (default 10).")
    p.add_argument("--base-url", default=DEFAULT_BASE_URL,
                   help="OpenAI-compatible chat completions endpoint "
                        f"(default: {DEFAULT_BASE_URL}).")
    p.add_argument("--api-key", default=None,
                   help="API key (prefer the matching environment "
                        "variable or project .env).")
    p.add_argument("--player-a-model", default=DEFAULT_MODEL)
    p.add_argument("--player-b-model", default=DEFAULT_MODEL)
    p.add_argument("--player-a-system", default="",
                   help="Extra system-prompt text for player A.")
    p.add_argument("--player-b-system", default="",
                   help="Extra system-prompt text for player B.")
    p.add_argument("--player-a", default="llm",
                   choices=["llm", "human"])
    p.add_argument("--player-b", default="llm",
                   choices=["llm", "human"])
    p.add_argument("--temperature", type=float, default=0.0,
                   help="0 is greedy/deterministic (default).")
    p.add_argument("--max-tokens", type=int, default=DEFAULT_MAX_TOKENS,
                   help="Trials need room to reason before the word; "
                        f"default {DEFAULT_MAX_TOKENS}.")
    p.add_argument(
        "--reasoning-effort", choices=["none", "low", "high", "max"],
        default=None,
    )
    p.add_argument("--out", default="live-game.md",
                   help="Markdown file, rewritten after every round.")
    return p


def main() -> int:
    args = build_parser().parse_args()

    load_env_file(Path(__file__).resolve().parents[1] / ".env")
    starting_pair = parse_starting_pair(args.pair)

    api_key = resolve_api_key(args.api_key, args.base_url)
    player_a = build_player(args.player_a, args.player_a_model,
                            args.player_a_system, args.base_url,
                            api_key, args.temperature,
                            args.max_tokens, args.reasoning_effort,
                            "Player A")
    player_b = build_player(args.player_b, args.player_b_model,
                            args.player_b_system, args.base_url,
                            api_key, args.temperature,
                            args.max_tokens, args.reasoning_effort,
                            "Player B")

    if starting_pair:
        title = f"Live As One game: {starting_pair[0]} vs {starting_pair[1]}"
    else:
        title = "Live As One game: free choice"
    game = Game(starting_pair=starting_pair, round_cap=args.rounds)
    game.write_markdown(args.out, title)

    if starting_pair:
        print(f"Starting pair: {starting_pair[0]} vs {starting_pair[1]}")
    else:
        print("Free choice: each player picks their own first word.")
    print(f"Round cap: {args.rounds}. Writing to {args.out}")

    while not game.matched and game.total_rounds < args.rounds:
        # Simultaneous moves: one snapshot, given to both players.
        # Neither sees the other's current word.
        snapshot = game.snapshot()
        a_word = player_a(snapshot)
        b_word = player_b(snapshot)
        rnd = game.record_round(a_word, b_word)
        game.write_markdown(args.out, title)
        status = "MATCH" if rnd.matched else "no"
        a_show = rnd.a_word + ("" if rnd.a_valid else " (invalid)")
        b_show = rnd.b_word + ("" if rnd.b_valid else " (invalid)")
        print(f"Round {rnd.number}: A={a_show}  B={b_show}  {status}")

    if game.matched:
        print(f'Matched on "{game.matching_word}" in '
              f"{game.total_rounds} total rounds "
              f"({game.played_rounds} played).")
    else:
        print(f"No match in {args.rounds} total rounds. Draw.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
