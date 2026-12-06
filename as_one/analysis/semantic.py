"""Semantic trajectory metrics for As One word sequences."""

from __future__ import annotations

import numpy as np

# np.trapezoid was added in NumPy 2.0; np.trapz is the 1.x name for
# the same function (deprecated in 2.0 but still present). Prefer the
# modern name and fall back, so the analysis code runs on both.
_trapezoid = getattr(np, "trapezoid", None)
if _trapezoid is None:
    _trapezoid = np.trapz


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


def zero_exact_match_distances(
    pairs: list[tuple[str, str]],
    distances: np.ndarray,
) -> np.ndarray:
    """Make equal words exactly zero before any trajectory summary."""
    if len(pairs) != len(distances):
        raise ValueError("Word pairs and distances must have equal length")
    values = np.asarray(distances, dtype=float).copy()
    for index, (word_a, word_b) in enumerate(pairs):
        if word_a == word_b:
            values[index] = 0.0
    return values


def terminal_collapse_fraction(
    pairs: list[tuple[str, str]],
    distances: np.ndarray,
    min_transitions: int = 3,
) -> float | None:
    """Return pre-match distance divided by initial distance.

    The first observed simultaneous pair is time zero. A qualifying match
    therefore needs at least three subsequent transitions and an exact
    terminal-word match.
    """
    values = zero_exact_match_distances(pairs, distances)
    if len(pairs) < min_transitions + 1:
        return None
    if pairs[-1][0] != pairs[-1][1] or values[0] <= 1e-12:
        return None
    return float(values[-2] / values[0])


def nonterminal_mean_ratio(
    pairs: list[tuple[str, str]],
    distances: np.ndarray,
) -> float | None:
    """Return mean nonterminal distance relative to the initial pair."""
    values = zero_exact_match_distances(pairs, distances)
    if values[0] <= 1e-12:
        return None
    nonterminal = values[:-1] if pairs[-1][0] == pairs[-1][1] else values
    return float(nonterminal.mean() / values[0])


def retention_score(
    pairs: list[tuple[str, str]],
    distances: np.ndarray,
    min_transitions: int = 3,
) -> float | None:
    """Return mean pre-match separation for a qualifying exact match."""
    values = zero_exact_match_distances(pairs, distances)
    if len(values) < min_transitions + 1:
        return None
    if pairs[-1][0] != pairs[-1][1] or values[0] <= 1e-12:
        return None
    return float((values[:-1] / values[0]).mean())


def normalized_pre_match_curve(
    pairs: list[tuple[str, str]],
    distances: np.ndarray,
    points: int = 11,
) -> np.ndarray | None:
    """Return the matched game's start-to-last-nonmatch distance curve."""
    values = zero_exact_match_distances(pairs, distances)
    if len(values) < 4 or pairs[-1][0] != pairs[-1][1]:
        return None
    if values[0] <= 1e-12:
        return None
    return interpolate_trajectory(values[:-1] / values[0], points)


def late_retention_area(
    pairs: list[tuple[str, str]],
    distances: np.ndarray,
    points: int = 11,
) -> float | None:
    """Integrate normalized separation over pre-match game progress."""
    curve = normalized_pre_match_curve(pairs, distances, points)
    if curve is None:
        return None
    return float(_trapezoid(curve, dx=1 / (points - 1)))


def largest_drop_share(
    pairs: list[tuple[str, str]],
    distances: np.ndarray,
) -> float | None:
    """Return the largest positive drop's share of all positive drops."""
    values = zero_exact_match_distances(pairs, distances)
    if len(values) < 4 or pairs[-1][0] != pairs[-1][1]:
        return None
    drops = np.maximum(values[:-1] - values[1:], 0)
    total = float(drops.sum())
    if total <= 1e-12:
        return None
    return float(drops.max() / total)


def path_efficiency(
    pairs: list[tuple[str, str]],
    distances: np.ndarray,
) -> float | None:
    """Return net reduction divided by total variation."""
    values = zero_exact_match_distances(pairs, distances)
    if len(values) < 4 or values[0] <= 1e-12:
        return None
    normalized = values / values[0]
    total_variation = float(np.abs(np.diff(normalized)).sum())
    if total_variation <= 1e-12:
        return None
    net_reduction = abs(float(normalized[0] - normalized[-1]))
    return net_reduction / total_variation


def reduction_timing_index(
    pairs: list[tuple[str, str]],
    distances: np.ndarray,
) -> float | None:
    """Locate positive semantic reductions relative to uniform timing."""
    values = zero_exact_match_distances(pairs, distances)
    if len(values) < 4 or pairs[-1][0] != pairs[-1][1]:
        return None
    drops = np.maximum(values[:-1] - values[1:], 0)
    total = float(drops.sum())
    if total <= 1e-12:
        return None
    transitions = len(values) - 1
    times = np.arange(1, transitions + 1) / transitions
    centroid = float((times * drops).sum() / total)
    uniform = (transitions + 1) / (2 * transitions)
    return (centroid - uniform) / (1 - uniform)


def calibrated_timing_index(
    observed: float,
    shuffled: list[float],
) -> float:
    """Subtract the within-game shuffled-timing baseline."""
    finite = [
        float(value) for value in shuffled if np.isfinite(float(value))
    ]
    if not finite:
        raise ValueError("Shuffled timing sample cannot be empty")
    return float(observed - np.median(finite))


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
    return float(_trapezoid(values))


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
