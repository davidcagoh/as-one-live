"""Paired path-efficiency comparisons between model populations and humans."""

import argparse
import csv
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[4]
TRAJECTORIES = ROOT / "experiments/cazalets-2025/analysis"
EMBEDDINGS = (
    ("MiniLM", "minilm"),
    ("Word2Vec", "word2vec"),
    ("GloVe", "glove"),
)
POPULATIONS = (
    "deepseek-deepseek",
    "sol-sol",
    "glm-glm",
    "deepseek-glm",
    "glm-sol",
    "sol-glm",
    "deepseek-sol",
    "glm-deepseek",
    "sol-deepseek",
)
BOOTSTRAP_SEED = 20251205
BOOTSTRAP_REPS = 5000

EXPECTED = {
    "MiniLM": {
        "deepseek-deepseek": (3, 0.153, 0.082, 0.202),
        "sol-sol": (4, 0.493, 0.389, 0.597),
        "glm-glm": (13, 0.197, 0.017, 0.365),
        "deepseek-glm": (23, 0.149, 0.045, 0.248),
        "glm-sol": (27, 0.130, 0.035, 0.222),
        "sol-glm": (24, 0.083, -0.011, 0.182),
        "deepseek-sol": (25, 0.035, -0.062, 0.138),
        "glm-deepseek": (24, 0.086, -0.019, 0.183),
        "sol-deepseek": (23, 0.105, -0.001, 0.207),
    },
    "Word2Vec": {
        "deepseek-deepseek": (2, 0.122, 0.063, 0.182),
        "sol-sol": (3, 0.387, 0.326, 0.506),
        "glm-glm": (10, 0.149, -0.021, 0.313),
        "deepseek-glm": (18, 0.137, 0.030, 0.240),
        "glm-sol": (23, 0.126, 0.031, 0.221),
        "sol-glm": (18, 0.150, 0.069, 0.232),
        "deepseek-sol": (20, 0.012, -0.087, 0.112),
        "glm-deepseek": (20, 0.102, -0.015, 0.215),
        "sol-deepseek": (17, 0.072, -0.020, 0.156),
    },
    "GloVe": {
        "deepseek-deepseek": (2, -0.062, -0.069, -0.054),
        "sol-sol": (3, 0.486, 0.381, 0.671),
        "glm-glm": (10, 0.134, 0.005, 0.245),
        "deepseek-glm": (19, 0.172, 0.085, 0.253),
        "glm-sol": (24, 0.099, 0.011, 0.182),
        "sol-glm": (20, 0.122, 0.009, 0.233),
        "deepseek-sol": (22, 0.036, -0.043, 0.117),
        "glm-deepseek": (20, 0.126, 0.024, 0.229),
        "sol-deepseek": (19, 0.111, 0.011, 0.209),
    },
}
PUBLISHED_GLM = {
    "MiniLM": (13, 0.198, 0.017, 0.359),
    "Word2Vec": (10, 0.150, -0.010, 0.318),
    "GloVe": (10, 0.135, 0.010, 0.247),
}


def path_efficiency(distances):
    if len(distances) < 4 or distances[0] <= 1e-12:
        return None
    normalized = np.asarray(distances, dtype=float) / distances[0]
    total_variation = float(np.abs(np.diff(normalized)).sum())
    if total_variation <= 1e-12:
        return None
    return abs(float(normalized[0] - normalized[-1])) / total_variation


def load_units(embedding):
    paths = (
        TRAJECTORIES
        / f"trajectories-complete/{embedding}/exact/trajectories.csv",
        TRAJECTORIES
        / f"glm-5.3-panel/trajectories/{embedding}/exact/trajectories.csv",
        TRAJECTORIES
        / f"semantic-dyads/{embedding}/exact/trajectories.csv",
    )
    units = defaultdict(list)
    for path in paths:
        with path.open() as stream:
            for row in csv.DictReader(stream):
                units[(row["population"], row["unit_id"])].append(
                    {
                        "round": int(row["round_index"]),
                        "a": row["player_a_word"].lower(),
                        "b": row["player_b_word"].lower(),
                        "distance": float(row["distance"]),
                    }
                )
    return units


def pair_games(units):
    grouped = defaultdict(lambda: defaultdict(list))
    for (population, _unit), rows in units.items():
        rows.sort(key=lambda row: row["round"])
        distances = [row["distance"] for row in rows]
        if len(distances) < 4 or distances[-1] != 0.0:
            continue
        efficiency = path_efficiency(distances)
        if efficiency is None:
            continue
        pair = tuple(sorted((rows[0]["a"], rows[0]["b"])))
        grouped[population][pair].append(efficiency)
    return {
        population: {
            pair: float(np.mean(values))
            for pair, values in pairs.items()
        }
        for population, pairs in grouped.items()
    }


def bootstrap(differences):
    values = np.asarray(differences, dtype=float)
    rng = np.random.default_rng(BOOTSTRAP_SEED)
    samples = rng.integers(
        0, len(values), size=(BOOTSTRAP_REPS, len(values)),
    )
    means = values[samples].mean(axis=1)
    low, high = np.percentile(means, [2.5, 97.5])
    return float(values.mean()), float(low), float(high)


def comparison_rows(games):
    humans = games["human-human"]
    rows = {}
    for population in POPULATIONS:
        pairs = sorted(set(games[population]) & set(humans))
        differences = [
            games[population][pair] - humans[pair] for pair in pairs
        ]
        mean, low, high = bootstrap(differences)
        rows[population] = (len(pairs), mean, low, high)
    return rows


def verify(results):
    for embedding, expected_rows in EXPECTED.items():
        actual_rows = results[embedding]
        for population, expected in expected_rows.items():
            actual = actual_rows[population]
            rounded = (
                actual[0], round(actual[1], 3),
                round(actual[2], 3), round(actual[3], 3),
            )
            if rounded != expected:
                raise RuntimeError(
                    f"{embedding} {population} mismatch: "
                    f"{rounded} != {expected}"
                )
        published = PUBLISHED_GLM[embedding]
        actual = actual_rows["glm-glm"]
        if actual[0] != published[0]:
            raise RuntimeError(f"{embedding} GLM pair count mismatch")
        if abs(actual[1] - published[1]) >= 0.005:
            raise RuntimeError(f"{embedding} GLM mean mismatch")
        if abs(actual[2] - published[2]) >= 0.015:
            raise RuntimeError(f"{embedding} GLM low interval mismatch")
        if abs(actual[3] - published[3]) >= 0.015:
            raise RuntimeError(f"{embedding} GLM high interval mismatch")


def markdown(results):
    lines = [
        "# Paired Path-Efficiency Comparisons",
        "",
        (
            "Qualifying games are matched with at least four total rounds. "
            "Model repetitions are averaged within canonical starting pair. "
            "Bootstrap: seed 20251205, 5000 repetitions, two-sided 95% "
            "percentile intervals."
        ),
        "",
        (
            "| Embedding | Model population | Paired starts | "
            "Mean difference | 95% CI |"
        ),
        "|---|---|---:|---:|---:|",
    ]
    positive = 0
    excluding = 0
    for embedding, _key in EMBEDDINGS:
        for population in POPULATIONS:
            count, mean, low, high = results[embedding][population]
            positive += mean > 0
            excluding += low > 0 or high < 0
            lines.append(
                f"| {embedding} | {population} | {count} | "
                f"{mean:+.3f} | [{low:+.3f}, {high:+.3f}] |"
            )
    lines.extend([
        "",
        f"Positive point estimates: {positive}/27.",
        f"Intervals excluding zero: {excluding}/27.",
        "",
    ])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    out = args.out or Path(__file__).resolve().with_name(
        "paired-path-efficiency-all.md"
    )
    results = {}
    for embedding, key in EMBEDDINGS:
        games = pair_games(load_units(key))
        results[embedding] = comparison_rows(games)
    verify(results)
    report = markdown(results)
    out.write_text(report, encoding="utf-8")
    print(report)
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
