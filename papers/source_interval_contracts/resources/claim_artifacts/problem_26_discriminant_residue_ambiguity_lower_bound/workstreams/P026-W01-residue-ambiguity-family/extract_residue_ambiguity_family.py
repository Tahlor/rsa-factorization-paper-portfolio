#!/usr/bin/env python3
"""Extract and verify a repeated residue-modulus ambiguity family from P015."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any


DEFAULT_INPUT = Path(
    "problem_15_discriminant_residue_ambiguity_barrier/workstreams/"
    "P015-W01-discriminant-residue-catalogue/"
    "discriminant_residue_catalogue_results.json"
)
DEFAULT_OUTPUT = Path(
    "problem_26_discriminant_residue_ambiguity_lower_bound/workstreams/"
    "P026-W01-residue-ambiguity-family/residue_ambiguity_witnesses.json"
)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def congruence_count(low: int, high: int, modulus: int, residue: int) -> int:
    if modulus <= 0:
        raise ValueError("modulus must be positive")
    if not 0 <= residue < modulus:
        raise ValueError("residue must satisfy 0 <= residue < modulus")
    if low > high:
        return 0
    first = low + ((residue - low) % modulus)
    if first > high:
        return 0
    return ((high - first) // modulus) + 1


def candidate_examples(low: int, high: int, modulus: int, residue: int, n: int) -> list[int]:
    if n < 0:
        raise ValueError("n must be nonnegative")
    first = low + ((residue - low) % modulus)
    out: list[int] = []
    x = first
    while x <= high and len(out) < n:
        out.append(x)
        x += modulus
    return out


def assert_candidate_examples(
    examples: list[int], low: int, high: int, modulus: int, residue: int
) -> None:
    for d in examples:
        if not low <= d <= high:
            raise AssertionError(f"candidate {d} outside [{low}, {high}]")
        if d % modulus != residue:
            raise AssertionError(f"candidate {d} is not congruent to {residue} mod {modulus}")


def self_test() -> None:
    assert congruence_count(0, 10, 3, 1) == 4
    assert congruence_count(2, 2, 5, 2) == 1
    assert congruence_count(2, 2, 5, 3) == 0
    assert congruence_count(10, 0, 3, 1) == 0
    assert candidate_examples(0, 10, 3, 1, 2) == [1, 4]
    assert_candidate_examples([1, 4, 10], 0, 10, 3, 1)
    try:
        assert_candidate_examples([2], 0, 10, 3, 1)
    except AssertionError:
        pass
    else:
        raise AssertionError("invalid residue example was accepted")


def load_catalogue(path: Path) -> dict[str, Any]:
    with path.open() as f:
        data = json.load(f)
    if not isinstance(data, dict) or not isinstance(data.get("rows"), list):
        raise ValueError("P015 catalogue must be a JSON object with a rows array")
    return data


def residue_row(row: dict[str, Any]) -> bool:
    params = row.get("parameters", {})
    status = row.get("ambiguity_witness_status", {})
    return (
        row.get("leakage_model") == "residue"
        and isinstance(params.get("modulus"), int)
        and params.get("modulus") > 1
        and row.get("candidate_space_size", 0) > 1
        and status.get("multiple_candidate_d_for_fixed_sample") is True
    )


def select_family(rows: list[dict[str, Any]]) -> tuple[int, list[dict[str, Any]], dict[str, Any]]:
    groups: dict[int, list[dict[str, Any]]] = {}
    for row in rows:
        if residue_row(row):
            groups.setdefault(row["parameters"]["modulus"], []).append(row)
    if not groups:
        raise RuntimeError("no repeated residue ambiguity rows found")

    ranked = []
    for modulus, group in groups.items():
        bit_sizes = {row["bit_size"] for row in group}
        min_count = min(int(row["candidate_space_size"]) for row in group)
        ranked.append(
            (
                (len(bit_sizes), len(group), min_count, modulus),
                modulus,
                sorted(group, key=lambda r: (r["bit_size"], r["sample_id"])),
            )
        )
    ranked.sort(reverse=True)
    score, modulus, group = ranked[0]
    metadata = {
        "selection_rule": (
            "Filter residue rows with modulus > 1, candidate_space_size > 1, "
            "and multiple_candidate_d_for_fixed_sample=true; rank by "
            "(distinct bit sizes, row count, minimum candidate_space_size, modulus)."
        ),
        "selection_score": {
            "distinct_bit_sizes": score[0],
            "row_count": score[1],
            "minimum_candidate_space_size": score[2],
            "modulus": score[3],
        },
        "ranked_moduli": [
            {
                "modulus": item[1],
                "distinct_bit_sizes": item[0][0],
                "row_count": item[0][1],
                "minimum_candidate_space_size": item[0][2],
            }
            for item in ranked[:10]
        ],
    }
    return modulus, group, metadata


def build_witness(input_path: Path) -> dict[str, Any]:
    data = load_catalogue(input_path)
    samples = {sample["sample_id"]: sample for sample in data.get("samples", [])}
    modulus, selected_rows, selection = select_family(data["rows"])

    witnesses = []
    for row in selected_rows:
        params = row["parameters"]
        residue = int(params["residue"])
        low = int(row["candidate_d_bounds"]["low"])
        high = int(row["candidate_d_bounds"]["high"])
        count = congruence_count(low, high, modulus, residue)
        source_count = int(row["candidate_space_size"])
        if count != source_count:
            raise AssertionError(
                f"{row['sample_id']} count mismatch: recomputed {count}, source {source_count}"
            )
        if count < 2:
            raise AssertionError(f"{row['sample_id']} has only {count} candidates")
        examples = candidate_examples(low, high, modulus, residue, 2)
        if len(examples) < 2:
            raise AssertionError(f"{row['sample_id']} did not yield two examples")
        assert_candidate_examples(examples, low, high, modulus, residue)
        source_examples = row.get("candidate_examples", [])[:2]
        assert_candidate_examples(source_examples, low, high, modulus, residue)

        sample = samples.get(row["sample_id"], {})
        witnesses.append(
            {
                "source_row": {
                    "sample_id": row["sample_id"],
                    "bit_size": row["bit_size"],
                    "leakage_model": row["leakage_model"],
                },
                "public_sample_context": {
                    "N": sample.get("N"),
                    "exact_D": sample.get("D"),
                    "candidate_d_bounds": {"low": low, "high": high},
                },
                "residue_predicate": {"modulus": modulus, "residue": residue},
                "source_candidate_space_size": source_count,
                "recomputed_congruence_count": count,
                "witness_candidate_D_values": examples,
                "source_candidate_examples_prefix": source_examples,
                "factor_pair_status": (
                    "not asserted; candidates are verified only as interval members "
                    "satisfying D % M = residue"
                ),
            }
        )

    return {
        "work_order_id": "P026-W01-residue-ambiguity-family",
        "source": {
            "path": str(input_path),
            "sha256": sha256_file(input_path),
            "p015_work_order_id": data.get("work_order_id"),
        },
        "family": {
            "modulus": modulus,
            "row_count": len(witnesses),
            "bit_sizes": sorted({w["source_row"]["bit_size"] for w in witnesses}),
            "minimum_recomputed_congruence_count": min(
                w["recomputed_congruence_count"] for w in witnesses
            ),
        },
        "selection": selection,
        "verified_predicate": (
            "For each selected row, at least two natural numbers D in [L,H] "
            "satisfy D % M = residue; counts are recomputed exactly from L,H,M,r."
        ),
        "claim_boundary": (
            "Candidate-discriminant ambiguity under explicit residue side information only; "
            "no ordinary RSA leakage, factoring method, or multiple factor-pair claim."
        ),
        "witnesses": witnesses,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    if args.self_test:
        self_test()
        print("self-test passed")
        return

    witness = build_witness(args.input)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w") as f:
        json.dump(witness, f, indent=2, sort_keys=True)
        f.write("\n")
    family = witness["family"]
    print(
        "verified modulus {modulus} across {row_count} rows, bit sizes {bit_sizes}, "
        "minimum count {minimum_recomputed_congruence_count}".format(**family)
    )
    print(f"wrote {args.output}")


if __name__ == "__main__":
    main()
