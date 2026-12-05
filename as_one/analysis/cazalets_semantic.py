"""Extract Cazalets human games and analyze semantic trajectories."""

from __future__ import annotations

import argparse
import ast
import csv
import hashlib
import io
import json
import os
import random
import tempfile
import urllib.request
from collections import defaultdict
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
DEFAULT_HUMAN_GAMES = (
    ROOT / "experiments/cazalets-2025/human-baseline/data/human-games.jsonl"
)
DEFAULT_HUMAN_BOT_OUTPUT = (
    ROOT / "experiments/cazalets-2025/human-baseline/data/"
    "human-bot-games.jsonl"
)
DEFAULT_HUMAN_BOT_MANIFEST = (
    ROOT / "experiments/cazalets-2025/human-baseline/data/"
    "human-bot-games.manifest.json"
)
DEFAULT_MODEL_RUN = (
    ROOT / "experiments/cazalets-2025/model-replications/"
    "deepseek-v4.1-flash-r16-t1-reasoning-none/runs/"
    "cazalets-deepseek-v4-1-flash-r16-t1.0-89ba163a-ae0fc9a6"
)
DEFAULT_ANALYSIS_DIR = (
    ROOT / "experiments/cazalets-2025/analysis/semantic-trajectories"
)
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
EMBEDDING_REVISION = "1110a243fdf4706b3f48f1d95db1a4f5529b4d41"
DEFAULT_SEED = 20251205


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


def _human_bot_visibility(row: dict) -> str:
    config = row["gameConfigPlayer1"]
    if config.endswith("(bot_shown)"):
        return "bot_shown"
    if config.endswith("(human_shown)"):
        return "human_shown"
    raise ValueError(f"{row['gameId']} has unknown visibility: {config}")


def _parse_human_bot_row(row: dict) -> dict:
    game_id = row["gameId"]
    source_round_count = int(row["roundCount"])
    player_a = parse_word_sequence(
        row["wordsPlayed1"], f"{game_id} human",
    )
    player_b = parse_word_sequence(
        row["wordsPlayed2"], f"{game_id} bot",
    )
    if len(player_a) != len(player_b):
        raise ValueError(
            f"{game_id} sequence lengths differ: "
            f"{len(player_a)}/{len(player_b)}"
        )
    if not row["botId"]:
        raise ValueError(f"{game_id} is human_vs_bot without botId")
    terminal_equal = player_a[-1] == player_b[-1]
    if terminal_equal != (row["status"] == "won"):
        raise ValueError(
            f"{game_id} terminal equality disagrees with "
            f"status={row['status']}"
        )
    return {
        "schema_version": 1,
        "game_id": game_id,
        "source_status": row["status"],
        "source_round_count": source_round_count,
        "sequence_length": len(player_a),
        "language": row["language"],
        "bot_id": row["botId"],
        "visibility": _human_bot_visibility(row),
        "player_a_words": player_a,
        "player_b_words": player_b,
    }


def extract_human_bot_records(source: bytes) -> tuple[list[dict], dict]:
    """Extract paired human-GPT-4o sequences without private fields."""
    reader = csv.DictReader(io.StringIO(source.decode("utf-8-sig")))
    records = []
    excluded_empty = 0
    excluded_other = 0
    round_count_mismatches = []
    for row in reader:
        if row["trueGameConfig"] != "human_vs_bot" or row["language"] != "en":
            excluded_other += 1
            continue
        if int(row["roundCount"]) <= 0:
            excluded_empty += 1
            continue
        record = _parse_human_bot_row(row)
        if record["sequence_length"] != record["source_round_count"]:
            round_count_mismatches.append({
                "game_id": record["game_id"],
                "source_round_count": record["source_round_count"],
                "sequence_length": record["sequence_length"],
            })
        records.append(record)
    records.sort(key=lambda game: game["game_id"])
    game_ids = [game["game_id"] for game in records]
    if len(game_ids) != len(set(game_ids)):
        raise ValueError("Duplicate human-bot game IDs")
    validation = {
        "source_sha256": sha256_bytes(source),
        "source_rows": len(records) + excluded_empty + excluded_other,
        "included_games": len(records),
        "excluded_empty_rounds": excluded_empty,
        "excluded_non_human_bot_or_non_english": excluded_other,
        "round_count_mismatches": round_count_mismatches,
        "schema_valid": True,
        "terminal_equality_valid": True,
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


def atomic_write_csv(path: Path, rows: list[dict]) -> None:
    if not rows:
        raise ValueError(f"Cannot write empty CSV: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(dir=path.parent, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", newline="", encoding="utf-8") as target:
            writer = csv.DictWriter(
                target, fieldnames=list(rows[0]), lineterminator="\n",
            )
            writer.writeheader()
            writer.writerows(rows)
        os.replace(temporary, path)
    except BaseException:
        try:
            os.unlink(temporary)
        except OSError:
            pass
        raise


def read_jsonl(path: Path) -> list[dict]:
    records = [
        json.loads(line)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    if not records:
        raise ValueError(f"No records in {path}")
    return records


def human_sequences(path: Path) -> dict[str, dict]:
    sequences = {}
    for record in read_jsonl(path):
        pairs = list(zip(
            record["player_a_words"],
            record["player_b_words"],
            strict=True,
        ))
        sequences[record["game_id"]] = {
            "status": record["source_status"],
            "source_round_count": record["round_count"],
            "pairs": pairs,
        }
    return sequences


def model_sequences(run_dir: Path) -> dict[str, dict]:
    manifest = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
    sequences = {}
    for path in sorted((run_dir / "results").glob("*.json")):
        result = json.loads(path.read_text(encoding="utf-8"))
        pairs = [tuple(result["starting_pair"])]
        pairs.extend(
            (round_row["a_word"], round_row["b_word"])
            for round_row in result["rounds"]
        )
        sequences[result["game_id"]] = {
            "status": result["status"],
            "source_round_count": result["source_round_count"],
            "pairs": pairs,
        }
    return manifest["run_id"], manifest, sequences


def unique_words(sequences: list[dict]) -> list[str]:
    words = {
        word
        for sequence in sequences
        for pair in sequence["pairs"]
        for word in pair
    }
    return sorted(words)


def embed_words(model, words: list[str]):
    import numpy as np  # noqa: PLC0415 - optional analysis dependency

    vectors = model.encode(
        words,
        batch_size=64,
        show_progress_bar=False,
        convert_to_numpy=True,
        normalize_embeddings=True,
    )
    return np.asarray(vectors, dtype=float), {word: i for i, word in enumerate(words)}


def analyze_sequence(sequence: dict, vectors, word_index: dict) -> tuple[dict, dict]:
    import numpy as np  # noqa: PLC0415 - optional analysis dependency

    from as_one.analysis.semantic import (  # noqa: PLC0415
        balancing_distances,
        mirroring_distances,
        pair_distances,
        summarize_trajectory,
        zero_exact_match_distances,
    )  # noqa: PLC0415 - optional analysis dependency

    player_a = np.stack([vectors[word_index[pair[0]]] for pair in sequence["pairs"]])
    player_b = np.stack([vectors[word_index[pair[1]]] for pair in sequence["pairs"]])
    distances = zero_exact_match_distances(
        sequence["pairs"], pair_distances(player_a, player_b),
    )
    mirror_a, mirror_b = mirroring_distances(player_a, player_b)
    balance_a, balance_b = balancing_distances(player_a, player_b)
    summary = summarize_trajectory(
        distances, mirror_a, mirror_b, balance_a, balance_b,
    )
    trajectory = {
        "distances": distances,
        "mirroring_a": mirror_a,
        "mirroring_b": mirror_b,
        "balancing_a": balance_a,
        "balancing_b": balance_b,
    }
    return summary, trajectory


def trajectory_rows(game_id: str, population: str, sequence: dict,
                    trajectory: dict) -> list[dict]:
    distances = trajectory["distances"]
    rows = []
    for index, ((word_a, word_b), distance) in enumerate(
        zip(sequence["pairs"], distances, strict=True), start=1
    ):
        lagged = index - 2
        rows.append({
            "game_id": game_id,
            "population": population,
            "round_index": index,
            "player_a_word": word_a,
            "player_b_word": word_b,
            "distance": float(distance),
            "mirroring_a": (
                float(trajectory["mirroring_a"][lagged]) if lagged >= 0 else ""
            ),
            "mirroring_b": (
                float(trajectory["mirroring_b"][lagged]) if lagged >= 0 else ""
            ),
            "balancing_a": (
                float(trajectory["balancing_a"][lagged]) if lagged >= 0 else ""
            ),
            "balancing_b": (
                float(trajectory["balancing_b"][lagged]) if lagged >= 0 else ""
            ),
        })
    return rows


def shuffle_null(sequence: dict, vectors, word_index: dict,
                 repetitions: int, seed: int) -> dict:
    import numpy as np  # noqa: PLC0415 - optional analysis dependency

    from as_one.analysis.semantic import pair_distances  # noqa: PLC0415

    rng = random.Random(seed)
    player_a = np.stack([
        vectors[word_index[pair[0]]] for pair in sequence["pairs"]
    ])
    player_b = np.stack([
        vectors[word_index[pair[1]]] for pair in sequence["pairs"]
    ])
    null_means = []
    for _ in range(repetitions):
        order = list(range(len(player_b)))
        rng.shuffle(order)
        shuffled = pair_distances(player_a, player_b[order])
        null_means.append(float(shuffled.mean()))
    return {
        "shuffle_repetitions": repetitions,
        "observed_mean_distance": float(pair_distances(
            player_a, player_b,
        ).mean()),
        "null_mean_distance": float(np.mean(null_means)),
        "null_sd_distance": float(np.std(null_means, ddof=1)),
    }


def model_metric_rows(
    sequences: dict[str, dict],
    population: str,
    vectors,
    word_index: dict,
    seed: int,
    shuffle_repetitions: int,
) -> tuple[list[dict], list[dict], list[dict], dict[str, list[float]]]:
    metrics = []
    trajectories = []
    shuffle_rows = []
    distances_by_game = {}
    for game_id, sequence in sorted(sequences.items()):
        summary, trajectory = analyze_sequence(sequence, vectors, word_index)
        metrics.append({
            "population": population,
            "game_id": game_id,
            "status": sequence["status"],
            "source_round_count": sequence["source_round_count"],
            **summary,
        })
        trajectories.extend(
            trajectory_rows(game_id, population, sequence, trajectory)
        )
        game_seed = seed + int(
            hashlib.sha256(game_id.encode()).hexdigest()[:8], 16
        )
        shuffle_rows.append({
            "population": population,
            "game_id": game_id,
            **shuffle_null(
                sequence, vectors, word_index,
                shuffle_repetitions, game_seed,
            ),
        })
        distances_by_game[game_id] = [
            float(value) for value in trajectory["distances"]
        ]
    return metrics, trajectories, shuffle_rows, distances_by_game


def comparison_rows(human_metrics: list[dict],
                    model_metrics: list[dict]) -> list[dict]:
    human = {row["game_id"]: row for row in human_metrics}
    model = {row["game_id"]: row for row in model_metrics}
    fields = [
        "rounds", "initial_distance", "mean_distance", "terminal_distance",
        "normalized_reduction", "mirroring_a_mean", "mirroring_b_mean",
        "balancing_a_mean", "balancing_b_mean",
    ]
    rows = []
    for game_id in sorted(human):
        row = {"game_id": game_id}
        for field in fields:
            row[f"human_{field}"] = human[game_id][field]
            row[f"deepseek_{field}"] = model[game_id][field]
        row["human_status"] = human[game_id]["status"]
        row["deepseek_status"] = model[game_id]["status"]
        rows.append(row)
    return rows


def bootstrap_rows(metrics: list[dict], seed: int,
                   repetitions: int) -> list[dict]:
    import numpy as np  # noqa: PLC0415 - optional analysis dependency

    from as_one.analysis.semantic import bootstrap_ci  # noqa: PLC0415

    grouped = defaultdict(list)
    for row in metrics:
        grouped[row["population"]].append(row)
    rng = np.random.default_rng(seed)
    fields = [
        "rounds", "initial_distance", "mean_distance", "terminal_distance",
        "normalized_reduction", "mirroring_a_mean", "mirroring_b_mean",
        "balancing_a_mean", "balancing_b_mean",
    ]
    rows = []
    for population, population_rows in sorted(grouped.items()):
        for field in fields:
            values = [
                float(row[field]) for row in population_rows
                if np.isfinite(float(row[field]))
            ]
            if not values:
                continue
            low, high = bootstrap_ci(values, rng, repetitions)
            rows.append({
                "population": population,
                "metric": field,
                "mean": float(np.mean(values)),
                "median": float(np.median(values)),
                "ci_low": low,
                "ci_high": high,
                "n": len(values),
            })
    return rows


def fixed_round_summary(trajectory_rows_: list[dict]) -> dict:
    grouped = defaultdict(list)
    for row in trajectory_rows_:
        round_index = int(row["round_index"])
        if round_index <= 16:
            grouped[(row["population"], round_index)].append(
                float(row["distance"])
            )
    summary = defaultdict(dict)
    for (population, round_index), values in grouped.items():
        summary[population][round_index] = {
            "median": float(sorted(values)[len(values) // 2]),
            "n": len(values),
        }
    return dict(summary)


def normalized_trajectories(
    distances_by_population: dict[str, dict[str, list[float]]],
) -> dict[str, list]:
    import numpy as np  # noqa: PLC0415 - optional analysis dependency

    from as_one.analysis.semantic import interpolate_trajectory  # noqa: PLC0415

    output = {}
    for population, games in distances_by_population.items():
        output[population] = [
            interpolate_trajectory(np.asarray(distances, dtype=float))
            for distances in games.values()
        ]
    return output


def clean_generated_text(path: Path) -> None:
    lines = path.read_text(encoding="utf-8").splitlines()
    path.write_text("\n".join(line.rstrip() for line in lines) + "\n", encoding="utf-8")


def write_plots(
    trajectory_rows_: list[dict],
    distances_by_population: dict[str, dict[str, list[float]]],
    output_dir: Path,
) -> list[Path]:
    import matplotlib  # noqa: PLC0415

    matplotlib.use("Agg")
    matplotlib.rcParams["svg.hashsalt"] = "as-one-semantic"
    import matplotlib.pyplot as plt  # noqa: PLC0415
    import numpy as np  # noqa: PLC0415

    output_dir.mkdir(parents=True, exist_ok=True)
    colors = {"human": "#2563eb", "deepseek": "#d97706"}
    fixed = fixed_round_summary(trajectory_rows_)
    fixed_path = output_dir / "fixed-round-distance.svg"
    fig, axis = plt.subplots(figsize=(8, 4.8))
    for population in sorted(fixed):
        rounds = sorted(fixed[population])
        medians = [fixed[population][r]["median"] for r in rounds]
        axis.plot(
            rounds, medians, marker="o", linewidth=2,
            color=colors.get(population), label=population,
        )
    axis.set(xlabel="Played round", ylabel="Cosine distance",
             title="Word-pair semantic distance by round")
    axis.grid(alpha=0.25)
    axis.legend()
    fig.tight_layout()
    fig.savefig(fixed_path, format="svg", metadata={"Date": None})
    clean_generated_text(fixed_path)
    plt.close(fig)

    normalized_path = output_dir / "normalized-distance.svg"
    normalized = normalized_trajectories(distances_by_population)
    x = np.linspace(0, 1, 11)
    fig, axis = plt.subplots(figsize=(8, 4.8))
    for population in sorted(normalized):
        values = np.stack(normalized[population])
        median = np.median(values, axis=0)
        q25 = np.quantile(values, 0.25, axis=0)
        q75 = np.quantile(values, 0.75, axis=0)
        color = colors.get(population)
        axis.plot(x, median, linewidth=2, color=color, label=population)
        axis.fill_between(x, q25, q75, color=color, alpha=0.14)
    axis.set(xlabel="Normalized game time", ylabel="Cosine distance",
             title="Semantic distance by normalized game time")
    axis.grid(alpha=0.25)
    axis.legend()
    fig.tight_layout()
    fig.savefig(normalized_path, format="svg", metadata={"Date": None})
    clean_generated_text(normalized_path)
    plt.close(fig)
    return [fixed_path, normalized_path]


def write_report(
    output_path: Path,
    manifest: dict,
    metrics: list[dict],
    bootstrap: list[dict],
    shuffle_control: list[dict],
) -> None:
    counts = {
        population: sum(row["population"] == population for row in metrics)
        for population in ("human", "deepseek")
    }
    lines = [
        "# Exploratory Cazalets Semantic Trajectories",
        "",
        f"Embedding model: `{EMBEDDING_MODEL}`",
        f"Revision: `{EMBEDDING_REVISION}`",
        f"Human games: {counts.get('human', 0)}",
        f"DeepSeek games: {counts.get('deepseek', 0)}",
        "",
        ("This analysis is exploratory and descriptive. "
        "Semantic distance is not treated as a validated performance metric."),
        "",
        "## Bootstrap summaries",
        "",
        "| Population | Metric | Mean | Median | 95% CI |",
        "|---|---|---:|---:|---:|",
    ]
    for row in bootstrap:
        lines.append(
            f"| {row['population']} | {row['metric']} | "
            f"{row['mean']:.4f} | {row['median']:.4f} | "
            f"[{row['ci_low']:.4f}, {row['ci_high']:.4f}] |"
        )
    null_means = {
        population: sum(
            row["null_mean_distance"]
            for row in shuffle_control
            if row["population"] == population
        ) / counts[population]
        for population in counts
    }
    lines.extend([
        "",
        "## Shuffled-partner controls",
        "",
        f"Human null mean distance: {null_means['human']:.4f}",
        "",
        f"DeepSeek null mean distance: {null_means['deepseek']:.4f}",
        "",
        "Interpretation and metric recommendation are added in D0.3.",
        "",
        (f"Seed: `{manifest['seed']}`. "
        f"Shuffle repetitions: {manifest['shuffle_repetitions']}. "
        f"Bootstrap repetitions: {manifest['bootstrap_repetitions']}."),
        "",
    ])
    output_path.write_text("\n".join(lines), encoding="utf-8")


def analyze_command(args: argparse.Namespace) -> int:
    from sentence_transformers import SentenceTransformer  # noqa: PLC0415

    human_path = Path(args.human_games)
    run_dir = Path(args.run_dir)
    output_dir = Path(args.output_dir)
    human = human_sequences(human_path)
    run_id, run_manifest, deepseek = model_sequences(run_dir)
    if set(human) != set(deepseek):
        raise ValueError("Human and DeepSeek game IDs do not match")
    model = SentenceTransformer(
        EMBEDDING_MODEL,
        revision=EMBEDDING_REVISION,
        local_files_only=True,
        device="cpu",
    )
    words = unique_words(list(human.values()) + list(deepseek.values()))
    vectors, word_index = embed_words(model, words)
    human_metrics, human_trajectory, human_null, human_distances = model_metric_rows(
        human, "human", vectors, word_index, args.seed,
        args.shuffle_repetitions,
    )
    model_metrics, model_trajectory, model_null, model_distances = model_metric_rows(
        deepseek, "deepseek", vectors, word_index, args.seed,
        args.shuffle_repetitions,
    )
    metrics = human_metrics + model_metrics
    trajectories = human_trajectory + model_trajectory
    shuffle_control = human_null + model_null
    bootstrap = bootstrap_rows(metrics, args.seed, args.bootstrap_repetitions)
    comparison = comparison_rows(human_metrics, model_metrics)
    manifest = {
        "schema_version": 1,
        "source_commit": SOURCE_COMMIT,
        "human_data": str(human_path.resolve().relative_to(ROOT)),
        "human_data_sha256": sha256_file(human_path),
        "deepseek_run_id": run_id,
        "deepseek_manifest_sha256": sha256_file(run_dir / "manifest.json"),
        "deepseek_config": run_manifest["config"],
        "embedding_model": EMBEDDING_MODEL,
        "embedding_revision": EMBEDDING_REVISION,
        "embedding_dimension": model.get_sentence_embedding_dimension(),
        "seed": args.seed,
        "shuffle_repetitions": args.shuffle_repetitions,
        "bootstrap_repetitions": args.bootstrap_repetitions,
        "human_games": len(human),
        "deepseek_games": len(deepseek),
        "unique_words": len(words),
        "fixed_round_plot_limit": 16,
        "normalized_trajectory_points": 11,
    }
    output_dir.mkdir(parents=True, exist_ok=True)
    atomic_write_csv(output_dir / "trajectories.csv", trajectories)
    atomic_write_csv(output_dir / "game_metrics.csv", metrics)
    atomic_write_csv(output_dir / "human_deepseek_comparison.csv", comparison)
    atomic_write_csv(output_dir / "shuffle_null.csv", shuffle_control)
    atomic_write_csv(output_dir / "bootstrap_ci.csv", bootstrap)
    plots = write_plots(
        trajectories,
        {"human": human_distances, "deepseek": model_distances},
        output_dir,
    )
    manifest["plots"] = [path.name for path in plots]
    atomic_write_json(output_dir / "config.json", manifest)
    write_report(
        output_dir / "report.md", manifest, metrics, bootstrap, shuffle_control,
    )
    print(json.dumps(manifest, indent=2))
    return 0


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


def extract_human_bot_command(args: argparse.Namespace) -> int:
    source = read_source(
        Path(args.source_csv) if args.source_csv else None,
        args.source_url,
    )
    records, validation = extract_human_bot_records(source)
    manifest = {
        "schema_version": 1,
        "source_commit": SOURCE_COMMIT,
        "source_url": args.source_url,
        **validation,
        "filters": {
            "trueGameConfig": "human_vs_bot",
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
    human_bot = subparsers.add_parser("extract-human-bot")
    human_bot.add_argument("--source-csv")
    human_bot.add_argument("--source-url", default=SOURCE_URL)
    human_bot.add_argument("--output", default=str(DEFAULT_HUMAN_BOT_OUTPUT))
    human_bot.add_argument(
        "--manifest", default=str(DEFAULT_HUMAN_BOT_MANIFEST),
    )
    human_bot.set_defaults(handler=extract_human_bot_command)
    analyze = subparsers.add_parser("analyze")
    analyze.add_argument("--human-games", default=str(DEFAULT_HUMAN_GAMES))
    analyze.add_argument("--run-dir", default=str(DEFAULT_MODEL_RUN))
    analyze.add_argument("--output-dir", default=str(DEFAULT_ANALYSIS_DIR))
    analyze.add_argument("--seed", type=int, default=DEFAULT_SEED)
    analyze.add_argument("--shuffle-repetitions", type=int, default=100)
    analyze.add_argument("--bootstrap-repetitions", type=int, default=1000)
    analyze.set_defaults(handler=analyze_command)
    return parser


def main() -> int:
    args = build_parser().parse_args()
    return args.handler(args)


if __name__ == "__main__":
    raise SystemExit(main())
