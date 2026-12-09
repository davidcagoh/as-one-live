"""Figure 1: cumulative convergence, fixed start.

Cumulative fraction of games matched by total round, on the 83
nonidentical human starting pairs, cap 16 total rounds.

Round counting (critical, and different per source):
  - human roundCount INCLUDES the starting pair (total rounds).
  - Sol / DeepSeek and the pilot Sol/DeepSeek cross-play files use
    model_rounds = PLAYED rounds, so total = played + 1.
  - The 53-start Sol/DeepSeek top-up files use model_rounds = TOTAL
    rounds already.
  - GLM per_game.csv model_rounds = TOTAL rounds already (there is a
    separate model_played_rounds column).
The 4 identical starting pairs (3x bumble/bumble, 1x hot/hot) are
excluded via the 83-pair packet, which lists the nonidentical pairs.

Sources (all paths relative to the repo root):
  - 83-pair packet:
    experiments/cazalets-2025/human-baseline/data/derived/fixed-start-nonidentical-83.json
  - Sol self-play:
    experiments/cazalets-2025/model-replications/gpt-6.2-sol-r16-reasoning-low/runs/cazalets-gpt-6-2-sol-r16-89ba163a-dc2fb485/per_game.csv
  - DeepSeek self-play (canonical run dir: the one with 87 games; the
    other three run dirs under the same parent are 7-game partial runs):
    experiments/cazalets-2025/model-replications/deepseek-v4.1-flash-r16-t1-reasoning-none/runs/cazalets-deepseek-v4-1-flash-r16-t1.0-89ba163a-ae0fc9a6/per_game.csv
  - GLM self-play:
    experiments/cazalets-2025/model-replications/glm-5.3-panel/runs/fixed-start/glm-glm/glm53-fixed-start-glm-glm-v1/per_game.csv
  - Sol/DeepSeek and DeepSeek/Sol cross-play:
    experiments/cazalets-2025/model-replications/gpt-6.2-sol-vs-deepseek-v4.1-flash/runs/<run-dir>/per_game.csv
    The pilot and 53-pair top-up shards combine to 83 starts and
    249 nonidentical units per orientation.

Checkpoints the output must match:
  - Sol: 0.799 at round 2, 1.0 by round 5.
  - DeepSeek: 0.602 at round 2, 1.0 by round 9, mean total 2.67.
  - GLM: 0.518 at round 2, 1.0 by round 10.
  - Sol/DeepSeek: 0.988 at round 13, 1.0 by round 14, mean 4.49.
  - DeepSeek/Sol: 0.988 at round 13, 0.996 at round 14, 1.0 by round
    15, mean 4.40.
  - Combined cross-play: 492/498 by round 13, five additional games in
    round 14, and one additional game in round 15.
  - Humans: plateau 0.735 (61 of 83) at round 16.

Note: the original figure plotted only the Sol/DeepSeek cross-play
arm. This script plots both cross-play arms, as specified for the
paper figure; the DeepSeek/Sol arm is the second purple line.

Usage: python3 make_act1_cumulative_convergence.py [--out PATH]
Writes act1-cumulative-convergence.png next to the script by default.
"""

import argparse
import csv
import json
from math import isclose
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

ROOT = Path(__file__).resolve().parents[4]
PAIRS_PATH = (
    ROOT
    / "experiments/cazalets-2025/human-baseline/data/derived/fixed-start-nonidentical-83.json"
)
SOL_CSV = (
    ROOT
    / "experiments/cazalets-2025/model-replications/gpt-6.2-sol-r16-reasoning-low"
    / "runs/cazalets-gpt-6-2-sol-r16-89ba163a-dc2fb485/per_game.csv"
)
DEEPSEEK_CSV = (
    ROOT
    / "experiments/cazalets-2025/model-replications/deepseek-v4.1-flash-r16-t1-reasoning-none"
    / "runs/cazalets-deepseek-v4-1-flash-r16-t1.0-89ba163a-ae0fc9a6/per_game.csv"
)
GLM_CSV = (
    ROOT
    / "experiments/cazalets-2025/model-replications/glm-5.3-panel"
    / "runs/fixed-start/glm-glm/glm53-fixed-start-glm-glm-v1/per_game.csv"
)
XPLAY_DIR = (
    ROOT
    / "experiments/cazalets-2025/model-replications/gpt-6.2-sol-vs-deepseek-v4.1-flash/runs"
)
SOL_DEEPSEEK_CSV = (
    XPLAY_DIR / "cazalets-gpt-6-2-sol-vs-deepseek-v4-1-flash-r16-89ba163a-a5a28921/per_game.csv"
)
DEEPSEEK_SOL_CSV = (
    XPLAY_DIR / "cazalets-deepseek-v4-1-flash-vs-gpt-6-2-sol-r16-89ba163a-49b8b52b/per_game.csv"
)
TOPUP_SOL_DEEPSEEK_CSV = (
    XPLAY_DIR
    / "cazalets-gpt-6-2-sol-vs-deepseek-v4-1-flash-r16-ddb6307b-4d1df4c8/per_game.csv"
)
TOPUP_DEEPSEEK_SOL_CSV = (
    XPLAY_DIR
    / "cazalets-deepseek-v4-1-flash-vs-gpt-6-2-sol-r16-ddb6307b-a94c8ecd/per_game.csv"
)
SUMMARY_PATH = (
    ROOT
    / "experiments/cazalets-2025/analysis/fixed-start-corrected-83/summary.json"
)

CAP = 16
ROUNDS = list(range(1, CAP + 1))

# Colours match the original figure.
COLOURS = {
    "sol": "#E67E22",       # orange
    "deepseek": "#1F77B4",  # blue
    "glm": "#2CA02C",       # green
    "sol_deepseek": "#9467BD",  # purple, dashed
    "deepseek_sol": "#7D3C98",  # deeper purple, dotted
    "human": "#2F3E46",     # dark slate
}


def load_83_ids():
    with open(PAIRS_PATH) as f:
        packet = json.load(f)
    return {p["gameId"] for p in packet["pairs"]}, packet["pairs"]


def model_totals(
    paths,
    ids83,
    rounds_col="model_rounds",
    total_is_played=True,
):
    """Return (matched total rounds, denominator) for a model arm.

    total_is_played=True means the rounds column counts played rounds
    and total = played + 1 (Sol, DeepSeek, cross-play). False means the
    column already counts total rounds (GLM).
    """
    totals = []
    denom = 0
    if not isinstance(paths, tuple):
        paths = (paths,)
    for path in paths:
        with open(path) as f:
            for row in csv.DictReader(f):
                if row["game_id"] not in ids83:
                    continue
                denom += 1
                if row["model_status"] == "matched":
                    value = int(row[rounds_col])
                    totals.append(value + 1 if total_is_played else value)
    return totals, denom


def cumulative(totals, denom):
    return [sum(1 for t in totals if t <= r) / denom for r in ROUNDS]


def load_series(ids83, pairs):
    sol_totals, sol_n = model_totals(SOL_CSV, ids83, total_is_played=True)
    ds_totals, ds_n = model_totals(DEEPSEEK_CSV, ids83, total_is_played=True)
    glm_totals, glm_n = model_totals(GLM_CSV, ids83, total_is_played=False)
    sd_pilot, sd_pilot_n = model_totals(
        SOL_DEEPSEEK_CSV, ids83, total_is_played=True,
    )
    sd_topup, sd_topup_n = model_totals(
        TOPUP_SOL_DEEPSEEK_CSV, ids83, total_is_played=False,
    )
    dso_pilot, dso_pilot_n = model_totals(
        DEEPSEEK_SOL_CSV, ids83, total_is_played=True,
    )
    dso_topup, dso_topup_n = model_totals(
        TOPUP_DEEPSEEK_SOL_CSV, ids83, total_is_played=False,
    )
    sd_totals, sd_n = sd_pilot + sd_topup, sd_pilot_n + sd_topup_n
    dso_totals, dso_n = dso_pilot + dso_topup, dso_pilot_n + dso_topup_n
    human_totals = [p["roundCount"] for p in pairs if p["matched"]]
    human_n = len(pairs)

    return {
        "Sol self-play": (
            sol_totals,
            sol_n,
            COLOURS["sol"],
            "-",
            2.0,
        ),
        "DeepSeek self-play": (
            ds_totals,
            ds_n,
            COLOURS["deepseek"],
            "-",
            2.0,
        ),
        "GLM-5.3 self-play": (
            glm_totals,
            glm_n,
            COLOURS["glm"],
            "-",
            2.0,
        ),
        "Sol/DeepSeek cross-play": (
            sd_totals,
            sd_n,
            COLOURS["sol_deepseek"],
            "--",
            2.0,
        ),
        "DeepSeek/Sol cross-play": (
            dso_totals,
            dso_n,
            COLOURS["deepseek_sol"],
            ":",
            2.0,
        ),
        "Human": (
            human_totals,
            human_n,
            COLOURS["human"],
            "-",
            2.5,
        ),
    }


def build_curves(series):
    return {
        label: (cumulative(totals, denom), colour, style, width)
        for label, (totals, denom, colour, style, width) in series.items()
    }


def print_checkpoints(curves, series):
    # Checkpoints printed for verification.
    sol_c = curves["Sol self-play"][0]
    ds_c = curves["DeepSeek self-play"][0]
    glm_c = curves["GLM-5.3 self-play"][0]
    sd_c = curves["Sol/DeepSeek cross-play"][0]
    dso_c = curves["DeepSeek/Sol cross-play"][0]
    hum_c = curves["Human"][0]
    sol_totals, sol_n = series["Sol self-play"][:2]
    ds_totals, ds_n = series["DeepSeek self-play"][:2]
    glm_totals, glm_n = series["GLM-5.3 self-play"][:2]
    sd_totals, sd_n = series["Sol/DeepSeek cross-play"][:2]
    dso_totals, dso_n = series["DeepSeek/Sol cross-play"][:2]
    human_totals, human_n = series["Human"][:2]
    print(f"Sol: n={sol_n} matched={len(sol_totals)} "
          f"round2={sol_c[1]:.3f} round5={sol_c[4]:.3f}")
    print(f"DeepSeek: n={ds_n} matched={len(ds_totals)} "
          f"round2={ds_c[1]:.3f} round9={ds_c[8]:.3f} "
          f"mean total={sum(ds_totals) / len(ds_totals):.2f}")
    print(f"GLM: n={glm_n} matched={len(glm_totals)} "
          f"round2={glm_c[1]:.3f} round10={glm_c[9]:.3f}")
    print(f"Sol/DeepSeek: n={sd_n} matched={len(sd_totals)} "
          f"round13={sd_c[12]:.3f} round14={sd_c[13]:.3f} "
          f"mean total={sum(sd_totals) / len(sd_totals):.2f}")
    print(f"DeepSeek/Sol: n={dso_n} matched={len(dso_totals)} "
          f"round13={dso_c[12]:.3f} round14={dso_c[13]:.3f} "
          f"round15={dso_c[14]:.3f} "
          f"mean total={sum(dso_totals) / len(dso_totals):.2f}")
    print(f"Human: n={human_n} matched within 16="
          f"{sum(1 for t in human_totals if t <= 16)} round16={hum_c[15]:.3f}")


def verify_summary_means(series):
    summary = json.loads(SUMMARY_PATH.read_text(encoding="utf-8"))["arms"]
    checks = {
        "Sol self-play": summary["sol_self"]["compatible_mean_rounds"],
        "Sol/DeepSeek cross-play": summary["sol_a_mixed"][
            "compatible_mean_rounds"
        ],
        "DeepSeek/Sol cross-play": summary["deepseek_a_mixed"][
            "compatible_mean_rounds"
        ],
    }
    for label, expected in checks.items():
        totals = series[label][0]
        observed = sum(totals) / len(totals)
        if not isclose(observed, expected, abs_tol=1e-12):
            raise RuntimeError(
                f"{label} mean mismatch: {observed} != {expected}"
            )


def draw_curves(curves, out):
    fig, ax = plt.subplots(figsize=(14, 6.8))
    for label, (curve, colour, style, width) in curves.items():
        ax.plot(
            ROUNDS,
            curve,
            color=colour,
            linestyle=style,
            linewidth=width,
            marker="o",
            markersize=3.5,
        )

    # Direct labels at the right end, staggered so the five lines that
    # reach 1.0 do not overlap. xlim is extended to make room.
    ax.set_xlim(1, 21)
    ax.set_ylim(-0.03, 1.13)
    label_y = {
        "Sol self-play": 1.06,
        "DeepSeek self-play": 1.01,
        "GLM-5.3 self-play": 0.96,
        "Sol/DeepSeek cross-play": 0.91,
        "DeepSeek/Sol cross-play": 0.86,
        "Human": 0.735,
    }
    for label, (curve, colour, _style, _width) in curves.items():
        bold = label == "Human"
        ax.text(
            16.5,
            label_y[label],
            label,
            color=colour,
            fontsize=11,
            fontweight="bold" if bold else "normal",
            va="center",
        )

    ax.annotate(
        "All three self-play panels reach 100%",
        xy=(5.0, 1.0),
        xytext=(8.0, 0.78),
        fontsize=11,
        color="#444444",
        arrowprops=dict(arrowstyle="->", color="#555555", lw=1.0),
    )
    ax.annotate(
        "Humans plateau at 73.5%\n(61 of 83 pairs)",
        xy=(16, 0.735),
        xytext=(11.0, 0.52),
        fontsize=11,
        color="#2F3E46",
        arrowprops=dict(arrowstyle="->", color="#555555", lw=1.0),
    )

    ax.set_xlabel("Total rounds (round 1 = starting pair; cap 16)", fontsize=12)
    ax.set_ylabel("Fraction of games matched by that round", fontsize=12)
    ax.set_title(
        "Tested model panels match more often than historical humans", fontsize=14
    )
    ax.set_xticks(ROUNDS)
    ax.yaxis.set_major_formatter(PercentFormatter(1.0))
    ax.grid(axis="y", alpha=0.3)
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)

    fig.tight_layout()
    fig.savefig(out, dpi=100)
    print(f"Wrote {out}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args()
    out = args.out or Path(__file__).resolve().with_name(
        "act1-cumulative-convergence.png"
    )
    ids83, pairs = load_83_ids()
    series = load_series(ids83, pairs)
    curves = build_curves(series)
    print_checkpoints(curves, series)
    verify_summary_means(series)
    draw_curves(curves, out)


if __name__ == "__main__":
    main()
