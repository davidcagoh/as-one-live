"""Length-conditional retention analysis for matched As One games."""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy.stats import norm

from as_one.analysis.cazalets_semantic import (
    atomic_write_csv,
    atomic_write_json,
)

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_OUTPUT = (
    ROOT / "experiments/cazalets-2025/analysis/"
    "length-conditional-qualification"
)
MIN_CELL_CLUSTERS = 3
MIN_TOTAL_CLUSTERS = 24
MIN_SUPPORT_CELLS = 3
BOOTSTRAPS = 10_000
QUALIFICATION_SIMULATIONS = 10_000
QUALIFICATION_BOOTSTRAPS = 499
SEED = 20251205


def aggregate_clusters(records: list[dict]) -> list[dict]:
    """Average repeated runs so each group/pair/length is one observation."""
    grouped = defaultdict(list)
    for record in records:
        key = (record["group"], record["pair_id"], int(record["match_round"]))
        grouped[key].append(record)
    aggregated = []
    for (group, pair_id, match_round), rows in sorted(grouped.items()):
        aggregated.append({
            "group": group,
            "pair_id": pair_id,
            "match_round": match_round,
            "retention": float(np.mean([
                row["retention"] for row in rows
            ])),
            "log_d0": float(np.mean([row["log_d0"] for row in rows])),
        })
    return aggregated


def _adjusted_cell_difference(rows: list[dict]) -> float | None:
    y = np.asarray([row["retention"] for row in rows], dtype=float)
    is_llm = np.asarray(
        [row["group"] == "llm" for row in rows], dtype=float,
    )
    design = np.column_stack([
        np.ones(len(rows)),
        is_llm,
        np.asarray([row["log_d0"] for row in rows], dtype=float),
    ])
    if np.linalg.matrix_rank(design) < 3:
        return None
    coefficients, *_ = np.linalg.lstsq(design, y, rcond=None)
    return float(-coefficients[1])


def support_cells(
    aggregated: list[dict],
    min_clusters: int = MIN_CELL_CLUSTERS,
) -> tuple[list[dict], list[dict]]:
    by_length = defaultdict(list)
    for row in aggregated:
        by_length[row["match_round"]].append(row)
    rows = []
    supported = []
    for match_round, cell in sorted(by_length.items()):
        human = [row for row in cell if row["group"] == "human"]
        llm = [row for row in cell if row["group"] == "llm"]
        if len(human) < min_clusters or len(llm) < min_clusters:
            continue
        human_mean = float(np.mean([row["retention"] for row in human]))
        llm_mean = float(np.mean([row["retention"] for row in llm]))
        weight = len(human) * len(llm) / (len(human) + len(llm))
        rows.append({
            "match_round": match_round,
            "human_n": len(human),
            "llm_n": len(llm),
            "human_mean": human_mean,
            "llm_mean": llm_mean,
            "difference": human_mean - llm_mean,
            "adjusted_difference": _adjusted_cell_difference(cell),
            "weight": weight,
        })
        supported.extend(cell)
    return rows, supported


def weighted_effect(cells: list[dict], field: str = "difference") -> float:
    if not cells:
        raise ValueError("No supported exact-length cells")
    usable = [cell for cell in cells if cell[field] is not None]
    if not usable:
        raise ValueError(f"No estimable values for {field}")
    weights = np.asarray([cell["weight"] for cell in usable], dtype=float)
    values = np.asarray([cell[field] for cell in usable], dtype=float)
    return float(np.sum(weights * values) / weights.sum())


def fit_effect(
    records: list[dict],
    min_clusters: int = MIN_CELL_CLUSTERS,
    min_total: int = MIN_TOTAL_CLUSTERS,
    min_cells: int = MIN_SUPPORT_CELLS,
) -> dict:
    aggregated = aggregate_clusters(records)
    human_n = len({row["pair_id"] for row in aggregated if row["group"] == "human"})
    llm_n = len({row["pair_id"] for row in aggregated if row["group"] == "llm"})
    if human_n < min_total or llm_n < min_total:
        raise ValueError(
            f"Insufficient clusters: human={human_n}, llm={llm_n}"
        )
    cells, supported = support_cells(aggregated, min_clusters)
    if len(cells) < min_cells:
        raise ValueError(
            f"Only {len(cells)} supported exact-length cells"
        )
    return {
        "estimate": weighted_effect(cells),
        "adjusted_estimate": weighted_effect(cells, "adjusted_difference"),
        "human_clusters": human_n,
        "llm_clusters": llm_n,
        "cells": cells,
        "supported": supported,
    }


def _synthetic_bootstrap(
    records: list[dict], repeats: int, rng: np.random.Generator,
) -> list[float]:
    aggregated = aggregate_clusters(records)
    all_rounds = sorted({
        row["match_round"] for row in aggregated
    })
    effects = np.zeros(repeats, dtype=float)
    total_weights = np.zeros(repeats, dtype=float)
    for match_round in all_rounds:
        cell = [
            row for row in aggregated
            if row["match_round"] == match_round
        ]
        human = [
            row["retention"] for row in cell if row["group"] == "human"
        ]
        llm = [
            row["retention"] for row in cell if row["group"] == "llm"
        ]
        if len(human) < MIN_CELL_CLUSTERS or len(llm) < MIN_CELL_CLUSTERS:
            continue
        human_values = np.asarray(human, dtype=float)
        llm_values = np.asarray(llm, dtype=float)
        human_means = human_values[
            rng.integers(0, len(human_values), (repeats, len(human_values)))
        ].mean(axis=1)
        llm_means = llm_values[
            rng.integers(0, len(llm_values), (repeats, len(llm_values)))
        ].mean(axis=1)
        weight = len(human) * len(llm) / (len(human) + len(llm))
        effects += weight * (human_means - llm_means)
        total_weights += weight
    if np.any(total_weights <= 0):
        raise ValueError("No supported cells")
    return (effects / total_weights).tolist()


def _jackknife(
    records: list[dict], observed: float,
) -> np.ndarray:
    aggregated = aggregate_clusters(records)
    rounds = sorted({row["match_round"] for row in aggregated})
    round_index = {value: index for index, value in enumerate(rounds)}
    rows = len(aggregated)
    counts = {
        group: np.zeros(len(rounds), dtype=float)
        for group in ("human", "llm")
    }
    sums = {
        group: np.zeros(len(rounds), dtype=float)
        for group in ("human", "llm")
    }
    indicators = {
        group: np.zeros((rows, len(rounds)), dtype=float)
        for group in ("human", "llm")
    }
    for index, row in enumerate(aggregated):
        group = row["group"]
        position = round_index[row["match_round"]]
        counts[group][position] += 1
        sums[group][position] += row["retention"]
        indicators[group][index, position] = 1
    deleted_counts = {}
    deleted_sums = {}
    for group in ("human", "llm"):
        cluster_values = np.asarray([
            row["retention"] for row in aggregated
        ], dtype=float)
        deleted_counts[group] = (
            counts[group][None, :] - indicators[group]
        )
        deleted_sums[group] = (
            sums[group][None, :]
            - indicators[group] * cluster_values[:, None]
        )
    human_n = deleted_counts["human"]
    llm_n = deleted_counts["llm"]
    support = (human_n >= MIN_CELL_CLUSTERS) & (llm_n >= MIN_CELL_CLUSTERS)
    weights = np.where(
        support, human_n * llm_n / (human_n + llm_n), 0,
    )
    differences = np.where(
        support,
        deleted_sums["human"] / human_n
        - deleted_sums["llm"] / llm_n,
        0,
    )
    valid = support.sum(axis=1) >= MIN_SUPPORT_CELLS
    values = np.full(rows, observed, dtype=float)
    values[valid] = (
        (weights[valid] * differences[valid]).sum(axis=1)
        / weights[valid].sum(axis=1)
    )
    return values


def bca_interval(
    records: list[dict], repeats: int = BOOTSTRAPS,
    seed: int = SEED,
) -> dict:
    observed = fit_effect(records)["estimate"]
    rng = np.random.default_rng(seed)
    bootstrap = np.asarray(
        _synthetic_bootstrap(records, repeats, rng),
        dtype=float,
    )
    proportion = np.clip(
        (bootstrap < observed).mean(), 1 / (2 * repeats),
        1 - 1 / (2 * repeats),
    )
    z0 = float(norm.ppf(proportion))
    jackknife = _jackknife(records, observed)
    differences = jackknife.mean() - jackknife
    denominator = 6 * (np.sum(differences ** 2) ** 1.5)
    acceleration = (
        float(np.sum(differences ** 3) / denominator)
        if denominator else 0.0
    )
    alphas = []
    for quantile in (0.025, 0.975):
        z_alpha = norm.ppf(quantile)
        adjusted = norm.cdf(
            z0 + (z0 + z_alpha) / (1 - acceleration * (z0 + z_alpha)),
        )
        alphas.append(adjusted)
    low, high = np.quantile(bootstrap, alphas)
    return {
        "estimate": observed,
        "ci_low": float(low),
        "ci_high": float(high),
        "bootstrap_valid_rate": len(bootstrap) / repeats,
        "bias_correction": z0,
        "acceleration": acceleration,
    }


def allocate_lengths(count: int, selection: float) -> list[int]:
    lengths = np.asarray([3, 4, 5])
    base = np.full(len(lengths), MIN_CELL_CLUSTERS, dtype=int)
    remaining = count - int(base.sum())
    if remaining < 0:
        raise ValueError("Sample is too small for supported length cells")
    weights = np.exp(selection * (lengths - lengths.mean()) / 2)
    raw = remaining * weights / weights.sum()
    extra = np.floor(raw).astype(int)
    leftovers = remaining - int(extra.sum())
    order = np.argsort(-(raw - extra))
    extra[order[:leftovers]] += 1
    counts = base + extra
    return np.repeat(lengths, counts).astype(int).tolist()


def synthetic_records(
    effect: float, selection_strength: float,
    rng: np.random.Generator, human_n: int = 28, llm_n: int = 24,
) -> list[dict]:
    records = []
    for group, count in (("human", human_n), ("llm", llm_n)):
        selection = (
            -selection_strength if group == "human" else selection_strength
        )
        match_rounds = allocate_lengths(count, selection)
        rng.shuffle(match_rounds)
        for index, match_round in enumerate(match_rounds):
            condition = effect if group == "human" else 0.0
            retention = 0.85 + 0.02 * match_round + condition
            retention += rng.normal(0, 0.12)
            log_d0 = rng.normal(-0.4, 0.1)
            records.append({
                "group": group,
                "pair_id": f"{group}-{index}",
                "match_round": match_round,
                "retention": float(retention),
                "log_d0": float(log_d0),
            })
    return records


def qualification(
    simulations: int = QUALIFICATION_SIMULATIONS,
    bootstraps: int = QUALIFICATION_BOOTSTRAPS,
    seed: int = SEED,
) -> dict:
    rng = np.random.default_rng(seed)
    effects = []
    null_effects = []
    selection_effects = []
    coverage = 0
    effect_detections = 0
    null_rejections = 0
    selection_recoveries = 0
    failed_fits = 0
    for index in range(simulations):
        effect_records = synthetic_records(0.10, 0.5, rng)
        null_records = synthetic_records(0.0, 0.5, rng)
        try:
            effect_fit = bca_interval(
                effect_records, bootstraps, seed + index,
            )
            null_fit = bca_interval(
                null_records, bootstraps, seed + index + simulations,
            )
        except ValueError:
            failed_fits += 1
            continue
        effects.append(effect_fit["estimate"])
        null_effects.append(null_fit["estimate"])
        if effect_fit["ci_low"] <= 0.10 <= effect_fit["ci_high"]:
            coverage += 1
        if effect_fit["ci_low"] > 0:
            effect_detections += 1
        if null_fit["ci_low"] > 0 or null_fit["ci_high"] < 0:
            null_rejections += 1
        selection_records = synthetic_records(0.10, 1.0, rng)
        selection_estimate = fit_effect(selection_records)["estimate"]
        selection_effects.append(selection_estimate)
        selection_recoveries += abs(selection_estimate - 0.10) <= 0.03
    valid = len(effects)
    return {
        "simulations": simulations,
        "valid_simulations": valid,
        "failed_fits": failed_fits,
        "bias": float(np.mean(effects) - 0.10),
        "coverage": coverage / valid,
        "type_i_error": null_rejections / valid,
        "power": effect_detections / valid,
        "selection_recovery_rate": selection_recoveries / valid,
        "mean_estimate": float(np.mean(effects)),
    }


def run_analysis(args: argparse.Namespace) -> int:
    records = json.loads(Path(args.records).read_text(encoding="utf-8"))
    interval = bca_interval(records, args.bootstraps, args.seed)
    fitted = fit_effect(records)
    output = Path(args.output_dir)
    atomic_write_json(output / "summary.json", {
        "interval": interval,
        "human_clusters": fitted["human_clusters"],
        "llm_clusters": fitted["llm_clusters"],
        "adjusted_estimate": fitted["adjusted_estimate"],
    })
    atomic_write_csv(output / "cells.csv", fitted["cells"])
    print(json.dumps(interval, indent=2))
    return 0


def write_qualification_report(path: Path, summary: dict) -> None:
    lines = [
        "# Length-Conditional Retention Qualification",
        "",
        f"Qualified: **{'PASS' if summary['qualified'] else 'FAIL'}**",
        "",
        "| Check | Measurement | Threshold | Pass |",
        "|---|---:|---:|---|",
        (
            f"| Absolute bias | {summary['bias']:.4f} | <= 0.01 | "
            f"{summary['checks']['bias']} |"
        ),
        (
            f"| 95% coverage | {summary['coverage']:.4f} | >= 0.90 | "
            f"{summary['checks']['coverage']} |"
        ),
        (
            f"| Type-I error | {summary['type_i_error']:.4f} | "
            f"0.03-0.07 | {summary['checks']['type_i_error']} |"
        ),
        (
            f"| Power | {summary['power']:.4f} | >= 0.80 | "
            f"{summary['checks']['power']} |"
        ),
        (
            f"| Failed fits | {summary['failed_fits']} | 0 | "
            f"{summary['checks']['support']} |"
        ),
        "",
        f"Simulations: {summary['simulations']}.",
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")


def run_qualification(args: argparse.Namespace) -> int:
    summary = qualification(args.simulations, args.bootstraps, args.seed)
    checks = {
        "bias": abs(summary["bias"]) <= 0.01,
        "coverage": summary["coverage"] >= 0.90,
        "type_i_error": 0.03 <= summary["type_i_error"] <= 0.07,
        "power": summary["power"] >= 0.80,
        "support": summary["failed_fits"] == 0,
    }
    summary["checks"] = checks
    summary["qualified"] = all(checks.values())
    output = Path(args.output_dir)
    atomic_write_json(output / "summary.json", summary)
    atomic_write_csv(output / "summary.csv", [
        {"measurement": key, "value": value}
        for key, value in summary.items()
        if not isinstance(value, dict)
    ])
    write_qualification_report(output / "report.md", summary)
    print(json.dumps(summary, indent=2))
    return 0 if summary["qualified"] else 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    qualification_parser = subparsers.add_parser("qualify")
    qualification_parser.add_argument(
        "--output-dir", default=str(DEFAULT_OUTPUT),
    )
    qualification_parser.add_argument(
        "--simulations", type=int, default=QUALIFICATION_SIMULATIONS,
    )
    qualification_parser.add_argument(
        "--bootstraps", type=int, default=QUALIFICATION_BOOTSTRAPS,
    )
    qualification_parser.add_argument("--seed", type=int, default=SEED)
    qualification_parser.set_defaults(handler=run_qualification)
    analysis = subparsers.add_parser("analyze")
    analysis.add_argument("--records", required=True)
    analysis.add_argument("--output-dir", required=True)
    analysis.add_argument("--bootstraps", type=int, default=BOOTSTRAPS)
    analysis.add_argument("--seed", type=int, default=SEED)
    analysis.set_defaults(handler=run_analysis)
    return parser


def main() -> int:
    args = build_parser().parse_args()
    return args.handler(args)


if __name__ == "__main__":
    raise SystemExit(main())
