"""Analyze semantic convergence style across human and model dyads."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path

import numpy as np

from as_one.analysis.cazalets_semantic import (
    DEFAULT_HUMAN_BOT_OUTPUT,
    DEFAULT_HUMAN_GAMES,
    DEFAULT_MODEL_RUN,
    atomic_write_csv,
    atomic_write_json,
    read_jsonl,
)
from as_one.analysis.semantic import (
    nonterminal_mean_ratio,
    summarize_trajectory,
    terminal_collapse_fraction,
    zero_exact_match_distances,
)

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_OUTPUT_ROOT = (
    ROOT / "experiments/cazalets-2025/analysis/semantic-dyads"
)
MINILM_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
MINILM_REVISION = "1110a243fdf4706b3f48f1d95db1a4f5529b4d41"
STATIC_MODELS = {
    "word2vec": "word2vec-google-news-300",
    "glove": "glove-wiki-gigaword-100",
}
DEFAULT_SEED = 20251205
ROUND_CAP = 16
STRATA = {
    "3-4": range(3, 5),
    "5-8": range(5, 9),
    "9-16": range(9, 17),
}


def human_population(path: Path, population: str) -> list[dict]:
    sequences = []
    for record in read_jsonl(path):
        sequences.append({
            "population": population,
            "game_id": record["game_id"],
            "unit_id": record["game_id"],
            "repetition": 1,
            "status": record["source_status"],
            "source_rounds": record.get(
                "sequence_length", record.get("round_count"),
            ),
            "visibility": record.get("visibility"),
            "pairs": list(zip(
                record["player_a_words"],
                record["player_b_words"],
                strict=True,
            )),
        })
    return sequences


def model_population(run_dir: Path, population: str) -> list[dict]:
    sequences = []
    for path in sorted((run_dir / "results").glob("*.json")):
        result = json.loads(path.read_text(encoding="utf-8"))
        repetition = int(result.get("repetition") or 1)
        pairs = [tuple(result["starting_pair"])]
        pairs.extend(
            (row["a_word"], row["b_word"])
            for row in result["rounds"]
        )
        sequences.append({
            "population": population,
            "game_id": result["game_id"],
            "unit_id": f"{result['game_id']}:r{repetition:02d}",
            "repetition": repetition,
            "status": result["status"],
            "source_rounds": result.get("source_round_count"),
            "visibility": None,
            "pairs": pairs,
        })
    if not sequences:
        raise ValueError(f"No model result records in {run_dir}")
    return sequences


def parse_model_arg(value: str) -> tuple[str, Path]:
    label, separator, path = value.partition("=")
    if not separator or not label or not path:
        raise ValueError("--model-run must be LABEL=PATH")
    return label, Path(path)


def unique_words(sequences: list[dict]) -> list[str]:
    return sorted({
        word
        for sequence in sequences
        for pair in sequence["pairs"][:ROUND_CAP + 1]
        for word in pair
    })


def mini_lm_vectors(words: list[str]) -> dict[str, np.ndarray]:
    from sentence_transformers import SentenceTransformer  # noqa: PLC0415

    model = SentenceTransformer(
        MINILM_MODEL,
        revision=MINILM_REVISION,
        local_files_only=True,
        device="cpu",
    )
    vectors = model.encode(
        words,
        batch_size=64,
        show_progress_bar=False,
        convert_to_numpy=True,
        normalize_embeddings=True,
    )
    return {word: vectors[index] for index, word in enumerate(words)}


def static_model(name: str):
    import gensim.downloader as api  # noqa: PLC0415

    return api.load(STATIC_MODELS[name])


def static_word_vector(model, word: str, fallback: bool) -> np.ndarray | None:
    key = word.lower()
    if key in model:
        return np.asarray(model[key], dtype=float)
    if not fallback:
        return None
    parts = [
        part for part in re.findall(r"[a-z]+", key)
        if part in model
    ]
    if not parts:
        return None
    return np.mean([model[part] for part in parts], axis=0)


def normalized_vector_map(
    words: list[str], model, fallback: bool,
) -> tuple[dict[str, np.ndarray], list[str]]:
    vectors = {}
    missing = []
    for word in words:
        vector = static_word_vector(model, word, fallback)
        if vector is None:
            missing.append(word)
            continue
        norm = float(np.linalg.norm(vector))
        if norm <= 1e-12:
            missing.append(word)
            continue
        vectors[word] = vector / norm
    return vectors, missing


def sequence_distances(pairs: list[tuple[str, str]],
                       vectors: dict[str, np.ndarray]) -> np.ndarray:
    player_a = np.stack([vectors[a] for a, _ in pairs])
    player_b = np.stack([vectors[b] for _, b in pairs])
    distances = np.clip(1 - np.sum(player_a * player_b, axis=1), 0, 2)
    return zero_exact_match_distances(pairs, distances)


def analyze_population(
    sequences: list[dict],
    vectors: dict[str, np.ndarray],
    include_metrics: bool = True,
) -> tuple[list[dict], list[dict], dict]:
    metrics = []
    trajectories = []
    total_rounds = 0
    covered_rounds = 0
    excluded_games = 0
    for sequence in sequences:
        pairs = sequence["pairs"][:ROUND_CAP + 1]
        total_rounds += len(pairs)
        missing = any(a not in vectors or b not in vectors for a, b in pairs)
        if missing:
            excluded_games += 1
            continue
        covered_rounds += len(pairs)
        distances = sequence_distances(pairs, vectors)
        if include_metrics:
            mirror_a, mirror_b = _lagged_distances(
                pairs, vectors, "mirror",
            )
            balance_a, balance_b = _lagged_distances(
                pairs, vectors, "balance",
            )
            summary = summarize_trajectory(
                distances, mirror_a, mirror_b, balance_a, balance_b,
            )
            transitions = len(pairs) - 1
            metrics.append({
                "population": sequence["population"],
                "game_id": sequence["game_id"],
                "unit_id": sequence["unit_id"],
                "repetition": sequence["repetition"],
                "starting_pair": "|".join(pairs[0]),
                "status": sequence["status"],
                "source_rounds": sequence["source_rounds"],
                "visibility": sequence["visibility"] or "",
                "observed_pairs": len(pairs),
                "transitions": transitions,
                "matched": pairs[-1][0] == pairs[-1][1],
                "terminal_collapse_fraction": (
                    terminal_collapse_fraction(pairs, distances)
                ),
                "nonterminal_mean_ratio": nonterminal_mean_ratio(
                    pairs, distances,
                ),
                **summary,
            })
        for index, ((word_a, word_b), distance) in enumerate(
            zip(pairs, distances, strict=True),
        ):
            trajectories.append({
                "population": sequence["population"],
                "unit_id": sequence["unit_id"],
                "round_index": index,
                "player_a_word": word_a,
                "player_b_word": word_b,
                "distance": float(distance),
            })
    coverage = {
        "population": sequences[0]["population"],
        "games": len(sequences),
        "games_complete": len(sequences) - excluded_games,
        "games_excluded_oov": excluded_games,
        "round_pairs": total_rounds,
        "round_pairs_complete": covered_rounds,
        "coverage_rate": covered_rounds / total_rounds if total_rounds else 0,
    }
    return metrics, trajectories, coverage


def _lagged_distances(pairs: list[tuple[str, str]],
                      vectors: dict[str, np.ndarray],
                      kind: str) -> tuple[np.ndarray, np.ndarray]:
    if len(pairs) < 2:
        return np.array([]), np.array([])
    a0 = np.stack([vectors[a] for a, _ in pairs[:-1]])
    b0 = np.stack([vectors[b] for _, b in pairs[:-1]])
    a1 = np.stack([vectors[a] for a, _ in pairs[1:]])
    b1 = np.stack([vectors[b] for _, b in pairs[1:]])
    if kind == "mirror":
        left = np.clip(1 - np.sum(a1 * b0, axis=1), 0, 2)
        right = np.clip(1 - np.sum(b1 * a0, axis=1), 0, 2)
        return left, right
    centroids = (a0 + b0) / 2
    centroids /= np.linalg.norm(centroids, axis=1, keepdims=True)
    left = np.clip(1 - np.sum(a1 * centroids, axis=1), 0, 2)
    right = np.clip(1 - np.sum(b1 * centroids, axis=1), 0, 2)
    return left, right


def bootstrap_difference(
    baseline: list[float], contrast: list[float], seed: int,
    repetitions: int = 5000,
) -> tuple[float, float, float]:
    rng = np.random.default_rng(seed)
    left = np.asarray(baseline, dtype=float)
    right = np.asarray(contrast, dtype=float)
    if not len(left) or not len(right):
        return float("nan"), float("nan"), float("nan")
    differences = []
    for _ in range(repetitions):
        sample_left = rng.choice(left, len(left), replace=True)
        sample_right = rng.choice(right, len(right), replace=True)
        differences.append(sample_left.mean() - sample_right.mean())
    low, high = np.quantile(differences, [0.025, 0.975])
    return float(left.mean() - right.mean()), float(low), float(high)


def paired_bootstrap_difference(
    differences: list[float], seed: int, repetitions: int = 5000,
) -> tuple[float, float, float]:
    rng = np.random.default_rng(seed)
    values = np.asarray(differences, dtype=float)
    if not len(values):
        return float("nan"), float("nan"), float("nan")
    samples = rng.choice(values, (repetitions, len(values)), replace=True)
    means = samples.mean(axis=1)
    low, high = np.quantile(means, [0.025, 0.975])
    return float(values.mean()), float(low), float(high)


def comparison_rows(metrics: list[dict]) -> list[dict]:
    grouped = defaultdict(lambda: defaultdict(list))
    for row in metrics:
        value = row["terminal_collapse_fraction"]
        if value is not None and np.isfinite(float(value)):
            grouped[row["population"]][row["starting_pair"]].append(float(value))
    if "human-human" not in grouped:
        return []
    rows = []
    for population, pair_values in sorted(grouped.items()):
        if population == "human-human":
            continue
        baseline = [
            np.mean(values) for values in grouped["human-human"].values()
        ]
        contrast = [np.mean(values) for values in pair_values.values()]
        seed = DEFAULT_SEED + int(
            hashlib.sha256(population.encode()).hexdigest()[:8], 16,
        )
        difference, low, high = bootstrap_difference(
            baseline, contrast, seed,
        )
        rows.append({
            "comparison_type": "independent",
            "baseline": "human-human",
            "contrast": population,
            "metric": "terminal_collapse_fraction",
            "baseline_n": len(baseline),
            "contrast_n": len(contrast),
            "baseline_mean": float(np.mean(baseline)),
            "contrast_mean": float(np.mean(contrast)),
            "difference": difference,
            "ci_low": low,
            "ci_high": high,
        })
    return rows


def paired_comparison_rows(metrics: list[dict]) -> list[dict]:
    grouped = defaultdict(lambda: defaultdict(list))
    for row in metrics:
        value = row["terminal_collapse_fraction"]
        if value is not None and np.isfinite(float(value)):
            grouped[row["population"]][row["starting_pair"]].append(float(value))
    contrasts = (
        ("pilot-bridge-bridge", "pilot-mirror-bridge"),
        ("pilot-bridge-bridge", "pilot-bridge-mirror"),
        ("pilot-mirror-bridge", "pilot-bridge-mirror"),
    )
    rows = []
    for baseline, contrast in contrasts:
        if baseline not in grouped or contrast not in grouped:
            continue
        pairs = sorted(set(grouped[baseline]) & set(grouped[contrast]))
        differences = [
            np.mean(grouped[baseline][pair])
            - np.mean(grouped[contrast][pair])
            for pair in pairs
        ]
        seed = DEFAULT_SEED + int(
            hashlib.sha256(f"{baseline}|{contrast}".encode()).hexdigest()[:8],
            16,
        )
        difference, low, high = paired_bootstrap_difference(
            differences, seed,
        )
        rows.append({
            "comparison_type": "paired",
            "baseline": baseline,
            "contrast": contrast,
            "metric": "terminal_collapse_fraction",
            "baseline_n": len(pairs),
            "contrast_n": len(pairs),
            "baseline_mean": float(np.mean([
                np.mean(grouped[baseline][pair]) for pair in pairs
            ])),
            "contrast_mean": float(np.mean([
                np.mean(grouped[contrast][pair]) for pair in pairs
            ])),
            "difference": difference,
            "ci_low": low,
            "ci_high": high,
        })
    return rows


def stratum_rows(metrics: list[dict]) -> list[dict]:
    grouped = defaultdict(list)
    for row in metrics:
        value = row["terminal_collapse_fraction"]
        if value is None or not np.isfinite(float(value)):
            continue
        for label, rounds in STRATA.items():
            if row["transitions"] in rounds:
                grouped[(row["population"], label)].append(float(value))
    return [
        {
            "population": population,
            "stratum": stratum,
            "n": len(values),
            "mean": float(np.mean(values)),
            "median": float(np.median(values)),
        }
        for (population, stratum), values in sorted(grouped.items())
    ]


def write_report(
    path: Path, embedding: str, mode: str, coverage: list[dict],
    comparisons: list[dict], strata: list[dict], manifest: dict,
) -> None:
    lines = [
        f"# Semantic Dyads: {embedding} ({mode})",
        "",
        "Semantic trajectory style remains exploratory unless every",
        "preregistered promotion condition passes.",
        "",
        "## Coverage",
        "",
        "| Population | Games | Complete | Excluded OOV | Round coverage |",
        "|---|---:|---:|---:|---:|",
    ]
    for row in coverage:
        lines.append(
            f"| {row['population']} | {row['games']} | "
            f"{row['games_complete']} | {row['games_excluded_oov']} | "
            f"{row['coverage_rate']:.1%} |"
        )
    lines.extend([
        "",
        "## Primary descriptive contrast",
        "",
        "| Type | Baseline - contrast | n | Difference | 95% CI |",
        "|---|---|---:|---:|---:|",
    ])
    for row in comparisons:
        lines.append(
            f"| {row['comparison_type']} | "
            f"{row['baseline']} - {row['contrast']} | "
            f"{row['baseline_n']} | "
            f"{row['difference']:.4f} | "
            f"[{row['ci_low']:.4f}, {row['ci_high']:.4f}] |"
        )
    lines.extend([
        "",
        "## Match-length strata",
        "",
        "| Population | Transitions | n | Mean | Median |",
        "|---|---:|---:|---:|---:|",
    ])
    for row in strata:
        lines.append(
            f"| {row['population']} | {row['stratum']} | {row['n']} | "
            f"{row['mean']:.4f} | {row['median']:.4f} |"
        )
    lines.extend([
        "",
        f"Bootstrap repetitions: {manifest['bootstrap_repetitions']}.",
        f"Seed: {manifest['seed']}.",
        "",
    ])
    path.write_text("\n".join(lines), encoding="utf-8")


def _population_manifest(
    population_sequences: dict[str, list[dict]],
    coverage: list[dict],
    missing_words: list[str],
) -> dict:
    missing_set = set(missing_words)
    result = {}
    for row in coverage:
        population = row["population"]
        words = set(unique_words(population_sequences[population]))
        result[population] = {
            "games": row["games"],
            "games_included": row["games_complete"],
            "games_excluded_missing_words": row["games_excluded_oov"],
            "unique_words": len(words),
            "missing_words": sorted(missing_set & words),
        }
    return result


def analyze_embedding(
    sequences: list[dict], embedding: str, mode: str,
    output_root: Path, seed: int, bootstrap_repetitions: int,
    data_only: bool = False,
) -> Path:
    words = unique_words(sequences)
    if embedding == "minilm":
        vectors = mini_lm_vectors(words)
        missing = []
        model_id = MINILM_MODEL
        model_revision = MINILM_REVISION
    else:
        model = static_model(embedding)
        vectors, missing = normalized_vector_map(words, model, mode == "fallback")
        model_id = STATIC_MODELS[embedding]
        model_revision = None
    metrics = []
    trajectories = []
    coverage = []
    population_sequences = {
        population: [
            sequence for sequence in sequences
            if sequence["population"] == population
        ]
        for population in sorted({
            sequence["population"] for sequence in sequences
        })
    }
    populations = list(population_sequences)
    for population in populations:
        population_metrics, population_trajectories, population_coverage = (
            analyze_population(
                population_sequences[population],
                vectors,
                include_metrics=not data_only,
            )
        )
        metrics.extend(population_metrics)
        trajectories.extend(population_trajectories)
        coverage.append(population_coverage)
    output_dir = output_root / embedding / mode
    atomic_write_csv(output_dir / "trajectories.csv", trajectories)
    atomic_write_csv(output_dir / "coverage.csv", coverage)
    manifest = {
        "schema_version": 1,
        "measure": "cosine-distance",
        "embedding": embedding,
        "embedding_model": model_id,
        "embedding_revision": model_revision,
        "mode": mode,
        "data_only": data_only,
        "round_cap": ROUND_CAP,
        "seed": seed,
        "bootstrap_repetitions": bootstrap_repetitions,
        "unique_words": len(words),
        "missing_words": missing,
        "populations": populations,
        "per_population": _population_manifest(
            population_sequences, coverage, missing,
        ),
    }
    atomic_write_json(output_dir / "manifest.json", manifest)
    if not data_only:
        comparisons = (
            comparison_rows(metrics) + paired_comparison_rows(metrics)
        )
        strata = stratum_rows(metrics)
        atomic_write_csv(output_dir / "game_metrics.csv", metrics)
        atomic_write_csv(output_dir / "comparisons.csv", comparisons)
        atomic_write_csv(output_dir / "strata.csv", strata)
        write_report(
            output_dir / "report.md", embedding, mode, coverage,
            comparisons, strata, manifest,
        )
    return output_dir


def run(args: argparse.Namespace) -> int:
    sequences = []
    if not args.data_only:
        sequences = human_population(
            Path(args.human_human), "human-human",
        ) + human_population(Path(args.human_bot), "human-bot")
    model_runs = args.model_run
    if model_runs is None:
        if args.data_only:
            raise ValueError("--data-only requires at least one --model-run")
        model_runs = [f"deepseek-bridge={DEFAULT_MODEL_RUN}"]
    for value in model_runs:
        label, path = parse_model_arg(value)
        sequences.extend(model_population(path, label))
    if args.embedding == "all":
        embeddings = ["word2vec", "glove", "minilm"]
    else:
        embeddings = [args.embedding]
    if args.mode == "both":
        modes = ["exact", "fallback"]
    else:
        modes = [args.mode]
    for embedding in embeddings:
        applicable_modes = ["exact"] if embedding == "minilm" else modes
        for mode in applicable_modes:
            output = analyze_embedding(
                sequences, embedding, mode, Path(args.output_root),
                args.seed, args.bootstrap_repetitions,
                data_only=args.data_only,
            )
            print(output)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--human-human", default=str(DEFAULT_HUMAN_GAMES))
    parser.add_argument("--human-bot", default=str(DEFAULT_HUMAN_BOT_OUTPUT))
    parser.add_argument(
        "--model-run",
        action="append",
    )
    parser.add_argument("--output-root", default=str(DEFAULT_OUTPUT_ROOT))
    parser.add_argument(
        "--embedding", choices=["word2vec", "glove", "minilm", "all"],
        default="all",
    )
    parser.add_argument(
        "--mode", choices=["exact", "fallback", "both"], default="exact",
    )
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    parser.add_argument("--bootstrap-repetitions", type=int, default=5000)
    parser.add_argument(
        "--data-only",
        action="store_true",
        help="write per-round distances and coverage without metrics or humans",
    )
    return parser


def main() -> int:
    return run(build_parser().parse_args())


if __name__ == "__main__":
    raise SystemExit(main())
