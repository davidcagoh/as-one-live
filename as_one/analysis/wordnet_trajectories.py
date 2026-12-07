"""Write WordNet path and Wu-Palmer trajectory distances."""

from __future__ import annotations

import argparse
from pathlib import Path

from as_one.analysis.cazalets_semantic import (
    atomic_write_csv,
    atomic_write_json,
)
from as_one.analysis.dyad_trajectories import (
    ROUND_CAP,
    model_population,
    parse_model_arg,
)

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_OUTPUT_ROOT = (
    ROOT / "experiments/cazalets-2025/analysis/trajectories-complete"
)
WORDNET_VERSION = "3.0"
MEASURES = {
    "wordnet-path": "path_similarity",
    "wordnet-wup": "wup_similarity",
}


def load_wordnet() -> object:
    import nltk  # noqa: PLC0415 - optional analysis dependency
    from nltk.corpus import wordnet  # noqa: PLC0415

    try:
        version = wordnet.get_version()
    except LookupError:
        nltk.download("wordnet", quiet=True)
        version = wordnet.get_version()
    if version != WORDNET_VERSION:
        raise RuntimeError(
            f"Expected WordNet {WORDNET_VERSION}, found {version}"
        )
    return wordnet


def _pairs(sequence: dict) -> list[tuple[str, str]]:
    return [
        (word_a.lower(), word_b.lower())
        for word_a, word_b in sequence["pairs"][:ROUND_CAP + 1]
    ]


def _synset_map(sequences: list[dict], wordnet: object) -> dict:
    words = sorted({
        word
        for sequence in sequences
        for pair in _pairs(sequence)
        for word in pair
    })
    result = {}
    missing = []
    for word in words:
        synsets = wordnet.synsets(word, pos=wordnet.NOUN)
        if synsets:
            result[word] = synsets[0]
        else:
            missing.append(word)
    return {"vectors": result, "missing": missing}


def _measure_population(
    sequences: list[dict],
    synsets: dict,
    similarity_method: str,
) -> tuple[list[dict], dict]:
    rows = []
    missing_words = set()
    missing_synset_games = 0
    missing_similarity_games = 0
    for sequence in sequences:
        pairs = _pairs(sequence)
        game_missing_words = sorted({
            word for pair in pairs for word in pair
            if word not in synsets
        })
        if game_missing_words:
            missing_words.update(game_missing_words)
            missing_synset_games += 1
            continue
        distances = []
        unavailable = []
        for word_a, word_b in pairs:
            similarity = getattr(synsets[word_a], similarity_method)(
                synsets[word_b]
            )
            if similarity is None:
                unavailable.append([word_a, word_b])
                continue
            distances.append(1.0 - float(similarity))
        if unavailable:
            missing_similarity_games += 1
            continue
        rows.extend({
            "population": sequence["population"],
            "unit_id": sequence["unit_id"],
            "round_index": index,
            "player_a_word": word_a,
            "player_b_word": word_b,
            "distance": distance,
        } for index, ((word_a, word_b), distance) in enumerate(
            zip(pairs, distances, strict=True)
        ))
    unique_units = {row["unit_id"] for row in rows}
    return rows, {
        "games": len(sequences),
        "games_included": len(unique_units),
        "games_excluded_missing_words": missing_synset_games,
        "games_excluded_missing_similarity": missing_similarity_games,
        "unique_words": len({
            word
            for sequence in sequences
            for pair in _pairs(sequence)
            for word in pair
        }),
        "missing_words": sorted(missing_words),
        "excluded_reasons": {
            "missing_noun_synset": missing_synset_games,
            "missing_similarity": missing_similarity_games,
        },
    }


def analyze_measure(
    sequences: list[dict],
    measure: str,
    output_root: Path,
    wordnet: object,
) -> Path:
    similarity_method = MEASURES[measure]
    synset_data = _synset_map(sequences, wordnet)
    populations = sorted({sequence["population"] for sequence in sequences})
    trajectories = []
    population_data = {}
    for population in populations:
        population_sequences = [
            sequence for sequence in sequences
            if sequence["population"] == population
        ]
        rows, summary = _measure_population(
            population_sequences,
            synset_data["vectors"],
            similarity_method,
        )
        trajectories.extend(rows)
        population_data[population] = summary
    output_dir = output_root / measure / "exact"
    atomic_write_csv(output_dir / "trajectories.csv", trajectories)
    atomic_write_json(output_dir / "manifest.json", {
        "schema_version": 1,
        "measure": measure,
        "model": None,
        "revision": None,
        "wordnet_version": WORDNET_VERSION,
        "mode": "exact",
        "populations": populations,
        "unique_words": len({
            word
            for sequence in sequences
            for pair in _pairs(sequence)
            for word in pair
        }),
        "missing_words": synset_data["missing"],
        "per_population": population_data,
    })
    return output_dir


def run(args: argparse.Namespace) -> int:
    sequences = []
    for value in args.model_run:
        label, path = parse_model_arg(value)
        sequences.extend(model_population(path, label))
    wordnet = load_wordnet()
    for measure in MEASURES:
        print(analyze_measure(
            sequences, measure, Path(args.output_root), wordnet,
        ))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model-run", action="append", required=True)
    parser.add_argument("--output-root", default=str(DEFAULT_OUTPUT_ROOT))
    return parser


def main() -> int:
    return run(build_parser().parse_args())


if __name__ == "__main__":
    raise SystemExit(main())
