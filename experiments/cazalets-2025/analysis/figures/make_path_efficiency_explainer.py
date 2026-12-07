"""Figure 2: path-efficiency explainer.

Two panels on a shared distance scale (MiniLM cosine distance).
Left: the direct path, a real GLM self-play game (one/apple to
jam/jam). Right: the wandering path, the human dog/cat game.
Every point is labelled with its word pair. Segments in the
wandering panel are coloured by direction: green when the distance
falls (closer), red when it rises (farther). The direct panel is a
single blue line, as in the original figure.

The two games are read from the MiniLM trajectory CSVs, not
hard-coded:
  - GLM game: the glm-glm unit whose first pair is one/apple and
    which matches on jam/jam:
    experiments/cazalets-2025/analysis/glm-5.3-panel/trajectories/minilm/exact/trajectories.csv
    (unit 72320000-69ae-411e-9dc7-2454d0da4ede:r02)
  - Human game: unit 00f3f3d6-9b0c-44a1-a2fc-4132d83e3f9f, matched on
    foot:
    experiments/cazalets-2025/analysis/semantic-dyads/minilm/exact/trajectories.csv

Numbers shown (raw distances; path efficiency is a ratio, so raw and
initial-distance-normalized values give the same result):
  - GLM: distances [0.704, 0.697, 0.692, 0.434, 0.0]; net reduction
    0.70, total variation 0.70, path efficiency 1.00.
  - Human: distances [0.339, 0.645, 0.758, 0.412, 0.615, 0.0]; net
    reduction 0.34, total variation 1.58, path efficiency 0.21.

Usage: python3 make_path_efficiency_explainer.py [--out PATH]
Writes path-efficiency-explainer.png next to the script by default.
"""

import argparse
import csv
from collections import defaultdict
from pathlib import Path

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[4]
GLM_TRAJ = (
    ROOT
    / "experiments/cazalets-2025/analysis/glm-5.3-panel/trajectories/minilm/exact/trajectories.csv"
)
HUMAN_TRAJ = (
    ROOT
    / "experiments/cazalets-2025/analysis/semantic-dyads/minilm/exact/trajectories.csv"
)

HUMAN_UNIT = "00f3f3d6-9b0c-44a1-a2fc-4132d83e3f9f"
BLUE = "#1F77B4"
GREEN = "#2CA02C"
RED = "#D62728"
SLATE = "#2F3E46"


def load_units(path):
    by_unit = defaultdict(list)
    with open(path) as f:
        for row in csv.DictReader(f):
            by_unit[(row["population"], row["unit_id"])].append(row)
    for rows in by_unit.values():
        rows.sort(key=lambda r: int(r["round_index"]))
    return by_unit


def find_glm_game(by_unit):
    for (pop, _uid), rows in by_unit.items():
        if pop != "glm-glm":
            continue
        first = rows[0]
        last = rows[-1]
        if (
            first["player_a_word"] == "one"
            and first["player_b_word"] == "apple"
            and last["player_a_word"] == "jam"
            and last["player_b_word"] == "jam"
        ):
            return rows
    raise ValueError("GLM one/apple to jam/jam game not found in trajectories")


def series(rows):
    pairs = [(r["player_a_word"], r["player_b_word"]) for r in rows]
    dists = [float(r["distance"]) for r in rows]
    return pairs, dists


def path_numbers(dists):
    net = dists[0] - dists[-1]
    total = sum(abs(dists[i + 1] - dists[i]) for i in range(len(dists) - 1))
    return net, total, net / total


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args()
    out = args.out or Path(__file__).resolve().with_name(
        "path-efficiency-explainer.png"
    )

    glm_rows = find_glm_game(load_units(GLM_TRAJ))
    glm_pairs, glm_dists = series(glm_rows)
    human_rows = load_units(HUMAN_TRAJ)[("human-human", HUMAN_UNIT)]
    human_pairs, human_dists = series(human_rows)

    glm_net, glm_total, glm_pe = path_numbers(glm_dists)
    hum_net, hum_total, hum_pe = path_numbers(human_dists)
    print("GLM pairs:", [" / ".join(p) for p in glm_pairs])
    print(f"GLM distances: {[round(d, 3) for d in glm_dists]}")
    print(f"GLM net={glm_net:.2f} total variation={glm_total:.2f} PE={glm_pe:.2f}")
    print("Human pairs:", [" / ".join(p) for p in human_pairs])
    print(f"Human distances: {[round(d, 3) for d in human_dists]}")
    print(f"Human net={hum_net:.2f} total variation={hum_total:.2f} PE={hum_pe:.2f}")

    fig, axes = plt.subplots(1, 2, figsize=(14, 6.5), sharey=True)
    ax_left, ax_right = axes

    # Left panel: direct path, single blue line.
    x_g = list(range(len(glm_dists)))
    ax_left.plot(
        x_g,
        glm_dists,
        color=BLUE,
        linewidth=2.2,
        marker="o",
        markersize=8,
        markerfacecolor="white",
        markeredgecolor=BLUE,
        markeredgewidth=1.6,
    )
    # Word labels, staggered above and below to avoid overlap on the
    # flat section.
    for i, (a, b) in enumerate(glm_pairs):
        va = "bottom" if i % 2 == 0 else "top"
        dy = 0.09 if i % 2 == 0 else -0.09
        ax_left.text(
            x_g[i], glm_dists[i] + dy, f"{a} / {b}",
            ha="center", va=va, fontsize=10,
        )
    ax_left.set_title("Direct path (GLM, one / apple)", fontsize=13)
    ax_left.set_xlabel("Round", fontsize=12)
    ax_left.set_ylabel("Distance", fontsize=12)
    ax_left.text(
        1.5, 1.03, f"total variation = {glm_total:.2f}",
        ha="center", fontsize=11, color=BLUE,
    )
    # Net-reduction double arrow on the right of the panel.
    ax_left.annotate(
        "", xy=(4.7, 0.0), xytext=(4.7, glm_dists[0]),
        arrowprops=dict(arrowstyle="<->", color=SLATE, lw=1.4),
    )
    ax_left.text(
        4.85, glm_dists[0] / 2, f"net reduction\n= {glm_net:.2f}",
        va="center", fontsize=11, color=SLATE,
    )

    # Right panel: wandering path, segments coloured by direction.
    x_h = list(range(len(human_dists)))
    for i in range(len(human_dists) - 1):
        colour = GREEN if human_dists[i + 1] < human_dists[i] else RED
        ax_right.plot(
            [x_h[i], x_h[i + 1]],
            [human_dists[i], human_dists[i + 1]],
            color=colour, linewidth=2.2,
        )
    ax_right.plot(
        x_h, human_dists,
        color="none", marker="o", markersize=8,
        markerfacecolor="white", markeredgecolor=SLATE, markeredgewidth=1.6,
    )
    # Word labels: above each point, except the dip at round 3 which
    # is labelled below.
    for i, (a, b) in enumerate(human_pairs):
        if i == 3:
            ax_right.text(
                x_h[i], human_dists[i] - 0.09, f"{a} / {b}",
                ha="center", va="top", fontsize=10,
            )
        elif i == 0:
            ax_right.text(
                x_h[i] - 0.15, human_dists[i] + 0.09, f"{a} / {b}",
                ha="right", va="bottom", fontsize=10,
            )
        else:
            ax_right.text(
                x_h[i], human_dists[i] + 0.09, f"{a} / {b}",
                ha="center", va="bottom", fontsize=10,
            )
    ax_right.set_title("Wandering path (human, dog / cat)", fontsize=13)
    ax_right.set_xlabel("Round", fontsize=12)
    ax_right.text(
        2.5, 1.03, f"total variation = {hum_total:.2f}",
        ha="center", fontsize=11, color=SLATE,
    )
    ax_right.annotate(
        "", xy=(5.7, 0.0), xytext=(5.7, human_dists[0]),
        arrowprops=dict(arrowstyle="<->", color=SLATE, lw=1.4),
    )
    ax_right.text(
        5.85, human_dists[0] / 2, f"net reduction\n= {hum_net:.2f}",
        va="center", fontsize=11, color=SLATE,
    )

    for ax in axes:
        ax.set_ylim(-0.22, 1.22)
        ax.set_yticks([round(-0.2 + 0.2 * i, 1) for i in range(8)])
        for spine in ("top", "right"):
            ax.spines[spine].set_visible(False)
    ax_left.set_xlim(-0.5, 5.6)
    ax_right.set_xlim(-0.5, 6.6)
    ax_left.set_xticks(range(5))
    ax_right.set_xticks(range(6))

    fig.suptitle(
        "Path efficiency = net reduction \u00f7 total variation", fontsize=15,
    )
    fig.text(
        0.25, 0.02,
        f"Direct path:  {glm_net:.2f} \u00f7 {glm_total:.2f}  =  {glm_pe:.2f}",
        ha="center", fontsize=13,
    )
    fig.text(
        0.75, 0.02,
        f"Wandering path:  {hum_net:.2f} \u00f7 {hum_total:.2f}  =  {hum_pe:.2f}",
        ha="center", fontsize=13,
    )
    fig.tight_layout(rect=[0, 0.05, 1, 0.94])
    fig.savefig(out, dpi=100)
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
