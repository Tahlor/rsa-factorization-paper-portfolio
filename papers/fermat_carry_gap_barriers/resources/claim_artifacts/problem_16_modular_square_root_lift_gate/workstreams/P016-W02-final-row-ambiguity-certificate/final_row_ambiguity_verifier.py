#!/usr/bin/env python3
"""Verify and certify P016-W01 final-row ambiguity witnesses."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


WORK_ORDER_ID = "P016-W02-final-row-ambiguity-certificate"
HERE = Path(__file__).resolve().parent
PROBLEM_DIR = HERE.parents[1]
W01_JSON = (
    PROBLEM_DIR
    / "workstreams"
    / "P016-W01-lift-tree-density-enumerator"
    / "lift_tree_density_results.json"
)
DEFAULT_CERTIFICATE = HERE / "final_row_ambiguity_certificate.json"


def square_residues_mod(modulus: int) -> set[int]:
    if modulus <= 0:
        raise ValueError(f"modulus must be positive, got {modulus}")
    return {(x * x) % modulus for x in range(modulus)}


def allowed_residues(n: int, modulus: int, square_residues: set[int]) -> list[int]:
    return [
        residue
        for residue in range(modulus)
        if ((residue * residue - n) % modulus) in square_residues
    ]


def approx_equal(left: float, right: float, tolerance: float = 1e-15) -> bool:
    return abs(left - right) <= tolerance


def verify_final_row(row: dict[str, Any], source_index: int) -> dict[str, Any]:
    required = [
        "M",
        "N",
        "a",
        "g",
        "bit_size",
        "sample_id",
        "modulus_family",
        "true_midpoint_residue",
        "allowed_count",
        "density",
        "ambiguity_witness",
    ]
    missing = [key for key in required if key not in row]
    if missing:
        raise ValueError(f"row {source_index} missing required fields: {missing}")
    if not row.get("final_level"):
        raise ValueError(f"row {source_index} is not marked final_level")

    modulus = int(row["M"])
    n = int(row["N"])
    a = int(row["a"])
    g = int(row["g"])
    true_residue = int(row["true_midpoint_residue"]) % modulus
    witness = row["ambiguity_witness"]
    if not isinstance(witness, dict) or not witness.get("available"):
        raise ValueError(f"row {source_index} has no available ambiguity witness")
    witness_residue = int(witness["residue"]) % modulus

    square_residues = square_residues_mod(modulus)
    allowed = allowed_residues(n, modulus, square_residues)
    allowed_set = set(allowed)
    true_square = (true_residue * true_residue - n) % modulus
    witness_square = (witness_residue * witness_residue - n) % modulus

    flags = {
        "final_level": row.get("final_level") is True,
        "fermat_identity_verified": a * a == n + g * g,
        "true_midpoint_residue_matches_a_mod_M": true_residue == a % modulus,
        "true_midpoint_allowed": true_residue in allowed_set,
        "witness_available": witness.get("available") is True,
        "witness_distinct_mod_M": witness_residue != true_residue,
        "witness_allowed": witness_residue in allowed_set,
        "allowed_count_matches_record": len(allowed) == int(row["allowed_count"]),
        "density_matches_record": approx_equal(len(allowed) / modulus, float(row["density"])),
        "compatible_square_residue_matches_record": witness_square
        == int(witness["compatible_square_residue"]),
    }
    failed = [name for name, ok in flags.items() if not ok]
    if failed:
        raise ValueError(f"row {source_index} failed verification flags: {failed}")

    return {
        "source_row_index": source_index,
        "bit_size": int(row["bit_size"]),
        "sample_id": int(row["sample_id"]),
        "modulus_family": row["modulus_family"],
        "family_description": row.get("family_description"),
        "M": modulus,
        "N": n,
        "true_midpoint_residue": true_residue,
        "witness_residue": witness_residue,
        "compatible_square_residues": {
            "true_midpoint": true_square,
            "witness": witness_square,
        },
        "allowed_count": len(allowed),
        "density": len(allowed) / modulus,
        "verification_flags": flags,
    }


def load_w01_rows(path: Path) -> list[dict[str, Any]]:
    with path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    rows = data.get("rows")
    if not isinstance(rows, list):
        raise ValueError(f"{path} does not contain a JSON object with a rows list")
    return rows


def build_certificate(input_path: Path) -> dict[str, Any]:
    rows = load_w01_rows(input_path)
    final_rows = [(idx, row) for idx, row in enumerate(rows) if row.get("final_level")]
    if len(final_rows) != 30:
        raise ValueError(f"expected exactly 30 final-level rows, found {len(final_rows)}")
    certificate_rows = [verify_final_row(row, idx) for idx, row in final_rows]
    families = sorted({row["modulus_family"] for row in certificate_rows})
    samples = sorted({(row["bit_size"], row["sample_id"]) for row in certificate_rows})
    return {
        "metadata": {
            "work_order_id": WORK_ORDER_ID,
            "source": str(input_path.relative_to(PROBLEM_DIR.parent)),
            "row_count": len(certificate_rows),
            "scope": (
                "finite certificate for the 30 P016-W01 final-level rows over "
                "six generated semiprimes and five named final moduli"
            ),
            "verified_predicate": "r^2 - N is a square modulo M",
            "excluded_claims": [
                "factor recovery",
                "ordinary RSA break",
                "asymptotic speed-up",
                "hidden leakage",
                "interval leakage",
                "Coppersmith",
                "GNFS",
                "GPU or remote-compute result",
            ],
            "modulus_families": families,
            "sample_grid": [
                {"bit_size": bit_size, "sample_id": sample_id}
                for bit_size, sample_id in samples
            ],
        },
        "rows": certificate_rows,
        "summary": {
            "verified_final_level_rows": len(certificate_rows),
            "rows_with_true_midpoint_allowed": sum(
                row["verification_flags"]["true_midpoint_allowed"]
                for row in certificate_rows
            ),
            "rows_with_distinct_allowed_witness": sum(
                row["verification_flags"]["witness_distinct_mod_M"]
                and row["verification_flags"]["witness_allowed"]
                for row in certificate_rows
            ),
            "all_verification_flags_passed": all(
                all(row["verification_flags"].values()) for row in certificate_rows
            ),
        },
    }


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def run_self_test() -> None:
    row = {
        "M": 8,
        "N": 15,
        "a": 4,
        "g": 1,
        "bit_size": 4,
        "sample_id": 0,
        "modulus_family": "tiny_M8",
        "family_description": "hand-checkable modulus 8 example",
        "final_level": True,
        "true_midpoint_residue": 4,
        "allowed_count": 2,
        "density": 0.25,
        "ambiguity_witness": {
            "available": True,
            "residue": 0,
            "compatible_square_residue": 1,
        },
    }
    certified = verify_final_row(row, 0)
    assert certified["compatible_square_residues"] == {"true_midpoint": 1, "witness": 1}
    assert certified["allowed_count"] == 2
    assert all(certified["verification_flags"].values())


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=W01_JSON, help="P016-W01 result JSON")
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_CERTIFICATE,
        help="certificate JSON output path",
    )
    parser.add_argument("--self-test", action="store_true", help="run the tiny self-test")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.self_test:
        run_self_test()
        print("self-test passed")
        return 0
    certificate = build_certificate(args.input)
    write_json(args.output, certificate)
    summary = certificate["summary"]
    print(
        "verified {verified_final_level_rows} final-level rows; "
        "distinct allowed witnesses {rows_with_distinct_allowed_witness}; "
        "all flags passed: {all_verification_flags_passed}".format(**summary)
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
