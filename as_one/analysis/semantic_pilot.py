"""Allocate deterministic held-out starting pairs for the semantic pilot."""

from __future__ import annotations

import argparse
import hashlib
import json
from collections import defaultdict
from pathlib import Path

from as_one.analysis.cazalets_semantic import (
    DEFAULT_HUMAN_BOT_OUTPUT,
    DEFAULT_HUMAN_GAMES,
    atomic_write_json,
    read_jsonl,
    sha256_file,
)

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_OUTPUT = (
    ROOT / "experiments/cazalets-2025/model-replications/"
    "semantic-style-pilot/data/pilot-pairs.json"
)
DEFAULT_MANIFEST = (
    ROOT / "experiments/cazalets-2025/model-replications/"
    "semantic-style-pilot/data/pilot-pairs.manifest.json"
)
ALLOCATION_VERSION = "semantic-dyad-v1"
PER_STRATUM = 16


def canonical_pair(record: dict) -> tuple[str, str]:
    return (
        record["player_a_words"][0],
        record["player_b_words"][0],
    )


def deduplicate_records(records: list[dict]) -> list[dict]:
    """Keep one deterministic source game for each canonical start pair."""
    representative = {}
    for record in records:
        pair = canonical_pair(record)
        existing = representative.get(pair)
        if existing is None or record["game_id"] < existing["game_id"]:
            representative[pair] = record
    return list(representative.values())


def pair_hash(record: dict) -> str:
    pair = canonical_pair(record)
    payload = (
        f"{ALLOCATION_VERSION}|{record['visibility']}|"
        f"{pair[0]}\t{pair[1]}"
    )
    return hashlib.sha256(payload.encode()).hexdigest()


def select_pairs(
    records: list[dict], excluded: set[tuple[str, str]],
    per_stratum: int = PER_STRATUM,
) -> tuple[list[dict], dict]:
    unique = deduplicate_records(records)
    eligible = [
        record for record in unique
        if canonical_pair(record) not in excluded
    ]
    grouped = defaultdict(list)
    for record in eligible:
        grouped[record["visibility"]].append(record)
    selected = []
    reserved = {}
    for visibility in ("bot_shown", "human_shown"):
        ranked = sorted(grouped[visibility], key=pair_hash)
        if len(ranked) < per_stratum:
            raise ValueError(
                f"Only {len(ranked)} eligible {visibility} pairs"
            )
        selected.extend(ranked[:per_stratum])
        reserved[visibility] = len(ranked) - per_stratum
    total_unique = len(unique)
    selected_ids = {record["game_id"] for record in selected}
    return selected, {
        "allocation_version": ALLOCATION_VERSION,
        "source_games": len(records),
        "deduplicated_pairs": total_unique,
        "excluded_existing_human_pairs": len(
            {canonical_pair(record) for record in records} & excluded
        ),
        "selected_pairs": len(selected),
        "selected_unique_pairs": len({
            canonical_pair(record) for record in selected
        }),
        "selected_source_games": len(selected_ids),
        "reserved_pairs_by_visibility": reserved,
        "visibility_counts": {
            visibility: sum(
                record["visibility"] == visibility for record in selected
            )
            for visibility in ("bot_shown", "human_shown")
        },
    }


def build_dataset(selected: list[dict]) -> dict:
    selected = sorted(selected, key=pair_hash)
    return {
        "schema_version": 1,
        "allocation_version": ALLOCATION_VERSION,
        "note": (
            "Held-out human-GPT-4o starting pairs, ordered by the "
            "semantic-dyad-v1 hash for provenance. The runner ranks by "
            "gameId as usual."
        ),
        "roundCount": 16,
        "pairs": [
            {
                "gameId": record["game_id"],
                "player1_first": record["player_a_words"][0],
                "player2_first": record["player_b_words"][0],
                "roundCount": 16,
                "status": "pilot",
                "source_round_count": record["sequence_length"],
                "visibility": record["visibility"],
                "selection_hash": pair_hash(record),
            }
            for record in selected
        ],
    }


def allocate(args: argparse.Namespace) -> int:
    human_bot_path = Path(args.human_bot)
    human_path = Path(args.human_human)
    human_bot = read_jsonl(human_bot_path)
    human = read_jsonl(human_path)
    excluded = {
        (
            record["player_a_words"][0],
            record["player_b_words"][0],
        )
        for record in human
    }
    selected, summary = select_pairs(
        human_bot, excluded, args.per_stratum,
    )
    dataset = build_dataset(selected)
    output = Path(args.output)
    atomic_write_json(output, dataset)
    manifest = {
        "schema_version": 1,
        "created_from": {
            "human_bot": {
                "path": str(human_bot_path.resolve().relative_to(ROOT)),
                "sha256": sha256_file(human_bot_path),
            },
            "human_human": {
                "path": str(human_path.resolve().relative_to(ROOT)),
                "sha256": sha256_file(human_path),
            },
        },
        **summary,
        "selection_rule": (
            "Deduplicate canonical pairs by minimum source gameId; remove "
            "human-human pairs; group by visibility; sort by SHA-256 of "
            "semantic-dyad-v1|visibility|word_a<TAB>word_b; take prefix."
        ),
        "output": str(output.resolve().relative_to(ROOT)),
        "selected": [
            {
                "game_id": record["game_id"],
                "player_a": canonical_pair(record)[0],
                "player_b": canonical_pair(record)[1],
                "visibility": record["visibility"],
                "selection_hash": pair_hash(record),
            }
            for record in sorted(selected, key=pair_hash)
        ],
    }
    atomic_write_json(Path(args.manifest), manifest)
    print(json.dumps(summary, indent=2))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--human-bot", default=str(DEFAULT_HUMAN_BOT_OUTPUT))
    parser.add_argument("--human-human", default=str(DEFAULT_HUMAN_GAMES))
    parser.add_argument("--output", default=str(DEFAULT_OUTPUT))
    parser.add_argument("--manifest", default=str(DEFAULT_MANIFEST))
    parser.add_argument("--per-stratum", type=int, default=PER_STRATUM)
    return parser


def main() -> int:
    return allocate(build_parser().parse_args())


if __name__ == "__main__":
    raise SystemExit(main())
