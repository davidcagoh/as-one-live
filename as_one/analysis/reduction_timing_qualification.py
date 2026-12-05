"""Qualify shuffle-calibrated semantic reduction timing on synthetic games."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np

from as_one.analysis.cazalets_semantic import (
    atomic_write_csv,
    atomic_write_json,
)
from as_one.analysis.semantic import (
    calibrated_timing_index,
    reduction_timing_index,
)

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_OUTPUT = (
    ROOT / "experiments/cazalets-2025/analysis/"
    "reduction-timing-qualification"
)
SEED = 20251205
SAMPLES = 1000
SHUFFLES = 200
THRESHOLDS = {
    "effect_noise_free_min": 0.20,
    "effect_noise_min": 0.15,
    "length_effect_range_max": 0.10,
    "length_correlation_abs_max": 0.20,
    "null_center_abs_max": 0.05,
    "auc_min": 0.80,
    "power_at_0_10_min": 0.80,
}


def pairs_for_length(transitions: int) -> list[tuple[str, str]]:
    pairs = [(f"a{index}", f"b{index}") for index in range(transitions)]
    pairs.append((f"match-{transitions}", f"match-{transitions}"))
    return pairs


def observed_distances(
    transitions: int, shape: str, noise: float,
    rng: np.random.Generator,
) -> np.ndarray:
    u = np.linspace(0, 1, transitions + 1)
    if shape == "late":
        values = np.ones(transitions + 1)
    elif shape == "uniform":
        values = 1 - u
    elif shape == "exponential":
        values = np.exp(-3 * u)
    elif shape == "wandering":
        walk = np.cumsum(rng.normal(0, 0.06, transitions))
        values = np.concatenate([[0.8], 0.8 + walk])
    else:
        raise ValueError(f"Unknown shape: {shape}")
    values[-1] = 0.0
    if noise:
        values[:-1] = np.clip(
            values[:-1] + rng.normal(0, noise, transitions), 0, 2,
        )
    return values


def shuffled_distances(
    transitions: int, noise: float, rng: np.random.Generator,
) -> np.ndarray:
    values = np.clip(
        0.7 + rng.normal(0, 0.1 + noise, transitions + 1), 0, 2,
    )
    values[-1] = 0.0
    return values


def calibrated_sample(
    transitions: int, shape: str, noise: float,
    rng: np.random.Generator, shuffles: int = SHUFFLES,
) -> float | None:
    pairs = pairs_for_length(transitions)
    observed = reduction_timing_index(
        pairs, observed_distances(transitions, shape, noise, rng),
    )
    if observed is None:
        return None
    null_values = []
    for _ in range(shuffles):
        value = reduction_timing_index(
            pairs, shuffled_distances(transitions, noise, rng),
        )
        if value is not None:
            null_values.append(value)
    return calibrated_timing_index(observed, null_values)


def calibrated_values(
    transitions: int, shape: str, noise: float,
    rng: np.random.Generator, samples: int,
) -> list[float]:
    values = [
        calibrated_sample(transitions, shape, noise, rng)
        for _ in range(samples)
    ]
    return [value for value in values if value is not None]


def null_calibrated_values(
    transitions: int, noise: float, rng: np.random.Generator,
    samples: int,
) -> list[float]:
    pairs = pairs_for_length(transitions)
    values = []
    for _ in range(samples):
        observed = reduction_timing_index(
            pairs, shuffled_distances(transitions, noise, rng),
        )
        nulls = [
            reduction_timing_index(
                pairs, shuffled_distances(transitions, noise, rng),
            )
            for _ in range(SHUFFLES)
        ]
        nulls = [value for value in nulls if value is not None]
        if observed is not None:
            values.append(calibrated_timing_index(observed, nulls))
    return values


def rank_auc(negative: list[float], positive: list[float]) -> float:
    neg = np.asarray(negative, dtype=float)
    pos = np.asarray(positive, dtype=float)
    comparisons = (pos[:, None] > neg[None, :]).astype(float)
    comparisons += 0.5 * (pos[:, None] == neg[None, :])
    return float(comparisons.mean())


def normal_cdf(value: float) -> float:
    return 0.5 * (1 + math.erf(value / math.sqrt(2)))


def approximate_power(effect: float, sd: float, n: int) -> float:
    standard_error = sd / math.sqrt(n)
    if standard_error <= 0:
        return 1.0
    critical = 1.959963984540054
    return (
        1 - normal_cdf(critical - effect / standard_error)
        + normal_cdf(-critical - effect / standard_error)
    )


def collect_measurements(seed: int, samples: int) -> dict:
    rng = np.random.default_rng(seed)
    late_clean = calibrated_values(4, "late", 0.0, rng, samples)
    uniform_clean = calibrated_values(4, "uniform", 0.0, rng, samples)
    late_noisy = calibrated_values(4, "late", 0.10, rng, samples)
    uniform_noisy = calibrated_values(
        4, "uniform", 0.10, rng, samples,
    )
    by_length = {}
    length_rows = []
    for transitions in (4, 8, 16):
        late = calibrated_values(
            transitions, "late", 0.10, rng, samples,
        )
        uniform = calibrated_values(
            transitions, "uniform", 0.10, rng, samples,
        )
        by_length[str(transitions)] = {
            "late": late,
            "uniform": uniform,
            "effect": float(np.mean(late) - np.mean(uniform)),
        }
        length_rows.extend((transitions, value, "late") for value in late)
        length_rows.extend(
            (transitions, value, "uniform") for value in uniform
        )
    null_noise = null_calibrated_values(8, 0.10, rng, samples)
    paired = []
    for _ in range(1000):
        transitions = int(rng.integers(4, 17))
        late = calibrated_sample(transitions, "late", 0.10, rng)
        uniform = calibrated_sample(transitions, "uniform", 0.10, rng)
        if late is not None and uniform is not None:
            paired.append(late - uniform)
    return {
        "late_clean": late_clean,
        "uniform_clean": uniform_clean,
        "late_noisy": late_noisy,
        "uniform_noisy": uniform_noisy,
        "by_length": by_length,
        "length_rows": length_rows,
        "null_noise": null_noise,
        "paired_differences": paired,
    }


def summarize(measurements: dict) -> dict:
    effects = [
        row["effect"] for row in measurements["by_length"].values()
    ]
    effect_no_noise = float(
        np.mean(measurements["late_clean"])
        - np.mean(measurements["uniform_clean"])
    )
    effect_noise = float(
        np.mean(measurements["late_noisy"])
        - np.mean(measurements["uniform_noisy"])
    )
    effect_range = max(effects) - min(effects)
    length_rows = measurements["length_rows"]
    correlations = {}
    for shape in ("late", "uniform"):
        rows = [row for row in length_rows if row[2] == shape]
        lengths = np.asarray([row[0] for row in rows], dtype=float)
        values = np.asarray([row[1] for row in rows], dtype=float)
        correlations[shape] = float(np.corrcoef(lengths, values)[0, 1])
    effect_by_length = {
        key: row["effect"]
        for key, row in measurements["by_length"].items()
    }
    summary = {
        "effects_by_length": effect_by_length,
        "effect_no_noise": effect_no_noise,
        "effect_noise": effect_noise,
        "effect_range": effect_range,
        "late_length_correlation": correlations["late"],
        "uniform_length_correlation": correlations["uniform"],
        "null_mean": float(np.mean(measurements["null_noise"])),
        "auc": rank_auc(
            measurements["uniform_noisy"],
            measurements["late_noisy"],
        ),
        "power": approximate_power(
            0.10,
            float(np.std(measurements["paired_differences"], ddof=1)),
            64,
        ),
    }
    return summary


def checks(summary: dict) -> dict:
    effects = list(summary["effects_by_length"].values())
    result = {
        "effect_noise_free": (
            summary["effect_no_noise"]
            >= THRESHOLDS["effect_noise_free_min"]
        ),
        "effect_noise": (
            summary["effect_noise"] >= THRESHOLDS["effect_noise_min"]
        ),
        "length_stable": (
            summary["effect_range"]
            <= THRESHOLDS["length_effect_range_max"]
            and len(set(np.sign(effects))) == 1
        ),
        "late_length_bias": (
            abs(summary["late_length_correlation"])
            <= THRESHOLDS["length_correlation_abs_max"]
        ),
        "uniform_length_bias": (
            abs(summary["uniform_length_correlation"])
            <= THRESHOLDS["length_correlation_abs_max"]
        ),
        "null_center": (
            abs(summary["null_mean"]) <= THRESHOLDS["null_center_abs_max"]
        ),
        "discrimination": summary["auc"] >= THRESHOLDS["auc_min"],
        "power_at_0_10": (
            summary["power"] >= THRESHOLDS["power_at_0_10_min"]
        ),
    }
    return result


def write_report(path: Path, summary: dict, result_checks: dict) -> None:
    lines = [
        "# Shuffle-Calibrated Reduction-Timing Qualification",
        "",
        f"Qualified: **{'PASS' if all(result_checks.values()) else 'FAIL'}**",
        "",
        "| Check | Measurement | Threshold | Pass |",
        "|---|---:|---:|---|",
    ]
    rows = [
        (
            "Noise-free effect", summary["effect_no_noise"],
            f">= {THRESHOLDS['effect_noise_free_min']:.2f}",
            "effect_noise_free",
        ),
        (
            "Noisy effect", summary["effect_noise"],
            f">= {THRESHOLDS['effect_noise_min']:.2f}",
            "effect_noise",
        ),
        (
            "Length effect range", summary["effect_range"],
            f"<= {THRESHOLDS['length_effect_range_max']:.2f}",
            "length_stable",
        ),
        (
            "Late-shape length correlation",
            summary["late_length_correlation"],
            f"abs <= {THRESHOLDS['length_correlation_abs_max']:.2f}",
            "late_length_bias",
        ),
        (
            "Uniform-shape length correlation",
            summary["uniform_length_correlation"],
            f"abs <= {THRESHOLDS['length_correlation_abs_max']:.2f}",
            "uniform_length_bias",
        ),
        (
            "Calibrated null mean", summary["null_mean"],
            f"abs <= {THRESHOLDS['null_center_abs_max']:.2f}",
            "null_center",
        ),
        (
            "Late-vs-uniform AUC", summary["auc"],
            f">= {THRESHOLDS['auc_min']:.2f}",
            "discrimination",
        ),
        (
            "Power for 0.10 effect", summary["power"],
            f">= {THRESHOLDS['power_at_0_10_min']:.2f}",
            "power_at_0_10",
        ),
    ]
    for label, value, threshold, key in rows:
        lines.append(
            f"| {label} | {value:.4f} | {threshold} | "
            f"{result_checks[key]} |"
        )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default=str(DEFAULT_OUTPUT))
    parser.add_argument("--seed", type=int, default=SEED)
    parser.add_argument("--samples", type=int, default=SAMPLES)
    args = parser.parse_args()
    measurements = collect_measurements(args.seed, args.samples)
    summary = {
        "seed": args.seed,
        "samples_per_scenario": args.samples,
        "shuffles_per_game": SHUFFLES,
        "thresholds": THRESHOLDS,
        "measurements": summarize(measurements),
    }
    result_checks = checks(summary["measurements"])
    summary["checks"] = result_checks
    summary["qualified"] = all(result_checks.values())
    output = Path(args.output_dir)
    atomic_write_json(output / "summary.json", summary)
    atomic_write_csv(output / "measurements.csv", [
        {"measurement": key, "value": value}
        for key, value in summary["measurements"].items()
        if isinstance(value, (int, float))
    ])
    write_report(output / "report.md", summary["measurements"], result_checks)
    print(json.dumps(summary, indent=2))
    return 0 if summary["qualified"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
