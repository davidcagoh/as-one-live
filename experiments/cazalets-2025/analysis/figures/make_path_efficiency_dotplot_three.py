"""Three-panel path-efficiency dot plot across MiniLM, Word2Vec, and GloVe."""

import argparse
import csv
from collections import defaultdict
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[4]
TRAJECTORIES = ROOT / "experiments/cazalets-2025/analysis"
EMBEDDINGS = ("MiniLM", "Word2Vec", "GloVe")
EMBEDDING_KEYS = ("minilm", "word2vec", "glove")
BOOTSTRAP_SEED = 20251205
BOOTSTRAP_REPS = 5000

POPULATIONS = (
    "deepseek-deepseek",
    "sol-sol",
    "glm-glm",
    "deepseek-glm",
    "glm-sol",
    "sol-glm",
    "sol-deepseek",
    "deepseek-sol",
    "glm-deepseek",
    "human-human",
)
LABELS = {
    "deepseek-deepseek": "DeepSeek-DeepSeek",
    "sol-sol": "Sol-Sol",
    "glm-glm": "GLM-GLM",
    "deepseek-glm": "DeepSeek-GLM",
    "glm-sol": "GLM-Sol",
    "sol-glm": "Sol-GLM",
    "sol-deepseek": "Sol-DeepSeek",
    "deepseek-sol": "DeepSeek-Sol",
    "glm-deepseek": "GLM-DeepSeek",
    "human-human": "Human-human",
}
KINDS = {
    "deepseek-deepseek": "self",
    "sol-sol": "self",
    "glm-glm": "self",
    "deepseek-glm": "cross",
    "glm-sol": "cross",
    "sol-glm": "cross",
    "sol-deepseek": "cross",
    "deepseek-sol": "cross",
    "glm-deepseek": "cross",
    "human-human": "human",
}
COLOURS = {"self": "#0072B2", "cross": "#E69F00", "human": "#2F3E46"}

EXPECTED_MINILM = {
    "human-human": (0.555, 0.485, 0.626, 34),
    "deepseek-deepseek": (0.750, 0.634, 0.863, 10),
    "sol-sol": (0.731, 0.625, 0.829, 15),
    "glm-glm": (0.726, 0.670, 0.779, 55),
    "deepseek-glm": (0.685, 0.647, 0.720, 122),
    "glm-sol": (0.675, 0.638, 0.711, 109),
    "sol-glm": (0.665, 0.626, 0.704, 92),
    "sol-deepseek": (0.644, 0.608, 0.679, 130),
    "deepseek-sol": (0.636, 0.601, 0.672, 124),
    "glm-deepseek": (0.627, 0.587, 0.670, 122),
}


def path_efficiency(distances):
    if len(distances) < 4 or distances[0] <= 1e-12:
        return None
    normalized = np.asarray(distances, dtype=float) / distances[0]
    total_variation = float(np.abs(np.diff(normalized)).sum())
    if total_variation <= 1e-12:
        return None
    return abs(float(normalized[0] - normalized[-1])) / total_variation


def load_trajectories(embedding):
    paths = (
        TRAJECTORIES
        / f"trajectories-complete/{embedding}/exact/trajectories.csv",
        TRAJECTORIES
        / f"glm-5.3-panel/trajectories/{embedding}/exact/trajectories.csv",
        TRAJECTORIES
        / f"semantic-dyads/{embedding}/exact/trajectories.csv",
    )
    by_unit = defaultdict(list)
    for path in paths:
        with path.open() as stream:
            for row in csv.DictReader(stream):
                by_unit[(row["population"], row["unit_id"])].append(
                    (int(row["round_index"]), float(row["distance"]))
                )
    return {
        key: [distance for _index, distance in sorted(values)]
        for key, values in by_unit.items()
    }


def bootstrap_ci(values):
    rng = np.random.default_rng(BOOTSTRAP_SEED)
    array = np.asarray(values, dtype=float)
    samples = rng.integers(
        0, len(array), size=(BOOTSTRAP_REPS, len(array)),
    )
    means = array[samples].mean(axis=1)
    return tuple(float(value) for value in np.percentile(means, [2.5, 97.5]))


def population_stats(games, population):
    values = []
    for (label, _unit), distances in games.items():
        if label != population:
            continue
        if len(distances) < 4 or distances[-1] != 0.0:
            continue
        efficiency = path_efficiency(distances)
        if efficiency is not None:
            values.append(efficiency)
    low, high = bootstrap_ci(values)
    return len(values), float(np.mean(values)), low, high


def stats_by_embedding():
    stats = {}
    for name, key in zip(EMBEDDINGS, EMBEDDING_KEYS, strict=True):
        games = load_trajectories(key)
        stats[name] = {
            population: population_stats(games, population)
            for population in POPULATIONS
        }
    return stats


def verify_stats(stats):
    for population, expected in EXPECTED_MINILM.items():
        actual = stats["MiniLM"][population]
        if actual[0] != expected[3]:
            raise RuntimeError(
                f"MiniLM count mismatch for {population}: "
                f"{actual[0]} != {expected[3]}"
            )
        for actual_value, expected_value in zip(actual[1:3], expected[:2]):
            if abs(actual_value - expected_value) >= 0.005:
                raise RuntimeError(
                    f"MiniLM statistic mismatch for {population}"
                )
        if abs(actual[3] - expected[2]) >= 0.01:
            raise RuntimeError(
                f"MiniLM interval mismatch for {population}"
            )
    for name in EMBEDDINGS:
        if min(
            stats[name][population][1]
            for population in POPULATIONS
        ) != stats[name]["human-human"][1]:
            raise RuntimeError(f"Human mean is not lowest for {name}")


def draw(stats, out):
    order = sorted(
        POPULATIONS,
        key=lambda population: stats["MiniLM"][population][1],
        reverse=True,
    )
    positions = np.arange(len(order) - 1, -1, -1)
    fig, axes = plt.subplots(
        1, 3, figsize=(15, 8), sharey=True,
    )
    for axis, name in zip(axes, EMBEDDINGS, strict=True):
        panel = stats[name]
        for population, y in zip(order, positions, strict=True):
            count, mean, low, high = panel[population]
            colour = COLOURS[KINDS[population]]
            axis.errorbar(
                [mean],
                [y],
                xerr=[[mean - low], [high - mean]],
                fmt="o",
                color=colour,
                ecolor=colour,
                elinewidth=1.8,
                capsize=3,
                capthick=1.8,
                markersize=6,
            )
            axis.text(
                high + 0.008,
                y,
                f"{mean:.3f} (n={count})",
                va="center",
                fontsize=8,
            )
        axis.set_title(name)
        axis.set_xlim(0.35, 0.95)
        axis.set_xlabel("Mean path efficiency")
        axis.grid(axis="x", alpha=0.25)
        for spine in ("top", "right", "left"):
            axis.spines[spine].set_visible(False)
    axes[0].set_yticks(positions)
    axes[0].set_yticklabels([LABELS[population] for population in order])
    handles = [
        plt.Line2D([], [], marker="o", color=COLOURS[kind], linestyle="",
                   markersize=7, label=label)
        for kind, label in (
            ("human", "Human"),
            ("self", "Self-play"),
            ("cross", "Cross-play"),
        )
    ]
    fig.legend(
        handles=handles,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.955),
        ncol=3,
        frameon=False,
    )
    fig.suptitle(
        "Path efficiency across tested populations, by embedding.",
        y=0.995,
    )
    fig.tight_layout(rect=[0, 0, 1, 0.91])
    fig.savefig(out, dpi=160)
    print(f"Wrote {out}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    out = args.out or Path(__file__).resolve().with_name(
        "path-efficiency-dotplot-three-embedding-v4.png"
    )
    stats = stats_by_embedding()
    verify_stats(stats)
    for name in EMBEDDINGS:
        for population in POPULATIONS:
            count, mean, low, high = stats[name][population]
            print(
                f"{name} {population}: n={count} "
                f"mean={mean:.3f} [{low:.3f}, {high:.3f}]"
            )
    draw(stats, out)


if __name__ == "__main__":
    main()
