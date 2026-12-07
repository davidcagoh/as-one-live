"""Figure 3: path-efficiency dot plot (Cleveland dot plot).

Mean path efficiency with 95% bootstrap confidence intervals, MiniLM,
qualifying games only (matched, at least 4 total rounds), for all ten
populations. Rows ordered by mean value, human at the bottom,
DeepSeek self-play at the top.

Path efficiency (as_one/analysis/semantic.py): net reduction divided
by total variation, on distances normalized by the initial distance.
A game qualifies if its last distance is 0.0 (matched) and it has at
least 4 total rounds. Bootstrap: percentile intervals, seed 20251205,
5000 repetitions, resampling the per-game path efficiencies.

Sources (all paths relative to the repo root):
  - 8 model populations:
    experiments/cazalets-2025/analysis/trajectories-complete/minilm/exact/trajectories.csv
    (deepseek-deepseek, sol-sol, sol-deepseek, deepseek-sol, sol-glm,
    glm-sol, deepseek-glm, glm-deepseek)
  - GLM self-play:
    experiments/cazalets-2025/analysis/glm-5.3-panel/trajectories/minilm/exact/trajectories.csv
    (glm-glm)
  - Humans:
    experiments/cazalets-2025/analysis/semantic-dyads/minilm/exact/trajectories.csv
    (human-human; the file also holds other populations, which are
    ignored here)

Expected values (mean [95% CI], n) the script checks against:
  human-human 0.555 [0.485, 0.626] n=34; sol-sol 0.731 [0.628, 0.833]
  n=15; deepseek-deepseek 0.750 [0.633, 0.865] n=10; glm-glm 0.726
  [0.673, 0.779] n=55; sol-deepseek 0.615 [0.566, 0.665] n=46;
  deepseek-sol 0.640 [0.574, 0.704] n=43; sol-glm 0.665 [0.628, 0.704]
  n=92; glm-sol 0.675 [0.638, 0.712] n=109; deepseek-glm 0.685
  [0.649, 0.723] n=122; glm-deepseek 0.627 [0.587, 0.668] n=122.
Bootstrap CIs carry Monte Carlo noise, so agreement within 0.01 of
the expected limits counts as a match.

Usage: python3 make_path_efficiency_dotplot.py [--out PATH]
Writes path-efficiency-dotplot.png next to the script by default.
"""

import argparse
import csv
from collections import defaultdict
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[4]
TRAJ_COMPLETE = (
    ROOT
    / "experiments/cazalets-2025/analysis/trajectories-complete/minilm/exact/trajectories.csv"
)
TRAJ_GLM = (
    ROOT
    / "experiments/cazalets-2025/analysis/glm-5.3-panel/trajectories/minilm/exact/trajectories.csv"
)
TRAJ_HUMAN = (
    ROOT
    / "experiments/cazalets-2025/analysis/semantic-dyads/minilm/exact/trajectories.csv"
)

BOOTSTRAP_SEED = 20251205
BOOTSTRAP_REPS = 5000

POPULATIONS = [
    "deepseek-deepseek",
    "sol-sol",
    "glm-glm",
    "deepseek-glm",
    "glm-sol",
    "sol-glm",
    "deepseek-sol",
    "glm-deepseek",
    "sol-deepseek",
    "human-human",
]
LABELS = {
    "deepseek-deepseek": "DeepSeek-DeepSeek",
    "sol-sol": "Sol-Sol",
    "glm-glm": "GLM-GLM",
    "deepseek-glm": "DeepSeek-GLM",
    "glm-sol": "GLM-Sol",
    "sol-glm": "Sol-GLM",
    "deepseek-sol": "DeepSeek-Sol",
    "glm-deepseek": "GLM-DeepSeek",
    "sol-deepseek": "Sol-DeepSeek",
    "human-human": "Human-human",
}
# Population type: self-play, cross-play, or human.
KINDS = {
    "deepseek-deepseek": "self",
    "sol-sol": "self",
    "glm-glm": "self",
    "deepseek-glm": "cross",
    "glm-sol": "cross",
    "sol-glm": "cross",
    "deepseek-sol": "cross",
    "glm-deepseek": "cross",
    "sol-deepseek": "cross",
    "human-human": "human",
}
COLOURS = {"self": "#0072B2", "cross": "#E69F00", "human": "#2F3E46"}

EXPECTED = {
    "human-human": (0.555, 0.485, 0.626, 34),
    "sol-sol": (0.731, 0.628, 0.833, 15),
    "deepseek-deepseek": (0.750, 0.633, 0.865, 10),
    "glm-glm": (0.726, 0.673, 0.779, 55),
    "sol-deepseek": (0.615, 0.566, 0.665, 46),
    "deepseek-sol": (0.640, 0.574, 0.704, 43),
    "sol-glm": (0.665, 0.628, 0.704, 92),
    "glm-sol": (0.675, 0.638, 0.712, 109),
    "deepseek-glm": (0.685, 0.649, 0.723, 122),
    "glm-deepseek": (0.627, 0.587, 0.668, 122),
}


def path_efficiency(dists):
    """Net reduction / total variation, distances normalized by the
    first distance. Same definition as as_one/analysis/semantic.py."""
    if len(dists) < 4 or dists[0] <= 1e-12:
        return None
    norm = np.asarray(dists, dtype=float) / dists[0]
    total = float(np.abs(np.diff(norm)).sum())
    if total <= 1e-12:
        return None
    net = abs(float(norm[0] - norm[-1]))
    return net / total


def load_trajectories(path):
    by_unit = defaultdict(list)
    with open(path) as f:
        for row in csv.DictReader(f):
            by_unit[(row["population"], row["unit_id"])].append(
                (int(row["round_index"]), float(row["distance"]))
            )
    games = {}
    for (pop, uid), pts in by_unit.items():
        pts.sort()
        games[(pop, uid)] = [d for _i, d in pts]
    return games


def bootstrap_ci(values, seed=BOOTSTRAP_SEED, reps=BOOTSTRAP_REPS):
    rng = np.random.default_rng(seed)
    vals = np.asarray(values, dtype=float)
    n = len(vals)
    idx = rng.integers(0, n, size=(reps, n))
    means = vals[idx].mean(axis=1)
    return float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args()
    out = args.out or Path(__file__).resolve().with_name(
        "path-efficiency-dotplot.png"
    )

    games = {}
    for path in (TRAJ_COMPLETE, TRAJ_GLM, TRAJ_HUMAN):
        games.update(load_trajectories(path))

    stats = {}
    for pop in POPULATIONS:
        values = []
        for (p, _uid), dists in games.items():
            if p != pop:
                continue
            if dists[-1] != 0.0 or len(dists) < 4:
                continue
            pe = path_efficiency(dists)
            if pe is not None:
                values.append(pe)
        mean = float(np.mean(values))
        lo, hi = bootstrap_ci(values)
        stats[pop] = (len(values), mean, lo, hi)
        exp = EXPECTED[pop]
        ok = (
            abs(mean - exp[0]) < 0.005
            and abs(lo - exp[1]) < 0.01
            and abs(hi - exp[2]) < 0.01
            and len(values) == exp[3]
        )
        print(f"{pop}: n={len(values)} mean={mean:.3f} "
              f"[{lo:.3f}, {hi:.3f}] expected mean={exp[0]:.3f} "
              f"[{exp[1]:.3f}, {exp[2]:.3f}] n={exp[3]} "
              f"{'OK' if ok else 'MISMATCH'}")

    ordered = sorted(POPULATIONS, key=lambda p: stats[p][1], reverse=True)

    fig, ax = plt.subplots(figsize=(10, 7))
    ys = list(range(len(ordered) - 1, -1, -1))
    for pop, y in zip(ordered, ys):
        n, mean, lo, hi = stats[pop]
        colour = COLOURS[KINDS[pop]]
        ax.errorbar(
            [mean], [y],
            xerr=[[mean - lo], [hi - mean]],
            fmt="o", color=colour, ecolor=colour,
            elinewidth=2.2, capsize=4, capthick=2.2,
            markersize=8,
        )
        ax.text(
            hi + 0.012, y, f"{mean:.3f}",
            va="center", fontsize=11,
        )
        ax.text(
            0.395, y, f"{LABELS[pop]}  (n={n})",
            ha="right", va="center", fontsize=12,
        )

    ax.set_yticks([])
    ax.set_xlim(0.4, 0.9)
    ax.set_ylim(-0.7, len(ordered) - 0.3)
    ax.set_xlabel("Mean path efficiency (MiniLM, qualifying games)", fontsize=12)
    ax.set_title(
        "Exploratory path efficiency across tested populations", fontsize=14, pad=48,
    )
    for spine in ("top", "right", "left"):
        ax.spines[spine].set_visible(False)

    legend_handles = [
        plt.Line2D([], [], marker="o", color=COLOURS["human"], linestyle="",
                   markersize=8, label="Human"),
        plt.Line2D([], [], marker="o", color=COLOURS["self"], linestyle="",
                   markersize=8, label="Self-play"),
        plt.Line2D([], [], marker="o", color=COLOURS["cross"], linestyle="",
                   markersize=8, label="Cross-play"),
    ]
    ax.legend(
        handles=legend_handles, loc="lower left",
        bbox_to_anchor=(0.0, 1.01), ncol=3, frameon=False, fontsize=11,
    )

    fig.tight_layout()
    fig.savefig(out, dpi=100)
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
