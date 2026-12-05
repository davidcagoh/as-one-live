"""Semantic trajectory metrics for As One word sequences."""

from __future__ import annotations

import numpy as np


def normalize_rows(values: np.ndarray) -> np.ndarray:
    values = np.asarray(values, dtype=float)
    norms = np.linalg.norm(values, axis=1, keepdims=True)
    if np.any(norms == 0):
        raise ValueError("Embedding vectors must be non-zero")
    return values / norms


def pair_distances(
    player_a: np.ndarray,
    player_b: np.ndarray,
) -> np.ndarray:
    a = normalize_rows(player_a)
    b = normalize_rows(player_b)
    if a.shape != b.shape:
        raise ValueError("Player embedding sequences must have equal shape")
    return np.clip(1 - np.sum(a * b, axis=1), 0, 2)


def mirroring_distances(
    player_a: np.ndarray,
    player_b: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    a = normalize_rows(player_a)
    b = normalize_rows(player_b)
    if a.shape != b.shape:
        raise ValueError("Mirroring needs equally sized sequences")
    if len(a) < 2:
        return np.array([]), np.array([])
    distance_a = np.clip(1 - np.sum(a[1:] * b[:-1], axis=1), 0, 2)
    distance_b = np.clip(1 - np.sum(b[1:] * a[:-1], axis=1), 0, 2)
    return distance_a, distance_b


def balancing_distances(
    player_a: np.ndarray,
    player_b: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    a = normalize_rows(player_a)
    b = normalize_rows(player_b)
    if a.shape != b.shape:
        raise ValueError("Balancing needs equally sized sequences")
    if len(a) < 2:
        return np.array([]), np.array([])
    centroids = normalize_rows((a[:-1] + b[:-1]) / 2)
    distance_a = np.clip(1 - np.sum(a[1:] * centroids, axis=1), 0, 2)
    distance_b = np.clip(1 - np.sum(b[1:] * centroids, axis=1), 0, 2)
    return distance_a, distance_b


def trajectory_area(distances: np.ndarray) -> float:
    values = np.asarray(distances, dtype=float)
    if not len(values):
        raise ValueError("Trajectory cannot be empty")
    if len(values) == 1:
        return float(values[0])
    return float(np.trapezoid(values))


def summarize_trajectory(
    distances: np.ndarray,
    mirroring_a: np.ndarray,
    mirroring_b: np.ndarray,
    balancing_a: np.ndarray,
    balancing_b: np.ndarray,
) -> dict:
    values = np.asarray(distances, dtype=float)
    if len(values) != len(mirroring_a) + 1:
        raise ValueError("Distance trajectory and lagged metrics disagree")
    initial = float(values[0])
    terminal = float(values[-1])
    reduction = (initial - terminal) / initial if initial > 0 else 0.0
    return {
        "rounds": len(values),
        "initial_distance": initial,
        "minimum_distance": float(values.min()),
        "mean_distance": float(values.mean()),
        "terminal_distance": terminal,
        "distance_area": trajectory_area(values),
        "normalized_reduction": float(reduction),
        "mirroring_a_mean": (
            float(np.mean(mirroring_a)) if len(mirroring_a) else float("nan")
        ),
        "mirroring_b_mean": (
            float(np.mean(mirroring_b)) if len(mirroring_b) else float("nan")
        ),
        "balancing_a_mean": (
            float(np.mean(balancing_a)) if len(balancing_a) else float("nan")
        ),
        "balancing_b_mean": (
            float(np.mean(balancing_b)) if len(balancing_b) else float("nan")
        ),
    }


def interpolate_trajectory(
    distances: np.ndarray,
    points: int = 11,
) -> np.ndarray:
    values = np.asarray(distances, dtype=float)
    if not len(values):
        raise ValueError("Trajectory cannot be empty")
    if len(values) == 1:
        return np.full(points, values[0])
    source = np.linspace(0, 1, len(values))
    target = np.linspace(0, 1, points)
    return np.interp(target, source, values)


def bootstrap_ci(
    values: list[float],
    rng: np.random.Generator,
    repetitions: int = 1000,
) -> tuple[float, float]:
    data = np.asarray(values, dtype=float)
    if not len(data):
        raise ValueError("Bootstrap sample cannot be empty")
    indices = rng.integers(0, len(data), size=(repetitions, len(data)))
    means = data[indices].mean(axis=1)
    return float(np.quantile(means, 0.025)), float(np.quantile(means, 0.975))
