#!/usr/bin/env python3
"""Deterministic P076 replay for the unit/nonunit product-residue gate."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
from typing import Any


WORKSTREAM_ID = "P076-W01-nonunit-product-residue-gcd-precondition-gate"
DEFAULT_JSON = "nonunit_product_residue_gcd_gate_report.json"


FIXTURES = [
    {"sample_id": "toy_101_113", "p": 101, "q": 113, "unit_M": [9, 25, 35], "nonunit_M": [101, 113, 303, 11413]},
    {"sample_id": "toy_103_127", "p": 103, "q": 127, "unit_M": [9, 25, 49], "nonunit_M": [103, 127, 515, 13081]},
    {"sample_id": "toy_109_131", "p": 109, "q": 131, "unit_M": [15, 77], "nonunit_M": [109, 131, 763, 14279]},
    {"sample_id": "toy_137_149", "p": 137, "q": 149, "unit_M": [21, 55], "nonunit_M": [137, 149, 411, 20413]},
]

REQUIRED_ROW_KEYS = {
    "sample_id",
    "p",
    "q",
    "N",
    "M",
    "N_mod_M",
    "gcd_N_M",
    "classification",
    "baseline_label",
    "mismatch_flags",
    "witness_pairs",
}


def phi(n: int) -> int:
    return sum(1 for a in range(n) if math.gcd(a, n) == 1)


def unit_pairs(n_mod: int, modulus: int) -> list[tuple[int, int]]:
    units = [a for a in range(modulus) if math.gcd(a, modulus) == 1]
    return [(u, v) for u in units for v in units if (u * v) % modulus == n_mod]


def relation_to_fixture_divisor(d: int, p: int, q: int, n: int) -> str:
    if d == p:
        return "equals_p"
    if d == q:
        return "equals_q"
    if d == n:
        return "equals_N"
    if d > 1 and n % d == 0:
        return "other_nontrivial_divisor_of_N"
    return "not_a_fixture_divisor"


def build_unit_row(sample_id: str, p: int, q: int, modulus: int) -> dict[str, Any]:
    n = p * q
    n_mod = n % modulus
    pairs = unit_pairs(n_mod, modulus)
    phi_m = phi(modulus)
    true_pair = [p % modulus, q % modulus]
    swapped_true_pair = [q % modulus, p % modulus]
    pair_lists = [[u, v] for u, v in pairs]
    mismatches = {
        "gcd_not_one": math.gcd(n, modulus) != 1,
        "unit_pair_count_not_phi": len(pairs) != phi_m,
        "true_pair_not_compatible": true_pair not in pair_lists,
        "swapped_true_pair_not_compatible": swapped_true_pair not in pair_lists,
        "classification_mismatch": math.gcd(n, modulus) != 1 or len(pairs) != phi_m,
    }
    return {
        "sample_id": sample_id,
        "p": p,
        "q": q,
        "N": n,
        "M": modulus,
        "N_mod_M": n_mod,
        "gcd_N_M": math.gcd(n, modulus),
        "classification": "unit_product_ambiguity",
        "baseline_label": "P022_P070_phi_M_unit_product_ambiguity",
        "mismatch_flags": mismatches,
        "phi_M": phi_m,
        "ordered_unit_pair_count": len(pairs),
        "witness_pairs": pair_lists[:3],
        "true_factor_residues": {
            "ordered_pair": true_pair,
            "swapped_ordered_pair": swapped_true_pair,
        },
    }


def build_nonunit_row(sample_id: str, p: int, q: int, modulus: int) -> dict[str, Any]:
    n = p * q
    d = math.gcd(n, modulus)
    divides_n = n % d == 0
    divides_m = modulus % d == 0
    mismatches = {
        "gcd_not_greater_than_one": not (1 < d),
        "gcd_does_not_divide_N": not divides_n,
        "gcd_does_not_divide_M": not divides_m,
        "classification_mismatch": not (1 < d and divides_n and divides_m),
    }
    return {
        "sample_id": sample_id,
        "p": p,
        "q": q,
        "N": n,
        "M": modulus,
        "N_mod_M": n % modulus,
        "gcd_N_M": d,
        "classification": "direct_gcd_baseline",
        "baseline_label": "direct_gcd_divisibility_baseline",
        "mismatch_flags": mismatches,
        "gcd_divides_N": divides_n,
        "gcd_divides_M": divides_m,
        "gcd_less_than_N": d < n,
        "fixture_gcd_metadata": relation_to_fixture_divisor(d, p, q, n),
        "witness_pairs": [],
    }


def build_rows() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for fixture in FIXTURES:
        p = fixture["p"]
        q = fixture["q"]
        sample_id = fixture["sample_id"]
        for modulus in fixture["unit_M"]:
            rows.append(build_unit_row(sample_id, p, q, modulus))
        for modulus in fixture["nonunit_M"]:
            rows.append(build_nonunit_row(sample_id, p, q, modulus))
    return rows


def run_self_tests(rows: list[dict[str, Any]]) -> dict[str, Any]:
    unit_rows = [row for row in rows if row["classification"] == "unit_product_ambiguity"]
    nonunit_rows = [row for row in rows if row["classification"] == "direct_gcd_baseline"]
    missing_schema = [
        {"sample_id": row["sample_id"], "M": row["M"], "missing": sorted(REQUIRED_ROW_KEYS - set(row))}
        for row in rows
        if REQUIRED_ROW_KEYS - set(row)
    ]
    rows_with_mismatches = [
        {"sample_id": row["sample_id"], "M": row["M"], "mismatch_flags": row["mismatch_flags"]}
        for row in rows
        if any(row["mismatch_flags"].values())
    ]
    exclusivity_failures = [
        {"sample_id": row["sample_id"], "M": row["M"], "gcd_N_M": row["gcd_N_M"], "classification": row["classification"]}
        for row in rows
        if (row["gcd_N_M"] == 1) != (row["classification"] == "unit_product_ambiguity")
    ]
    tests = {
        "row_count_at_least_20": len(rows) >= 20,
        "unit_rows_at_least_8": len(unit_rows) >= 8,
        "nonunit_rows_at_least_8": len(nonunit_rows) >= 8,
        "zero_classification_mismatches": not rows_with_mismatches,
        "classification_exclusivity": not exclusivity_failures,
        "schema_complete": not missing_schema,
        "unit_pair_count_equals_phi_M": all(
            row["ordered_unit_pair_count"] == row["phi_M"] for row in unit_rows
        ),
        "unit_true_pair_compatible": all(
            not row["mismatch_flags"]["true_pair_not_compatible"] for row in unit_rows
        ),
        "nonunit_gcd_divisibility": all(
            row["gcd_divides_N"] and row["gcd_divides_M"] and 1 < row["gcd_N_M"]
            for row in nonunit_rows
        ),
    }
    return {
        "tests": tests,
        "pass": all(tests.values()),
        "rows_with_mismatches": rows_with_mismatches,
        "classification_exclusivity_failures": exclusivity_failures,
        "schema_failures": missing_schema,
    }


def make_report() -> dict[str, Any]:
    rows = build_rows()
    self_tests = run_self_tests(rows)
    unit_count = sum(row["classification"] == "unit_product_ambiguity" for row in rows)
    nonunit_count = sum(row["classification"] == "direct_gcd_baseline" for row in rows)
    return {
        "workstream_id": WORKSTREAM_ID,
        "artifact": "nonunit_product_residue_gcd_gate_report",
        "generator": Path(__file__).name,
        "claim_boundary": (
            "Generated toy rows only: gcd(N,M)=1 rows are checked against the "
            "P022/P070 phi(M) unit-product ambiguity baseline; gcd(N,M)>1 rows "
            "are classified only as direct gcd/divisibility baselines."
        ),
        "aggregate": {
            "row_count": len(rows),
            "unit_rows": unit_count,
            "nonunit_rows": nonunit_count,
            "classification_mismatch_count": sum(
                any(row["mismatch_flags"].values()) for row in rows
            ),
            "fixture_relation_counts": {
                key: sum(
                    row.get("fixture_gcd_metadata") == key
                    for row in rows
                    if row["classification"] == "direct_gcd_baseline"
                )
                for key in ["equals_p", "equals_q", "equals_N", "other_nontrivial_divisor_of_N"]
            },
        },
        "self_tests": self_tests,
        "rows": rows,
    }


def write_json(report: dict[str, Any], output: Path) -> None:
    output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true", help="fail if generated rows do not pass checks")
    parser.add_argument("--write-json", action="store_true", help="write the compact replay JSON report")
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name(DEFAULT_JSON))
    args = parser.parse_args()

    report = make_report()
    if args.write_json:
        write_json(report, args.output)
        report["output"] = str(args.output)
        report["output_sha256"] = sha256_file(args.output)
    summary = {
        "row_count": report["aggregate"]["row_count"],
        "unit_rows": report["aggregate"]["unit_rows"],
        "nonunit_rows": report["aggregate"]["nonunit_rows"],
        "classification_mismatch_count": report["aggregate"]["classification_mismatch_count"],
        "self_tests_pass": report["self_tests"]["pass"],
    }
    print(json.dumps(summary, indent=2, sort_keys=True))
    if args.self_test and not report["self_tests"]["pass"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
