"""Qualify whole-path trajectory metrics on known synthetic shapes."""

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
    largest_drop_share,
    late_retention_area,
    path_efficiency,
)

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_OUTPUT = (
    ROOT / "experiments/cazalets-2025/analysis/"
    "trajectory-shape-qualification"
)
SEED = 20251205
SAMPLES = 2000
THRESHOLDS = {
    "area_effect_noise_free_min": 0.20,
    "area_effect_noise_min": 0.15,
    "length_effect_range_max": 0.10,
    "length_correlation_abs_max": 0.20,
    "area_auc_min": 0.80,
    "largest_drop_auc_min": 0.75,
    "path_efficiency_auc_min": 0.75,
    "power_at_0_10_min": 0.80,
}


def synthetic_game(
    transitions: int, shape: str, noise: float,
    rng: np.random.Generator,
) -> tuple[list[tuple[str, str]], np.ndarray]:
    if transitions < 3:
        raise ValueError("Synthetic matched games need at least 3 transitions")
    u = np.linspace(0, 1, transitions + 1)
    if shape == "abrupt":
        values = np.ones(transitions + 1)
    elif shape == "linear":
        values = 1 - u
    elif shape == "exponential":
        values = np.exp(-3 * u)
    elif shape == "wandering":
        walk = np.cumsum(rng.normal(0, 0.06, transitions))
        values = np.concatenate([[0.8], 0.8 + walk])
        values = np.clip(values, 0.2, 1.5)
    else:
        raise ValueError(f"Unknown synthetic shape: {shape}")
    values[-1] = 0.0
    if noise:
        values[:-1] = np.clip(
            values[:-1] + rng.normal(0, noise, transitions),
            0,
            2,
        )
    pairs = [(f"a{index}", f"b{index}") for index in range(transitions)]
    pairs.append((f"match-{transitions}", f"match-{transitions}"))
    return pairs, values


def shape_metrics(transitions: int, shape: str, noise: float,
                  rng: np.random.Generator) -> dict:
    pairs, distances = synthetic_game(transitions, shape, noise, rng)
    return {
        "late_retention_area": late_retention_area(pairs, distances),
        "largest_drop_share": largest_drop_share(pairs, distances),
        "path_efficiency": path_efficiency(pairs, distances),
    }


def rank_auc(negative: list[float], positive: list[float]) -> float:
    """Probability that a positive sample exceeds a negative sample."""
    neg = np.asarray(negative, dtype=float)
    pos = np.asarray(positive, dtype=float)
    comparisons = (pos[:, None] > neg[None, :]).astype(float)
    comparisons += 0.5 * (pos[:, None] == neg[None, :])
    return float(comparisons.mean())


def sample_metric(transitions: int, shape: str, noise: float,
                  metric: str, rng: np.random.Generator,
                  samples: int = SAMPLES) -> list[float]:
    values = []
    for _ in range(samples):
        value = shape_metrics(transitions, shape, noise, rng)[metric]
        if value is not None and np.isfinite(value):
            values.append(float(value))
    return values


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


def collect_samples(seed: int, samples: int) -> dict:
    rng = np.random.default_rng(seed)
    values = {
        "no_noise_abrupt": sample_metric(
            8, "abrupt", 0.0, "late_retention_area", rng, samples,
        ),
        "no_noise_linear": sample_metric(
            8, "linear", 0.0, "late_retention_area", rng, samples,
        ),
        "noisy_abrupt": sample_metric(
            8, "abrupt", 0.10, "late_retention_area", rng, samples,
        ),
        "noisy_linear": sample_metric(
            8, "linear", 0.10, "late_retention_area", rng, samples,
        ),
        "abrupt_drop": sample_metric(
            8, "abrupt", 0.10, "largest_drop_share", rng, samples,
        ),
        "linear_drop": sample_metric(
            8, "linear", 0.10, "largest_drop_share", rng, samples,
        ),
        "linear_path": sample_metric(
            8, "linear", 0.10, "path_efficiency", rng, samples,
        ),
        "wandering_path": sample_metric(
            8, "wandering", 0.10, "path_efficiency", rng, samples,
        ),
    }
    values["gradual_by_length"] = {}
    values["abrupt_by_length"] = {}
    for transitions in (4, 8, 16):
        values["abrupt_by_length"][str(transitions)] = sample_metric(
            transitions, "abrupt", 0.10,
            "late_retention_area", rng, samples,
        )
        values["gradual_by_length"][str(transitions)] = sample_metric(
            transitions, "linear", 0.10,
            "late_retention_area", rng, samples,
        )
    values["paired_differences"] = sample_paired_differences(rng)
    return values


def sample_paired_differences(rng: np.random.Generator) -> list[float]:
    differences = []
    for _ in range(1000):
        transitions = int(rng.integers(4, 17))
        abrupt = shape_metrics(
            transitions, "abrupt", 0.10, rng,
        )["late_retention_area"]
        gradual = shape_metrics(
            transitions, "linear", 0.10, rng,
        )["late_retention_area"]
        differences.append(abrupt - gradual)
    return differences


def measurements_from_samples(values: dict) -> dict:
    length_effects = {
        transitions: float(
            np.median(values["abrupt_by_length"][transitions])
            - np.median(values["gradual_by_length"][transitions])
        )
        for transitions in values["gradual_by_length"]
    }
    length_values = np.concatenate([
        np.full(len(samples), int(transitions))
        for transitions, samples in values["gradual_by_length"].items()
    ])
    area_values = np.concatenate(list(values["gradual_by_length"].values()))
    length_correlation = float(np.corrcoef(length_values, area_values)[0, 1])
    paired_differences = values["paired_differences"]
    power = approximate_power(0.10, float(np.std(paired_differences, ddof=1)), 64)
    effect_no_noise = float(
        np.median(values["no_noise_abrupt"])
        - np.median(values["no_noise_linear"])
    )
    effect_noise = float(
        np.median(values["noisy_abrupt"])
        - np.median(values["noisy_linear"])
    )
    effect_range = max(length_effects.values()) - min(length_effects.values())
    return {
        "area_effect_noise_free": effect_no_noise,
        "area_effect_noise": effect_noise,
        "area_effect_by_length": length_effects,
        "area_effect_range": effect_range,
        "area_length_correlation": length_correlation,
        "area_auc": rank_auc(values["noisy_linear"], values["noisy_abrupt"]),
        "largest_drop_auc": rank_auc(
            values["linear_drop"], values["abrupt_drop"],
        ),
        "path_efficiency_auc": rank_auc(
            values["wandering_path"], values["linear_path"],
        ),
        "paired_difference_sd": float(np.std(paired_differences, ddof=1)),
        "power_at_0_10": power,
    }


def qualification_checks(measurements: dict) -> dict:
    length_effects = measurements["area_effect_by_length"]
    checks = {
        "area_effect_noise_free": (
            measurements["area_effect_noise_free"]
            >= THRESHOLDS["area_effect_noise_free_min"]
        ),
        "area_effect_noise": (
            measurements["area_effect_noise"]
            >= THRESHOLDS["area_effect_noise_min"]
        ),
        "area_length_stable": (
            measurements["area_effect_range"]
            <= THRESHOLDS["length_effect_range_max"]
            and len(set(np.sign(list(length_effects.values())))) == 1
        ),
        "area_length_bias": (
            abs(measurements["area_length_correlation"])
            <= THRESHOLDS["length_correlation_abs_max"]
        ),
        "area_discrimination": (
            measurements["area_auc"] >= THRESHOLDS["area_auc_min"]
        ),
        "largest_drop_discrimination": (
            measurements["largest_drop_auc"]
            >= THRESHOLDS["largest_drop_auc_min"]
        ),
        "path_efficiency_discrimination": (
            measurements["path_efficiency_auc"]
            >= THRESHOLDS["path_efficiency_auc_min"]
        ),
        "power_at_0_10": (
            measurements["power_at_0_10"]
            >= THRESHOLDS["power_at_0_10_min"]
        ),
    }
    return checks


def qualify(seed: int = SEED, samples: int = SAMPLES) -> dict:
    measurements = measurements_from_samples(collect_samples(seed, samples))
    checks = qualification_checks(measurements)
    return {
        "seed": seed,
        "samples_per_scenario": samples,
        "thresholds": THRESHOLDS,
        "measurements": measurements,
        "checks": checks,
        "qualified": all(checks.values()),
    }


def write_report(path: Path, summary: dict) -> None:
    measurements = summary["measurements"]
    lines = [
        "# Whole-Path Metric Qualification",
        "",
        f"Qualified: **{'PASS' if summary['qualified'] else 'FAIL'}**",
        "",
        "| Check | Measurement | Threshold | Pass |",
        "|---|---:|---:|---|",
        (
            f"| Noise-free area effect | "
            f"{measurements['area_effect_noise_free']:.4f} | "
            f">= {THRESHOLDS['area_effect_noise_free_min']:.2f} | "
            f"{summary['checks']['area_effect_noise_free']} |"
        ),
        (
            f"| Noisy area effect | "
            f"{measurements['area_effect_noise']:.4f} | "
            f">= {THRESHOLDS['area_effect_noise_min']:.2f} | "
            f"{summary['checks']['area_effect_noise']} |"
        ),
        (
            f"| Length effect range | "
            f"{measurements['area_effect_range']:.4f} | "
            f"<= {THRESHOLDS['length_effect_range_max']:.2f} | "
            f"{summary['checks']['area_length_stable']} |"
        ),
        (
            f"| Gradual area vs length correlation | "
            f"{measurements['area_length_correlation']:.4f} | "
            f"abs <= {THRESHOLDS['length_correlation_abs_max']:.2f} | "
            f"{summary['checks']['area_length_bias']} |"
        ),
        (
            f"| Abrupt-vs-gradual AUC | "
            f"{measurements['area_auc']:.4f} | "
            f">= {THRESHOLDS['area_auc_min']:.2f} | "
            f"{summary['checks']['area_discrimination']} |"
        ),
        (
            f"| Largest-drop AUC | "
            f"{measurements['largest_drop_auc']:.4f} | "
            f">= {THRESHOLDS['largest_drop_auc_min']:.2f} | "
            f"{summary['checks']['largest_drop_discrimination']} |"
        ),
        (
            f"| Path-efficiency AUC | "
            f"{measurements['path_efficiency_auc']:.4f} | "
            f">= {THRESHOLDS['path_efficiency_auc_min']:.2f} | "
            f"{summary['checks']['path_efficiency_discrimination']} |"
        ),
        (
            f"| Power for 0.10 difference | "
            f"{measurements['power_at_0_10']:.4f} | "
            f">= {THRESHOLDS['power_at_0_10_min']:.2f} | "
            f"{summary['checks']['power_at_0_10']} |"
        ),
        "",
        (
            f"Seed: `{summary['seed']}`. Samples per scenario: "
            f"{summary['samples_per_scenario']}."
        ),
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default=str(DEFAULT_OUTPUT))
    parser.add_argument("--seed", type=int, default=SEED)
    parser.add_argument("--samples", type=int, default=SAMPLES)
    args = parser.parse_args()
    summary = qualify(args.seed, args.samples)
    output = Path(args.output_dir)
    atomic_write_json(output / "summary.json", summary)
    measurements = summary["measurements"]
    atomic_write_csv(output / "measurements.csv", [
        {"measurement": key, "value": value}
        for key, value in measurements.items()
        if isinstance(value, (int, float))
    ])
    write_report(output / "report.md", summary)
    print(json.dumps(summary, indent=2))
    return 0 if summary["qualified"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
