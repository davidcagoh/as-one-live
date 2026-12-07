"""Generate the three deterministic figures defined by the paper contract."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import os
import re
import statistics
import tempfile
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import matplotlib
import numpy as np
from matplotlib.figure import Figure
from matplotlib.lines import Line2D

from as_one.analysis.semantic import path_efficiency
from as_one.batch import compatible_result

matplotlib.use("Agg")
matplotlib.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8,
    "svg.fonttype": "none",
    "axes.spines.top": False,
    "axes.spines.right": False,
})

SEED = 20251205
BOOTSTRAP_REPETITIONS = 10_000
CAP = 16
FIGURE_FILENAMES = {
    "fig1": "fig1-fixed-start-convergence.svg",
    "fig2": "fig2-path-efficiency-explainer.svg",
    "fig3": "fig3-path-efficiency-populations.svg",
}
OKABE_ITO = {
    "orange": "#E69F00",
    "sky": "#56B4E9",
    "green": "#009E73",
    "yellow": "#F0E442",
    "blue": "#0072B2",
    "vermillion": "#D55E00",
    "purple": "#CC79A7",
    "black": "#000000",
}

SOURCE_PINS = {
    "F1-HUMAN": (
        (
            "experiments/cazalets-2025/human-baseline/data/derived/"
            "fixed-start-nonidentical-83.json"
        ),
        "45288f1b7d6e7a179a9c18eabd5ec41d68a3c5f8350c07c63bbdf46a1f2c9f9d",
    ),
    "F1-SOL": (
        (
            "experiments/cazalets-2025/model-replications/"
            "gpt-6.2-sol-r16-reasoning-low/runs/"
            "cazalets-gpt-6-2-sol-r16-89ba163a-dc2fb485/manifest.json"
        ),
        "f693ef4d6d9758c20d6b1878ac518171a3f3b8425c83a5befc9dc61bbc6b7b8b",
    ),
    "F1-DS": (
        (
            "experiments/cazalets-2025/model-replications/"
            "deepseek-v4.1-flash-r16-t1-reasoning-none/runs/"
            "cazalets-deepseek-v4-1-flash-r16-t1.0-89ba163a-ae0fc9a6/"
            "manifest.json"
        ),
        "e59e06ad9db2dc7e2ecd2f57f735a48404749c1000f712315dc1bbf15054c899",
    ),
    "F1-GLM": (
        (
            "experiments/cazalets-2025/model-replications/glm-5.3-panel/runs/"
            "fixed-start/glm-glm/glm53-fixed-start-glm-glm-v1/manifest.json"
        ),
        "c618258b0a288c0a146b3c804d95595ee7886354aede6b060b49751ccf813057",
    ),
    "F1-CHECK": (
        (
            "experiments/cazalets-2025/analysis/fixed-start-corrected-83/"
            "summary.json"
        ),
        "1046f3eed99f296d1012ec5cd84ad4ff02d83742c8a0acbc8ba01356797d4662",
    ),
    "F1-CODE": ("as_one/batch.py", None),
    "F2-HUMAN": (
        (
            "experiments/cazalets-2025/analysis/semantic-dyads/minilm/exact/"
            "trajectories.csv"
        ),
        "3f6e2e52c94fa41cdaba7abaabd171cab500bd2017ba5a225fe11f8b8cfaaa51",
    ),
    "F2-GLM": (
        (
            "experiments/cazalets-2025/analysis/glm-5.3-panel/trajectories/"
            "minilm/exact/trajectories.csv"
        ),
        "186e9e66747ca6843af03adc6c370f8cdffe8adb9fba91a78312f84ab881a30e",
    ),
    "F2-HUMAN-MANIFEST": (
        (
            "experiments/cazalets-2025/analysis/semantic-dyads/minilm/exact/"
            "manifest.json"
        ),
        "ed78ec18b1786629766c9471fb24981c47dd628d1bf00278ced8f438740f0666",
    ),
    "F2-GLM-MANIFEST": (
        (
            "experiments/cazalets-2025/analysis/glm-5.3-panel/trajectories/"
            "minilm/exact/manifest.json"
        ),
        "a2d6329f18f0deb0a6fb21c15d03457ff16ff6fa6dcf48d11e6ec10d4d6b1be5",
    ),
    "F2-PACKET": (
        (
            "experiments/cazalets-2025/human-baseline/data/derived/"
            "fixed-start-nonidentical-83.json"
        ),
        "45288f1b7d6e7a179a9c18eabd5ec41d68a3c5f8350c07c63bbdf46a1f2c9f9d",
    ),
    "F2-CODE": (
        "as_one/analysis/semantic.py",
        "d1f721586a02b519fb5355d021fd9d50805cfde35922aaf30e58734c771c3832",
    ),
    "F3-HUMAN": (
        (
            "experiments/cazalets-2025/analysis/semantic-dyads/minilm/exact/"
            "trajectories.csv"
        ),
        "3f6e2e52c94fa41cdaba7abaabd171cab500bd2017ba5a225fe11f8b8cfaaa51",
    ),
    "F3-GLM": (
        (
            "experiments/cazalets-2025/analysis/glm-5.3-panel/trajectories/"
            "minilm/exact/trajectories.csv"
        ),
        "186e9e66747ca6843af03adc6c370f8cdffe8adb9fba91a78312f84ab881a30e",
    ),
    "F3-ALL": (
        (
            "experiments/cazalets-2025/analysis/trajectories-complete/minilm/"
            "exact/trajectories.csv"
        ),
        "a6a48ae678912e8c38b5cf0eb016d5ac5418b4f77cb0fca55dd769c0ca016ec1",
    ),
    "F3-ALL-MANIFEST": (
        (
            "experiments/cazalets-2025/analysis/trajectories-complete/minilm/"
            "exact/manifest.json"
        ),
        "c07083464d294c710632383167bebcf64e1e950f76b7765c65a4322b20d5cd37",
    ),
    "F3-CODE": (
        "as_one/analysis/semantic.py",
        "d1f721586a02b519fb5355d021fd9d50805cfde35922aaf30e58734c771c3832",
    ),
    "F3-DECISION": (
        "experiments/cazalets-2025/analysis/glm-5.3-panel/decision-record.json",
        "88fcec58f0f58243be626a9200e93558a06d746f630e9df6af4bd6a472e3d692",
    ),
}

FIGURE_SOURCES = {
    "fig1": (
        "F1-HUMAN", "F1-SOL", "F1-DS", "F1-GLM", "F1-CHECK", "F1-CODE",
    ),
    "fig2": (
        "F2-HUMAN", "F2-GLM", "F2-HUMAN-MANIFEST", "F2-GLM-MANIFEST",
        "F2-PACKET", "F2-CODE",
    ),
    "fig3": (
        "F3-HUMAN", "F3-GLM", "F3-ALL", "F3-ALL-MANIFEST", "F3-CODE",
        "F3-DECISION",
    ),
}

MODEL_RUNS = (
    {
        "name": "Sol self-play",
        "label": "Sol self",
        "run": (
            "experiments/cazalets-2025/model-replications/"
            "gpt-6.2-sol-r16-reasoning-low/runs/"
            "cazalets-gpt-6-2-sol-r16-89ba163a-dc2fb485"
        ),
        "model": "gpt-6.2-sol",
        "repetitions": 3,
    },
    {
        "name": "DeepSeek self-play",
        "label": "DeepSeek self",
        "run": (
            "experiments/cazalets-2025/model-replications/"
            "deepseek-v4.1-flash-r16-t1-reasoning-none/runs/"
            "cazalets-deepseek-v4-1-flash-r16-t1.0-89ba163a-ae0fc9a6"
        ),
        "model": "deepseek-v4.1-flash",
        "repetitions": 1,
    },
    {
        "name": "GLM-5.3 self-play",
        "label": "GLM-5.3 self",
        "run": (
            "experiments/cazalets-2025/model-replications/glm-5.3-panel/"
            "runs/fixed-start/glm-glm/glm53-fixed-start-glm-glm-v1"
        ),
        "model": "glm-5.3",
        "repetitions": 3,
    },
)

POPULATIONS = (
    ("human-human", "Human-human", "human"),
    ("deepseek-glm", "DeepSeek to GLM", "mixed"),
    ("deepseek-sol", "DeepSeek to Sol", "mixed"),
    ("glm-deepseek", "GLM to DeepSeek", "mixed"),
    ("glm-sol", "GLM to Sol", "mixed"),
    ("sol-deepseek", "Sol to DeepSeek", "mixed"),
    ("sol-glm", "Sol to GLM", "mixed"),
    ("deepseek-deepseek", "DeepSeek self-play", "self"),
    ("glm-glm", "GLM-5.3 self-play", "self"),
    ("sol-sol", "Sol self-play", "self"),
)

EXPECTED_FIGURE3 = {
    "human-human": (33, 87, 0.5619, 0.5346),
    "deepseek-glm": (63, 87, 0.6834, 0.6977),
    "deepseek-sol": (22, 32, 0.6464, 0.6779),
    "glm-deepseek": (66, 87, 0.6345, 0.6426),
    "glm-sol": (59, 87, 0.6754, 0.6690),
    "sol-deepseek": (21, 32, 0.6221, 0.5860),
    "sol-glm": (52, 87, 0.6458, 0.6551),
    "deepseek-deepseek": (10, 87, 0.7500, 0.7590),
    "glm-glm": (36, 87, 0.7210, 0.7547),
    "sol-sol": (11, 87, 0.7235, 0.7243),
}


@dataclass(frozen=True)
class Figure1Row:
    name: str
    label: str
    game_means: np.ndarray
    curve: np.ndarray
    band_low: np.ndarray
    band_high: np.ndarray
    mean: float
    interval: tuple[float, float]
    matched_units: int
    units: int
    excluded_results: int


@dataclass(frozen=True)
class Figure1Data:
    game_ids: tuple[str, ...]
    rows: tuple[Figure1Row, ...]


def _atomic_write_bytes(path: Path, value: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor, temporary = tempfile.mkstemp(dir=path.parent, suffix=".tmp")
    try:
        with os.fdopen(descriptor, "wb") as stream:
            stream.write(value)
        os.replace(temporary, path)
    except BaseException:
        try:
            os.unlink(temporary)
        except OSError:
            pass
        raise


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _read_json(path: Path) -> dict:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError(f"Cannot read JSON source {path}") from error
    if not isinstance(value, dict):
        raise TypeError(f"{path} must contain a JSON object")
    return value


def _read_csv(path: Path) -> list[dict[str, str]]:
    try:
        with path.open(newline="", encoding="utf-8") as source:
            rows = list(csv.DictReader(source))
    except OSError as error:
        raise ValueError(f"Cannot read CSV source {path}") from error
    required = {
        "population", "unit_id", "round_index", "player_a_word",
        "player_b_word", "distance",
    }
    if not rows or not required.issubset(rows[0]):
        raise ValueError(f"{path} must contain trajectory CSV fields")
    for row in rows:
        if any(row.get(name) in (None, "") for name in required):
            raise ValueError(f"{path} contains a missing trajectory field")
    return rows


def _validate_inputs(root: Path, source_ids: tuple[str, ...]) -> dict[str, dict]:
    grouped: dict[str, list[tuple[str, str | None]]] = defaultdict(list)
    for source_id in source_ids:
        relative, expected = SOURCE_PINS[source_id]
        grouped[relative].append((source_id, expected))

    inputs = {}
    for relative, identities in sorted(grouped.items()):
        path = root / relative
        if not path.is_file():
            raise FileNotFoundError(f"Missing figure source: {relative}")
        actual = _sha256(path)
        expected_hashes = {
            expected for _, expected in identities if expected is not None
        }
        if len(expected_hashes) > 1:
            raise ValueError(f"Conflicting pins for {relative}")
        if expected_hashes and actual not in expected_hashes:
            expected = next(iter(expected_hashes))
            raise ValueError(
                f"Source hash mismatch for {relative}: "
                f"expected {expected}, found {actual}"
            )
        inputs[relative] = {
            "source_ids": sorted(source_id for source_id, _ in identities),
            "sha256": actual,
        }
    return inputs


def _game_id(unit_id: str) -> str:
    return re.sub(r":r\d+$", "", unit_id)


def _trajectory(
    rows: list[dict[str, str]],
) -> dict[str, Any]:
    ordered = sorted(rows, key=lambda row: int(row["round_index"]))
    indexes = [int(row["round_index"]) for row in ordered]
    if indexes != list(range(len(ordered))):
        unit = ordered[0]["unit_id"] if ordered else "<empty>"
        raise ValueError(f"Non-contiguous trajectory rounds for {unit}")
    return {
        "pairs": [
            (row["player_a_word"], row["player_b_word"]) for row in ordered
        ],
        "distances": np.array(
            [float(row["distance"]) for row in ordered], dtype=float,
        ),
        "raw": ordered,
    }


def _group_trajectories(
    rows: list[dict[str, str]],
    populations: set[str],
) -> dict[tuple[str, str], list[dict[str, str]]]:
    grouped: dict[tuple[str, str], list[dict[str, str]]] = defaultdict(list)
    seen = set()
    for row in rows:
        if row["population"] not in populations:
            continue
        key = (row["population"], row["unit_id"], row["round_index"])
        if key in seen:
            raise ValueError(f"Duplicate trajectory key: {key}")
        seen.add(key)
        grouped[(row["population"], row["unit_id"])].append(row)
    return dict(grouped)


def _human_totals(
    packet: dict,
) -> tuple[tuple[str, ...], np.ndarray, np.ndarray]:
    pairs = packet.get("pairs")
    if not isinstance(pairs, list) or len(pairs) != 83:
        raise ValueError("Fixed-start packet must contain exactly 83 starts")
    game_ids = tuple(game["gameId"] for game in pairs)
    if len(set(game_ids)) != 83:
        raise ValueError("Fixed-start packet contains duplicate game IDs")
    totals = []
    match_rounds = []
    for game in pairs:
        first = game["player1_first"].strip().lower()
        second = game["player2_first"].strip().lower()
        if first == second:
            raise ValueError(f"Identical start remains in packet: {game['gameId']}")
        count = game.get("roundCount")
        if type(count) is not int or count < 1:
            raise ValueError(f"Invalid human roundCount for {game['gameId']}")
        matched = game["status"] == "won" and 1 <= count <= CAP
        totals.append(count if matched else CAP)
        match_rounds.append(count if matched else CAP + 1)
    return (
        game_ids,
        np.array(totals, dtype=float),
        np.array(match_rounds, dtype=float),
    )


def _manifest_model(config: dict) -> str | None:
    if "model" in config:
        return config["model"]
    for player in ("player_a", "player_b"):
        player_config = config.get(player)
        if isinstance(player_config, dict) and "model" in player_config:
            return player_config["model"]
    return None


def _model_game_means(
    root: Path,
    specification: dict,
    allowed_ids: set[str],
) -> tuple[dict[str, list[tuple[int, bool]]], int]:
    run = root / specification["run"]
    manifest = _read_json(run / "manifest.json")
    if manifest.get("run_id") != run.name:
        raise ValueError(f"Model manifest run_id disagrees with {run.name}")
    config = manifest.get("config") or {}
    if config.get("rounds") != CAP:
        raise ValueError(f"{run.name} does not use the 16-round cap")
    if _manifest_model(config) != specification["model"]:
        raise ValueError(f"{run.name} model configuration changed")
    if config.get("repetitions", 1) != specification["repetitions"]:
        raise ValueError(f"{run.name} repetition count changed")

    grouped: dict[str, list[tuple[int, bool]]] = defaultdict(list)
    excluded = 0
    for path in sorted((run / "results").glob("*.json")):
        raw = _read_json(path)
        projected = compatible_result(raw)
        game_id = projected["game_id"]
        if game_id not in allowed_ids:
            excluded += 1
            continue
        total = projected["compatible_total_rounds"]
        if type(total) is not int or not 1 <= total <= CAP:
            raise ValueError(f"Invalid projected rounds for {path}")
        matched = (
            projected["compatible_status"] == "matched" and total < CAP
        )
        grouped[game_id].append((total, matched))

    if set(grouped) != allowed_ids:
        missing = sorted(allowed_ids - set(grouped))
        raise ValueError(f"{run.name} is missing game IDs: {missing[:3]}")
    counts = {len(values) for values in grouped.values()}
    if counts != {specification["repetitions"]}:
        raise ValueError(
            f"{run.name} has unexpected repetition counts: {sorted(counts)}"
        )
    return {game_id: sorted(values) for game_id, values in grouped.items()}, (
        excluded
    )


def _bootstrap(
    values: np.ndarray,
    indices: np.ndarray,
) -> tuple[float, float]:
    samples = values[indices].mean(axis=1)
    return tuple(float(value) for value in np.quantile(
        samples, (0.025, 0.975),
    ))


def _model_arrays(
    grouped: dict[str, list[tuple[int, bool]]],
    game_ids: tuple[str, ...],
) -> tuple[np.ndarray, np.ndarray]:
    repetitions = np.array([
        [total for total, _ in grouped[game_id]] for game_id in game_ids
    ])
    match_rounds = np.array([
        [total if matched else CAP + 1 for total, matched in grouped[game_id]]
        for game_id in game_ids
    ])
    return repetitions, match_rounds


def build_figure1_data(root: Path) -> Figure1Data:
    packet = _read_json(root / SOURCE_PINS["F1-HUMAN"][0])
    game_ids, human, human_match_rounds = _human_totals(packet)
    allowed = set(game_ids)
    rng = np.random.default_rng(SEED)
    indices = rng.integers(0, len(game_ids), size=(
        BOOTSTRAP_REPETITIONS, len(game_ids),
    ))

    rows = []
    human_matrix = (
        human_match_rounds[:, None] <= np.arange(1, CAP + 1)
    ).astype(float) * 100
    human_curve = human_matrix.mean(axis=0)
    bands = np.quantile(
        human_matrix[indices].mean(axis=1), (0.025, 0.975),
        axis=0,
    )
    human_mean = float(human.mean())
    rows.append(Figure1Row(
        name="Human-human",
        label="Human",
        game_means=human,
        curve=human_curve,
        band_low=bands[0],
        band_high=bands[1],
        mean=human_mean,
        interval=_bootstrap(human, indices),
        matched_units=int((human < CAP).sum()),
        units=len(game_ids),
        excluded_results=0,
    ))

    for specification in MODEL_RUNS:
        grouped, excluded = _model_game_means(root, specification, allowed)
        repetitions, match_rounds = _model_arrays(grouped, game_ids)
        means = repetitions.mean(axis=1)
        curve_matrix = (
            match_rounds[:, :, None] <= np.arange(1, CAP + 1)[None, None, :]
        ).mean(axis=1) * 100
        curve = curve_matrix.mean(axis=0)
        curve_bands = np.quantile(
            curve_matrix[indices].mean(axis=1), (0.025, 0.975),
            axis=0,
        )
        rows.append(Figure1Row(
            name=specification["name"],
            label=specification["label"],
            game_means=means,
            curve=curve,
            band_low=curve_bands[0],
            band_high=curve_bands[1],
            mean=float(means.mean()),
            interval=_bootstrap(means, indices),
            matched_units=int((repetitions < CAP).sum()),
            units=len(game_ids) * specification["repetitions"],
            excluded_results=excluded,
        ))

    expected_means = (7.9638554217, 2.2811244980, 2.6746987952, 2.9759036145)
    for row, expected in zip(rows, expected_means, strict=True):
        if not np.isclose(row.mean, expected, atol=1e-9):
            raise ValueError(
                f"{row.name} mean mismatch: expected {expected}, "
                f"found {row.mean}"
            )
    if rows[0].matched_units != 61 or any(
        row.matched_units != row.units
        for row in rows[1:]
    ):
        raise ValueError("Figure 1 matched-unit acceptance check failed")
    if not np.isclose(rows[0].curve[-1], 61 / 83 * 100):
        raise ValueError("Human round-16 cumulative convergence must be 61/83")
    if any(row.curve[-1] != 100 for row in rows[1:]):
        raise ValueError("Model cumulative convergence must reach 100%")
    return Figure1Data(game_ids=game_ids, rows=tuple(rows))


def _manifest_validation(manifest: dict, expected_populations: set[str]) -> None:
    populations = manifest.get("populations")
    if not isinstance(populations, list) or set(populations) != expected_populations:
        raise ValueError(
            f"Unexpected trajectory populations: {populations!r}"
        )
    if manifest.get("embedding") != "minilm" or manifest.get("mode") != "exact":
        raise ValueError("Trajectory manifest is not exact MiniLM")
    model = manifest.get("embedding_model")
    if model != "sentence-transformers/all-MiniLM-L6-v2":
        raise ValueError("Unexpected MiniLM model in trajectory manifest")
    revision = manifest.get("embedding_revision")
    if revision not in (None, "1110a243fdf4706b3f48f1d95db1a4f5529b4d41"):
        raise ValueError("Unexpected MiniLM revision in trajectory manifest")


def _valid_trajectory(rows: list[dict[str, str]], terminal: bool) -> bool:
    trajectory = _trajectory(rows)
    distances = trajectory["distances"]
    pairs = trajectory["pairs"]
    if not 4 <= len(rows) <= CAP or distances[0] <= 0:
        return False
    return not terminal or (
        pairs[-1][0] == pairs[-1][1] and distances[-1] == 0
    )


def _figure2_sources(
    root: Path,
) -> tuple[dict[str, list[dict[str, str]]],
           dict[str, list[dict[str, str]]], set[str]]:
    human_manifest = _read_json(root / SOURCE_PINS["F2-HUMAN-MANIFEST"][0])
    glm_manifest = _read_json(root / SOURCE_PINS["F2-GLM-MANIFEST"][0])
    _manifest_validation(
        human_manifest,
        {
            "deepseek-bridge", "human-bot", "human-human",
            "pilot-bridge-bridge", "pilot-bridge-mirror",
            "pilot-mirror-bridge",
        },
    )
    _manifest_validation(glm_manifest, {"glm-glm"})
    packet = _read_json(root / SOURCE_PINS["F2-PACKET"][0])
    eligible_ids = {game["gameId"] for game in packet["pairs"]}

    human_rows = _group_trajectories(
        _read_csv(root / SOURCE_PINS["F2-HUMAN"][0]), {"human-human"},
    )
    glm_rows = _group_trajectories(
        _read_csv(root / SOURCE_PINS["F2-GLM"][0]), {"glm-glm"},
    )
    human = {
        _game_id(unit): rows for (_, unit), rows in human_rows.items()
    }
    glm = {
        _game_id(unit): rows
        for (_, unit), rows in glm_rows.items()
        if unit.endswith(":r01")
    }
    if len(human) != len(human_rows) or len(glm) != len(glm_rows) / 3:
        raise ValueError("Duplicate or missing game IDs in Figure 2 sources")
    return human, glm, eligible_ids


def _figure2_candidates(
    human: dict[str, list[dict[str, str]]],
    glm: dict[str, list[dict[str, str]]],
    eligible_ids: set[str],
) -> list[str]:
    candidates = []
    for game_id in sorted(set(human) & set(glm) & eligible_ids):
        if _valid_trajectory(human[game_id], terminal=True) and (
            _valid_trajectory(glm[game_id], terminal=True)
        ):
            candidates.append(game_id)
    if not candidates:
        raise ValueError("No Figure 2 trajectories satisfy the contract")
    return candidates


def _figure2_panel(name: str, rows: list[dict[str, str]]) -> dict:
    trajectory = _trajectory(rows)
    normalized = trajectory["distances"] / trajectory["distances"][0]
    efficiency = path_efficiency(trajectory["pairs"], trajectory["distances"])
    if efficiency is None:
        raise ValueError(f"Figure 2 {name} path efficiency is unavailable")
    return {
        "unit_id": rows[0]["unit_id"],
        "pairs": tuple(trajectory["pairs"]),
        "normalized": tuple(float(value) for value in normalized),
        "total_variation": float(np.abs(np.diff(normalized)).sum()),
        "path_efficiency": efficiency,
        "terminal_pair": "|".join(trajectory["pairs"][-1]),
    }


def build_figure2_data(root: Path) -> dict:
    human, glm, eligible_ids = _figure2_sources(root)
    candidates = _figure2_candidates(human, glm, eligible_ids)
    selected = candidates[0]
    result = {
        "game_id": selected,
        "human": _figure2_panel("human", human[selected]),
        "glm": _figure2_panel("glm", glm[selected]),
    }
    result["starting_pair"] = "|".join(result["human"]["pairs"][0])
    if selected != "08637c26-01ec-4bdc-b3fe-f3c8465fd900":
        raise ValueError(f"Figure 2 selection changed: {selected}")
    if result["starting_pair"] != "robot|star":
        raise ValueError("Figure 2 selected starting pair changed")
    expected = {"human": 0.5170991179, "glm": 0.9526071586}
    for name, value in expected.items():
        if not np.isclose(result[name]["path_efficiency"], value, atol=1e-10):
            raise ValueError(f"Figure 2 {name} path efficiency changed")
    result["eligible_games"] = len(candidates)
    result["eligible_ids"] = tuple(candidates)
    return result


def _population_values(
    grouped: dict[tuple[str, str], list[dict[str, str]]],
    population: str,
    terminal: bool,
) -> tuple[list[float], set[str]]:
    observed = {
        _game_id(unit) for (name, unit) in grouped if name == population
    }
    by_game: dict[str, list[float]] = defaultdict(list)
    for (name, unit), rows in grouped.items():
        if name != population or not _valid_trajectory(rows, terminal):
            continue
        trajectory = _trajectory(rows)
        efficiency = path_efficiency(
            trajectory["pairs"], trajectory["distances"],
        )
        if efficiency is not None:
            by_game[_game_id(unit)].append(efficiency)
    values = {
        game_id: float(statistics.fmean(repetitions))
        for game_id, repetitions in by_game.items()
    }
    return [values[game_id] for game_id in sorted(values)], observed


def _figure3_sources(root: Path) -> tuple[
    dict[tuple[str, str], list[dict[str, str]]], dict,
]:
    all_manifest = _read_json(root / SOURCE_PINS["F3-ALL-MANIFEST"][0])
    expected_all = {
        population for population, _, _ in POPULATIONS
        if population not in {"human-human", "glm-glm"}
    }
    _manifest_validation(all_manifest, expected_all)
    human_manifest = _read_json(
        root / "experiments/cazalets-2025/analysis/semantic-dyads/"
        "minilm/exact/manifest.json",
    )
    _manifest_validation(
        human_manifest,
        {
            "deepseek-bridge", "human-bot", "human-human",
            "pilot-bridge-bridge", "pilot-bridge-mirror",
            "pilot-mirror-bridge",
        },
    )
    decision = _read_json(root / SOURCE_PINS["F3-DECISION"][0])
    if decision.get("decision") != "PROMOTE":
        raise ValueError("Frozen C2 decision record is not a promotion")

    grouped = {
        **{
            ("human-human", unit): rows
            for (_, unit), rows in _group_trajectories(
                _read_csv(root / SOURCE_PINS["F3-HUMAN"][0]),
                {"human-human"},
            ).items()
        },
        **{
            key: rows for key, rows in _group_trajectories(
                _read_csv(root / SOURCE_PINS["F3-GLM"][0]), {"glm-glm"},
            ).items()
        },
        **_group_trajectories(
            _read_csv(root / SOURCE_PINS["F3-ALL"][0]), expected_all,
        ),
    }
    return grouped, decision


def _figure3_rows(
    grouped: dict[tuple[str, str], list[dict[str, str]]],
) -> list[dict]:
    populations = {name for name, _ in grouped}
    expected_names = {population for population, _, _ in POPULATIONS}
    if populations != expected_names:
        raise ValueError(
            f"Figure 3 population set mismatch: {sorted(populations)}"
        )

    rows = []
    for population, display, group in POPULATIONS:
        values, observed = _population_values(
            grouped, population, terminal=True,
        )
        expected = EXPECTED_FIGURE3[population]
        found = (
            len(values), len(observed),
            float(statistics.fmean(values)),
            float(statistics.median(values)),
        )
        if found[:2] != expected[:2]:
            raise ValueError(
                f"{population} counts mismatch: expected {expected[:2]}, "
                f"found {found[:2]}"
            )
        if not np.allclose(found[2:], expected[2:], atol=5e-5):
            raise ValueError(
                f"{population} summary mismatch: expected {expected[2:]}, "
                f"found {found[2:]}"
            )
        rows.append({
            "population": population,
            "display": display,
            "group": group,
            "values": tuple(values),
            "eligible": len(values),
            "observed": len(observed),
            "mean": found[2],
            "median": found[3],
        })
    return rows


def build_figure3_data(root: Path) -> dict:
    grouped, decision = _figure3_sources(root)
    rows = _figure3_rows(grouped)
    return {
        "rows": tuple(rows),
        "decision": decision["decision"],
    }


def _style_axes(axis) -> None:
    axis.grid(axis="both", color="#D9D9D9", linewidth=0.5, zorder=0)
    axis.tick_params(labelsize=8, width=0.6, length=3)


def _render_figure1(data: Figure1Data) -> Figure:
    figure = Figure(figsize=(7.0, 3.0), layout="constrained")
    figure.get_layout_engine().set(w_pad=0.04, h_pad=0.04)
    left, right = figure.subplots(1, 2, width_ratios=(1.55, 1.0))
    colors = (
        OKABE_ITO["orange"],
        OKABE_ITO["blue"],
        OKABE_ITO["vermillion"],
        OKABE_ITO["green"],
    )
    styles = ("-", "--", "-.", ":")
    markers = ("o", "s", "^", "D")
    rounds = np.arange(1, CAP + 1)

    for row_index, (row, color, style, marker) in enumerate(zip(
        data.rows, colors, styles, markers, strict=True,
    )):
        left.fill_between(
            rounds, row.band_low, row.band_high, color=color, alpha=0.12,
            linewidth=0,
        )
        left.plot(
            rounds, row.curve, color=color, linestyle=style, linewidth=1.5,
            marker=marker, markersize=3, markevery=2, label=row.label,
            zorder=3,
        )
        right.errorbar(
            row.mean, len(data.rows) - row_index - 1,
            xerr=np.array([[
                row.mean - row.interval[0], row.interval[1] - row.mean,
            ]]).T,
            fmt=marker, color=color, ecolor=color, capsize=2.5,
            markersize=4.5, linewidth=1.2, zorder=3,
        )

    left.set(
        xlim=(1, CAP),
        ylim=(0, 102),
        xticks=rounds,
        yticks=(0, 25, 50, 75, 100),
        xlabel="Total round (fixed start = 1)",
        ylabel="Starts matched by this round (%)",
    )
    left.set_title("(a) Cumulative convergence", loc="left", fontsize=9)
    right.axvline(CAP, color="#8C8C8C", linewidth=0.8, zorder=1)
    right.text(CAP - 0.25, 3.25, "cap", ha="right", va="center", fontsize=8)
    right.set(
        xlim=(0, 16.5),
        ylim=(-0.55, 3.55),
        yticks=range(len(data.rows)),
        yticklabels=[row.label for row in reversed(data.rows)],
        xlabel="Mean total rounds (misses censored at 16)",
    )
    right.set_title("(b) Round-16 censored mean", loc="left", fontsize=9)
    _style_axes(left)
    _style_axes(right)
    left.legend(
        loc="lower right", frameon=False, fontsize=7.5, handlelength=2.2,
    )
    return figure


def _render_figure2(data: dict) -> Figure:
    figure = Figure(figsize=(7.0, 2.8))
    figure.subplots_adjust(
        left=0.09, right=0.99, top=0.84, bottom=0.43, wspace=0.12,
    )
    axes = figure.subplots(1, 2, sharex=True, sharey=True)
    panels = (
        ("human", "(a) Human-human", OKABE_ITO["orange"], "-", "o"),
        ("glm", "(b) GLM-5.3 self-play", OKABE_ITO["blue"], "--", "s"),
    )
    for axis, (name, title, color, style, marker) in zip(
        axes, panels, strict=True,
    ):
        panel = data[name]
        rounds = np.arange(1, len(panel["normalized"]) + 1)
        axis.plot(
            rounds, panel["normalized"], color=color, linestyle=style,
            linewidth=1.6, marker=marker, markersize=3.6, zorder=3,
        )
        axis.scatter(
            [rounds[-1]], [0], s=28, facecolor="white", edgecolor=color,
            linewidth=1.4, zorder=4,
        )
        words = [f"{a} / {b}" for a, b in panel["pairs"]]
        for round_number, word_pair in zip(rounds, words, strict=True):
            axis.text(
                round_number, -0.10, word_pair, rotation=45,
                ha="right", va="top", fontsize=7.1, clip_on=False,
                transform=axis.get_xaxis_transform(),
            )
        axis.text(
            0.04, 0.04,
            (
                f"net reduction 1.00 | "
                f"total variation {panel['total_variation']:.2f} | "
                f"path efficiency {panel['path_efficiency']:.2f}"
            ),
            transform=axis.transAxes, ha="left", va="bottom", fontsize=7.0,
            bbox={
                "boxstyle": "round,pad=0.25",
                "facecolor": "white",
                "edgecolor": "#BDBDBD",
                "linewidth": 0.5,
            },
        )
        axis.set_title(title, loc="left", fontsize=9)
        axis.set_xlim(0.75, 7.25)
        axis.set_ylim(0, 1.25)
        axis.set_xticks(range(1, 8))
        _style_axes(axis)

    axes[0].set_ylabel("Pair distance / initial distance")
    figure.supxlabel("Total round (starting pair = 1)", y=0.015, fontsize=8)
    return figure


F3_COLORS = {
        "human": OKABE_ITO["orange"],
        "mixed": OKABE_ITO["blue"],
        "self": OKABE_ITO["vermillion"],
}
F3_MARKERS = {"human": "o", "mixed": "s", "self": "D"}
F3_FILLS = {"human": "full", "mixed": "none", "self": "full"}


def _plot_population_row(axis, row: dict, row_index: int, rng) -> None:
    count = len(row["values"])
    jitter = rng.uniform(-0.16, 0.16, size=count)
    axis.scatter(
        row["values"], np.full(count, row_index, dtype=float) + jitter,
        s=13, marker=F3_MARKERS[row["group"]],
        facecolors=(
            F3_COLORS[row["group"]]
            if F3_FILLS[row["group"]] == "full"
            else "none"
        ),
        edgecolors=F3_COLORS[row["group"]], linewidths=0.8, alpha=0.9,
        zorder=3, clip_on=True,
    )
    axis.vlines(
        row["median"], row_index - 0.22, row_index + 0.22,
        color=OKABE_ITO["black"], linewidth=1.4, zorder=4,
    )
    axis.scatter(
        [row["mean"]], [row_index], marker="D", s=18,
        facecolors="none", edgecolors=OKABE_ITO["black"],
        linewidths=0.8, zorder=5,
    )


def _figure3_legend() -> list[Line2D]:
    legend = [
        Line2D(
            [0], [0], marker=F3_MARKERS[name], color="none",
            markerfacecolor=(
                F3_COLORS[name] if F3_FILLS[name] == "full" else "none"
            ),
            markeredgecolor=F3_COLORS[name], markersize=4,
            label=label, linestyle="None",
        )
        for name, label in (
            ("human", "Human"),
            ("mixed", "Mixed"),
            ("self", "Self-play"),
        )
    ]
    legend.extend([
        Line2D([0], [0], color=OKABE_ITO["black"], linewidth=1.4,
               label="Median"),
        Line2D(
            [0], [0], marker="D", color="none",
            markerfacecolor="none", markeredgecolor=OKABE_ITO["black"],
            markersize=4, label="Mean", linestyle="None",
        ),
    ])
    return legend


def _render_figure3(data: dict) -> Figure:
    figure = Figure(figsize=(3.35, 4.2))
    figure.subplots_adjust(
        left=0.53, right=0.98, top=0.98, bottom=0.32,
    )
    axis = figure.subplots()
    rng = np.random.default_rng(SEED)
    rows = data["rows"]

    for row_index, row in enumerate(reversed(rows)):
        _plot_population_row(axis, row, row_index, rng)

    axis.axhline(8.5, color="#BDBDBD", linewidth=0.6, zorder=1)
    axis.axhline(2.5, color="#BDBDBD", linewidth=0.6, zorder=1)
    axis.set_xlim(0, 1.05)
    axis.set_ylim(-0.55, 10.05)
    axis.set_yticks(range(len(rows)))
    axis.set_yticklabels([
        f"{row['display']} (n={row['eligible']}/{row['observed']})"
        for row in reversed(rows)
    ], fontsize=7.7)
    axis.set_xlabel(
        "Path efficiency\n(net reduction / total variation)", fontsize=8,
    )
    axis.text(
        0.97, 0.985, "EXPLORATORY", transform=axis.transAxes,
        ha="right", va="top", fontsize=7.5, fontweight="bold",
        color=OKABE_ITO["vermillion"],
    )
    figure.legend(
        handles=_figure3_legend(), loc="lower center",
        bbox_to_anchor=(0.5, 0.01),
        ncol=3, frameon=False, fontsize=6.9, handletextpad=0.3,
        columnspacing=0.8,
    )
    _style_axes(axis)
    return figure


def _render(
    figure_name: str,
    data: Figure1Data | dict,
) -> tuple[Figure, dict]:
    if figure_name == "fig1":
        assert isinstance(data, Figure1Data)
        provenance = {
            "starts": len(data.game_ids),
            "rows": [
                {
                    "name": row.name,
                    "units": row.units * (
                        row.matched_units // row.units
                        if row.units and row.matched_units % row.units == 0
                        else 1
                    ),
                    "matched_units": row.matched_units,
                    "mean": row.mean,
                    "interval": row.interval,
                    "excluded_results": row.excluded_results,
                }
                for row in data.rows
            ],
        }
        return _render_figure1(data), provenance
    if figure_name == "fig2":
        return _render_figure2(data), {
            "selected_game_id": data["game_id"],
            "starting_pair": data["starting_pair"],
            "eligible_games": data["eligible_games"],
            "exclusions": 83 - data["eligible_games"],
            "human": {
                key: data["human"][key]
                for key in (
                    "terminal_pair", "total_variation", "path_efficiency",
                )
            },
            "glm": {
                key: data["glm"][key]
                for key in (
                    "terminal_pair", "total_variation", "path_efficiency",
                )
            },
        }
    return _render_figure3(data), {
        "eligibility": "matched terminal pair, 4-16 total rounds",
        "populations": [
            {
                key: row[key]
                for key in ("population", "eligible", "observed", "mean", "median")
            }
            for row in data["rows"]
        ],
    }


def _svg_bytes(figure: Figure, figure_name: str) -> bytes:
    matplotlib.rcParams["svg.hashsalt"] = figure_name
    target = io.BytesIO()
    figure.savefig(
        target, format="svg", metadata={"Date": None}, bbox_inches=None,
    )
    return re.sub(rb"[ \t]+\n", b"\n", target.getvalue())


def generate(root: Path, output: Path, figure_name: str) -> dict:
    if figure_name not in {"fig1", "fig2", "fig3", "all"}:
        raise ValueError(f"Unknown figure selection: {figure_name}")
    root = root.resolve()
    output = output.resolve()
    selections = (
        ("fig1", "fig2", "fig3") if figure_name == "all" else (figure_name,)
    )
    source_ids = tuple(sorted({
        source_id
        for selection in selections
        for source_id in FIGURE_SOURCES[selection]
    }))
    inputs = _validate_inputs(root, source_ids)

    data = {
        "fig1": lambda: build_figure1_data(root),
        "fig2": lambda: build_figure2_data(root),
        "fig3": lambda: build_figure3_data(root),
    }
    outputs = {}
    figures = {}
    for selection in selections:
        built = data[selection]()
        figure, provenance = _render(selection, built)
        filename = FIGURE_FILENAMES[selection]
        value = _svg_bytes(figure, selection)
        _atomic_write_bytes(output / filename, value)
        outputs[filename] = hashlib.sha256(value).hexdigest()
        figures[selection] = provenance

    return {
        "selection": figure_name,
        "seed": SEED,
        "model_calls": 0,
        "inputs": inputs,
        "figures": figures,
        "outputs": outputs,
        **(
            {"figure3": figures["fig3"]}
            if "fig3" in figures
            else {}
        ),
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--figure", choices=("fig1", "fig2", "fig3", "all"), required=True,
    )
    parser.add_argument("--repo-root", default=".", type=Path)
    parser.add_argument(
        "--out-dir", default="paper/manuscript/assets", type=Path,
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    provenance = generate(args.repo_root, args.out_dir, args.figure)
    print(json.dumps(provenance, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
