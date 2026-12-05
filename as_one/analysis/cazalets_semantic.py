"""Extract Cazalets human games and analyze semantic trajectories."""

from __future__ import annotations

import argparse
import ast
import csv
import hashlib
import io
import json
import os
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE_COMMIT = "034c478f0db8d2e08d03ba4c93acf003008f6ab0"
SOURCE_URL = (
    "https://raw.githubusercontent.com/Finebouche/words_synch_challenge/"
    f"{SOURCE_COMMIT}/benchmark/analysis/data/games.csv"
)
DEFAULT_PACKET = (
    ROOT / "experiments/cazalets-2025/human-baseline/data/"
    "human-first-word-pairs.json"
)
DEFAULT_OUTPUT = (
    ROOT / "experiments/cazalets-2025/human-baseline/data/human-games.jsonl"
)
DEFAULT_MANIFEST = (
    ROOT / "experiments/cazalets-2025/human-baseline/data/"
    "human-games.manifest.json"
)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def read_source(path: Path | None, url: str) -> bytes:
    if path is not None:
        return path.read_bytes()
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "as-one-research/0.1"},
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read()


def parse_word_sequence(raw: str, label: str) -> list[str]:
    try:
        value = ast.literal_eval(raw)
    except (SyntaxError, ValueError) as error:
        raise ValueError(f"{label} is not a parseable list") from error
    if not isinstance(value, list):
        raise TypeError(f"{label} is not a list")
    if not value:
        raise ValueError(f"{label} is an empty list")
    words = []
    for item in value:
        if not isinstance(item, str):
            raise TypeError(f"{label} contains a non-string word")
        word = item.strip().lower()
        if not word:
            raise ValueError(f"{label} contains an empty word")
        words.append(word)
    return words


def extract_records(source: bytes, packet_path: Path) -> tuple[list[dict], dict]:
    source_hash = sha256_bytes(source)
    packet = json.loads(packet_path.read_text(encoding="utf-8"))
    packet_games = packet["pairs"]
    packet_by_id = {game["gameId"]: game for game in packet_games}
    reader = csv.DictReader(io.StringIO(source.decode("utf-8-sig")))
    records = []
    excluded_empty = 0
    excluded_other = 0
    for row in reader:
        if row["trueGameConfig"] != "human_vs_human" or row["language"] != "en":
            excluded_other += 1
            continue
        round_count = int(row["roundCount"])
        if round_count <= 0:
            excluded_empty += 1
            continue
        game_id = row["gameId"]
        player_a = parse_word_sequence(row["wordsPlayed1"], f"{game_id} player A")
        player_b = parse_word_sequence(row["wordsPlayed2"], f"{game_id} player B")
        if len(player_a) != round_count or len(player_b) != round_count:
            raise ValueError(
                f"{game_id} has sequence lengths {len(player_a)}/{len(player_b)} "
                f"but roundCount={round_count}"
            )
        records.append({
            "schema_version": 1,
            "game_id": game_id,
            "source_status": row["status"],
            "round_count": round_count,
            "language": row["language"],
            "player_a_words": player_a,
            "player_b_words": player_b,
        })
    records.sort(key=lambda game: game["game_id"])
    record_ids = {game["game_id"] for game in records}
    if len(records) != len(record_ids):
        raise ValueError("Duplicate game IDs after filtering")
    if record_ids != set(packet_by_id):
        missing = sorted(set(packet_by_id) - record_ids)
        extra = sorted(record_ids - set(packet_by_id))
        raise ValueError(f"Game set mismatch; missing={missing}, extra={extra}")
    for game in records:
        packet_game = packet_by_id[game["game_id"]]
        expected = (
            packet_game["player1_first"].strip().lower(),
            packet_game["player2_first"].strip().lower(),
        )
        actual = (
            game["player_a_words"][0],
            game["player_b_words"][0],
        )
        if actual != expected:
            raise ValueError(
                f"{game['game_id']} first words {actual} != packet {expected}"
            )
    validation = {
        "source_sha256": source_hash,
        "packet_sha256": sha256_file(packet_path),
        "source_rows": len(records) + excluded_empty + excluded_other,
        "included_games": len(records),
        "excluded_empty_rounds": excluded_empty,
        "excluded_non_human_or_non_english": excluded_other,
        "schema_valid": True,
        "packet_game_ids_match": True,
        "first_words_match": True,
        "participant_identifiers_removed": True,
    }
    return records, validation


def atomic_write_json(path: Path, value: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(dir=path.parent, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as target:
            json.dump(value, target, indent=2, sort_keys=True)
            target.write("\n")
        os.replace(temporary, path)
    except BaseException:
        try:
            os.unlink(temporary)
        except OSError:
            pass
        raise


def atomic_write_jsonl(path: Path, records: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(dir=path.parent, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as target:
            for record in records:
                target.write(json.dumps(record, sort_keys=True))
                target.write("\n")
        os.replace(temporary, path)
    except BaseException:
        try:
            os.unlink(temporary)
        except OSError:
            pass
        raise


def extract_command(args: argparse.Namespace) -> int:
    source = read_source(Path(args.source_csv) if args.source_csv else None,
                         args.source_url)
    records, validation = extract_records(source, Path(args.packet))
    manifest = {
        "schema_version": 1,
        "source_commit": SOURCE_COMMIT,
        "source_url": args.source_url,
        **validation,
        "filters": {
            "trueGameConfig": "human_vs_human",
            "language": "en",
            "round_count": "> 0",
        },
        "output": str(Path(args.output).resolve().relative_to(ROOT)),
    }
    atomic_write_jsonl(Path(args.output), records)
    atomic_write_json(Path(args.manifest), manifest)
    print(json.dumps(validation, indent=2))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    extract = subparsers.add_parser("extract")
    extract.add_argument("--source-csv")
    extract.add_argument("--source-url", default=SOURCE_URL)
    extract.add_argument("--packet", default=str(DEFAULT_PACKET))
    extract.add_argument("--output", default=str(DEFAULT_OUTPUT))
    extract.add_argument("--manifest", default=str(DEFAULT_MANIFEST))
    extract.set_defaults(handler=extract_command)
    return parser


def main() -> int:
    args = build_parser().parse_args()
    return args.handler(args)


if __name__ == "__main__":
    raise SystemExit(main())
