#!/usr/bin/env python3
"""Deterministic P086 replay for square-root CRT/nonunit precondition rows."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
from typing import Any


WORKSTREAM_ID = "P086-W01-sqrt-nonunit-crt-precondition-replay"
DEFAULT_JSON = "sqrt_nonunit_crt_precondition_replay.json"

FIXTURES = [
    {
        "sample_id": "toy_101_113",
        "p": 101,
        "q": 113,
        "coprime_pairs": [(8, 9), (8, 25), (16, 9)],
        "nonunit_M": [101, 113, 303],
    },
    {
        "sample_id": "toy_103_127",
        "p": 103,
        "q": 127,
        "coprime_pairs": [(8, 9), (8, 25), (16, 25)],
        "nonunit_M": [103, 127, 515],
    },
    {
        "sample_id": "toy_109_131",
        "p": 109,
        "q": 131,
        "coprime_pairs": [(8, 9), (8, 25), (16, 9)],
        "nonunit_M": [109, 131, 763],
    },
    {
        "sample_id": "toy_137_149",
        "p": 137,
        "q": 149,
        "coprime_pairs": [(8, 9), (8, 25), (16, 25)],
        "nonunit_M": [137, 149, 411],
    },
    {
        "sample_id": "toy_151_163",
        "p": 151,
        "q": 163,
        "coprime_pairs": [(8, 9), (8, 25), (16, 9)],
        "nonunit_M": [151, 163],
    },
    {
        "sample_id": "toy_157_173",
        "p": 157,
        "q": 173,
        "coprime_pairs": [(8, 9), (8, 25), (16, 25)],
        "nonunit_M": [157, 173],
    },
    {
        "sample_id": "toy_167_181",
        "p": 167,
        "q": 181,
        "coprime_pairs": [(8, 9), (8, 25), (16, 9)],
        "nonunit_M": [167, 181],
    },
    {
        "sample_id": "toy_179_191",
        "p": 179,
        "q": 191,
        "coprime_pairs": [(8, 9), (8, 25), (16, 25)],
        "nonunit_M": [179, 191],
    },
]

REQUIRED_ROW_KEYS = {
    "sample_id",
    "p",
    "q",
    "N",
    "modulus_data",
    "N_mod_M",
    "gcd_N_M",
    "classification",
    "reason_code",
    "expected_classification",
    "mismatch_flag",
    "true_midpoint_residue",
    "square_root_witness_residue",
    "crt_branch_witnesses",
}


def square_residue_witnesses(modulus: int, residue: int) -> list[int]:
    return [y for y in range(modulus) if (y * y) % modulus == residue % modulus]


def public_square_residue(n: int, modulus: int, r: int) -> int:
    return (r * r + modulus - (n % modulus)) % modulus


def public_predicate_witnesses(n: int, modulus: int, r: int) -> list[int]:
    return square_residue_witnesses(modulus, public_square_residue(n, modulus, r))


def public_predicate_holds(n: int, modulus: int, r: int) -> bool:
    return bool(public_predicate_witnesses(n, modulus, r))


def crt_pair(a: int, m1: int, b: int, m2: int) -> int:
    if math.gcd(m1, m2) != 1:
        raise ValueError(f"CRT moduli are not coprime: {m1}, {m2}")
    inv_m1_mod_m2 = pow(m1, -1, m2)
    inv_m2_mod_m1 = pow(m2, -1, m1)
    return (a * m2 * inv_m2_mod_m1 + b * m1 * inv_m1_mod_m2) % (m1 * m2)


def residue_candidates(n: int, modulus: int) -> list[dict[str, int]]:
    candidates = []
    for r in range(modulus):
        witnesses = public_predicate_witnesses(n, modulus, r)
        if witnesses:
            candidates.append(
                {
                    "residue": r,
                    "public_square_residue": public_square_residue(n, modulus, r),
                    "square_root_witness_residue": witnesses[0],
                    "square_root_witness_count": len(witnesses),
                }
            )
    return candidates


def relation_to_fixture_divisor(d: int, p: int, q: int, n: int) -> str:
    if d == p:
        return "equals_p"
    if d == q:
        return "equals_q"
    if d == n:
        return "equals_N"
    if d > 1 and n % d == 0:
        return "other_public_common_divisor"
    return "not_a_fixture_divisor"


def midpoint_data(p: int, q: int) -> dict[str, int | bool]:
    n = p * q
    a = (p + q) // 2
    g = abs(p - q) // 2
    return {
        "a": a,
        "g": g,
        "fermat_midpoint_identity_holds": a * a == n + g * g,
    }


def choose_component_pair(candidates: list[dict[str, int]], true_residue: int) -> list[dict[str, int]]:
    true_candidates = [candidate for candidate in candidates if candidate["residue"] == true_residue]
    if not true_candidates:
        return []
    alternate_candidates = [candidate for candidate in candidates if candidate["residue"] != true_residue]
    if not alternate_candidates:
        return []
    return [true_candidates[0], alternate_candidates[0]]


def build_coprime_row(base_sample_id: str, p: int, q: int, m1: int, m2: int) -> dict[str, Any]:
    n = p * q
    midpoint = midpoint_data(p, q)
    a = int(midpoint["a"])
    g = int(midpoint["g"])
    product_modulus = m1 * m2
    c1 = choose_component_pair(residue_candidates(n, m1), a % m1)
    c2 = choose_component_pair(residue_candidates(n, m2), a % m2)

    branch_inputs = []
    if c1 and c2:
        branch_inputs = [
            ("true_true", c1[0], c2[0]),
            ("alternate_left_true_right", c1[1], c2[0]),
            ("true_left_alternate_right", c1[0], c2[1]),
            ("alternate_alternate", c1[1], c2[1]),
        ]

    branch_witnesses = []
    for label, left, right in branch_inputs:
        product_residue = crt_pair(left["residue"], m1, right["residue"], m2)
        product_witness = crt_pair(
            left["square_root_witness_residue"],
            m1,
            right["square_root_witness_residue"],
            m2,
        )
        product_public_square = public_square_residue(n, product_modulus, product_residue)
        branch_witnesses.append(
            {
                "label": label,
                "component_residues": {"M1": left["residue"], "M2": right["residue"]},
                "component_square_root_witnesses": {
                    "M1": left["square_root_witness_residue"],
                    "M2": right["square_root_witness_residue"],
                },
                "product_residue": product_residue,
                "product_square_root_witness_residue": product_witness,
                "public_square_residue_mod_product": product_public_square,
                "satisfies_public_predicate": (product_witness * product_witness) % product_modulus
                == product_public_square,
            }
        )

    distinct_product_residues = len({branch["product_residue"] for branch in branch_witnesses})
    satisfying_product_branches = sum(branch["satisfies_public_predicate"] for branch in branch_witnesses)
    expected = "coprime_crt_sqrt_branch_ambiguity"
    mismatch_flags = {
        "fermat_midpoint_identity_failed": not bool(midpoint["fermat_midpoint_identity_holds"]),
        "component_moduli_not_coprime": math.gcd(m1, m2) != 1,
        "product_modulus_not_coprime_to_N": math.gcd(n, product_modulus) != 1,
        "missing_component_true_and_alternate_witnesses": not (len(c1) == 2 and len(c2) == 2),
        "fewer_than_two_distinct_product_residues": distinct_product_residues < 2,
        "fewer_than_two_product_public_predicate_witnesses": satisfying_product_branches < 2,
        "classification_mismatch": math.gcd(n, product_modulus) != 1,
    }
    return {
        "sample_id": f"{base_sample_id}_crt_{m1}x{m2}",
        "p": p,
        "q": q,
        "N": n,
        "modulus_data": {
            "kind": "coprime_crt_product",
            "M1": m1,
            "M2": m2,
            "M": product_modulus,
            "components_coprime": math.gcd(m1, m2) == 1,
        },
        "N_mod_M": n % product_modulus,
        "gcd_N_M": math.gcd(n, product_modulus),
        "classification": "coprime_crt_sqrt_branch_ambiguity",
        "reason_code": "gcd_one_and_distinct_public_predicate_crt_branches",
        "expected_classification": expected,
        "mismatch_flag": any(mismatch_flags.values()),
        "mismatch_flags": mismatch_flags,
        "fermat_midpoint": midpoint,
        "true_midpoint_residue": a % product_modulus,
        "square_root_witness_residue": g % product_modulus,
        "component_public_predicate_witnesses": {
            "M1": c1,
            "M2": c2,
        },
        "crt_branch_witnesses": branch_witnesses,
        "distinct_product_branch_count": distinct_product_residues,
        "satisfying_product_branch_count": satisfying_product_branches,
    }


def build_nonunit_row(base_sample_id: str, p: int, q: int, modulus: int) -> dict[str, Any]:
    n = p * q
    midpoint = midpoint_data(p, q)
    d = math.gcd(n, modulus)
    expected = "nonunit_direct_gcd_baseline"
    mismatch_flags = {
        "fermat_midpoint_identity_failed": not bool(midpoint["fermat_midpoint_identity_holds"]),
        "gcd_not_greater_than_one": not (1 < d),
        "gcd_does_not_divide_N": n % d != 0,
        "gcd_does_not_divide_M": modulus % d != 0,
        "classification_mismatch": not (1 < d),
    }
    return {
        "sample_id": f"{base_sample_id}_nonunit_M{modulus}",
        "p": p,
        "q": q,
        "N": n,
        "modulus_data": {"kind": "nonunit_public_modulus", "M": modulus},
        "N_mod_M": n % modulus,
        "gcd_N_M": d,
        "classification": "nonunit_direct_gcd_baseline",
        "reason_code": "public_gcd_exceeds_one_so_direct_divisibility_baseline",
        "expected_classification": expected,
        "mismatch_flag": any(mismatch_flags.values()),
        "mismatch_flags": mismatch_flags,
        "fermat_midpoint": midpoint,
        "true_midpoint_residue": int(midpoint["a"]) % modulus,
        "square_root_witness_residue": None,
        "crt_branch_witnesses": [],
        "gcd_divides_N": n % d == 0,
        "gcd_divides_M": modulus % d == 0,
        "fixture_gcd_metadata": relation_to_fixture_divisor(d, p, q, n),
    }


def build_rows() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for fixture in FIXTURES:
        p = fixture["p"]
        q = fixture["q"]
        sample_id = fixture["sample_id"]
        for m1, m2 in fixture["coprime_pairs"]:
            rows.append(build_coprime_row(sample_id, p, q, m1, m2))
        for modulus in fixture["nonunit_M"]:
            rows.append(build_nonunit_row(sample_id, p, q, modulus))
    return rows


def run_self_tests(rows: list[dict[str, Any]]) -> dict[str, Any]:
    coprime_rows = [row for row in rows if row["classification"] == "coprime_crt_sqrt_branch_ambiguity"]
    nonunit_rows = [row for row in rows if row["classification"] == "nonunit_direct_gcd_baseline"]
    schema_failures = [
        {
            "sample_id": row["sample_id"],
            "missing": sorted(REQUIRED_ROW_KEYS - set(row)),
        }
        for row in rows
        if REQUIRED_ROW_KEYS - set(row)
    ]
    classification_exclusivity_failures = [
        {
            "sample_id": row["sample_id"],
            "classification": row["classification"],
            "gcd_N_M": row["gcd_N_M"],
        }
        for row in rows
        if (row["gcd_N_M"] == 1)
        != (row["classification"] == "coprime_crt_sqrt_branch_ambiguity")
    ]
    public_predicate_failures = [
        {
            "sample_id": row["sample_id"],
            "bad_branches": [
                branch for branch in row["crt_branch_witnesses"] if not branch["satisfies_public_predicate"]
            ],
        }
        for row in coprime_rows
        if any(not branch["satisfies_public_predicate"] for branch in row["crt_branch_witnesses"])
    ]
    branch_distinctness_failures = [
        {
            "sample_id": row["sample_id"],
            "distinct_product_branch_count": row["distinct_product_branch_count"],
        }
        for row in coprime_rows
        if row["distinct_product_branch_count"] < 2
    ]
    gcd_divisibility_failures = [
        {
            "sample_id": row["sample_id"],
            "gcd_N_M": row["gcd_N_M"],
            "gcd_divides_N": row["gcd_divides_N"],
            "gcd_divides_M": row["gcd_divides_M"],
        }
        for row in nonunit_rows
        if not (1 < row["gcd_N_M"] and row["gcd_divides_N"] and row["gcd_divides_M"])
    ]
    mismatch_rows = [
        {
            "sample_id": row["sample_id"],
            "mismatch_flags": row["mismatch_flags"],
        }
        for row in rows
        if row["mismatch_flag"]
    ]
    tests = {
        "row_count_at_least_40": len(rows) >= 40,
        "coprime_rows_at_least_16": len(coprime_rows) >= 16,
        "nonunit_rows_at_least_16": len(nonunit_rows) >= 16,
        "zero_classification_mismatches": not mismatch_rows,
        "classification_exclusivity": not classification_exclusivity_failures,
        "public_predicate_witness_validity": not public_predicate_failures,
        "crt_branch_distinctness": not branch_distinctness_failures,
        "nonunit_gcd_divisibility": not gcd_divisibility_failures,
        "json_schema_completeness": not schema_failures,
    }
    return {
        "tests": tests,
        "pass": all(tests.values()),
        "schema_failures": schema_failures,
        "classification_exclusivity_failures": classification_exclusivity_failures,
        "public_predicate_failures": public_predicate_failures,
        "branch_distinctness_failures": branch_distinctness_failures,
        "gcd_divisibility_failures": gcd_divisibility_failures,
        "mismatch_rows": mismatch_rows,
    }


def make_report() -> dict[str, Any]:
    rows = build_rows()
    self_tests = run_self_tests(rows)
    coprime_rows = [row for row in rows if row["classification"] == "coprime_crt_sqrt_branch_ambiguity"]
    nonunit_rows = [row for row in rows if row["classification"] == "nonunit_direct_gcd_baseline"]
    return {
        "workstream_id": WORKSTREAM_ID,
        "artifact": "sqrt_nonunit_crt_precondition_replay",
        "generator": Path(__file__).name,
        "claim_boundary": (
            "Generated toy RSA-style semiprime rows only: coprime rows show finite "
            "public modular-square-root CRT branch ambiguity under gcd(N,M1*M2)=1; "
            "nonunit rows are classified only as direct gcd/divisibility baselines."
        ),
        "public_predicate_definition": (
            "PublicPredicate N M r means (r*r + M - (N % M)) % M is a square modulo M."
        ),
        "aggregate": {
            "row_count": len(rows),
            "coprime_crt_sqrt_branch_ambiguity_rows": len(coprime_rows),
            "nonunit_direct_gcd_baseline_rows": len(nonunit_rows),
            "classification_mismatch_count": sum(row["mismatch_flag"] for row in rows),
            "min_distinct_product_branch_count": min(
                row["distinct_product_branch_count"] for row in coprime_rows
            ),
            "min_satisfying_product_branch_count": min(
                row["satisfying_product_branch_count"] for row in coprime_rows
            ),
            "fixture_gcd_metadata_counts": {
                key: sum(row.get("fixture_gcd_metadata") == key for row in nonunit_rows)
                for key in ["equals_p", "equals_q", "equals_N", "other_public_common_divisor"]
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
        "coprime_crt_sqrt_branch_ambiguity_rows": report["aggregate"][
            "coprime_crt_sqrt_branch_ambiguity_rows"
        ],
        "nonunit_direct_gcd_baseline_rows": report["aggregate"]["nonunit_direct_gcd_baseline_rows"],
        "classification_mismatch_count": report["aggregate"]["classification_mismatch_count"],
        "self_tests_pass": report["self_tests"]["pass"],
    }
    print(json.dumps(summary, indent=2, sort_keys=True))
    if args.self_test and not report["self_tests"]["pass"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
