#!/usr/bin/env python3
"""Replay the P072 denominator-free CFRAC endpoints through P082-style classes."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
from typing import Any


WORKSTREAM = Path(
    "problem_84_cfrac_denominator_endpoint_bridge_gate/workstreams/"
    "P084-W01-denominator-endpoint-bridge-gate"
)
P072_RESULT = Path(
    "problem_72_cfrac_denominator_free_equivalence_gate/workstreams/"
    "P072-W01-denominator-free-equivalence-gate/p072_denominator_free_gate_result.json"
)
P072_LEAN = Path(
    "problem_72_cfrac_denominator_free_equivalence_gate/workstreams/"
    "P072-W02-general-denominator-free-product-lemma/denominator_free_product_lemma.lean"
)
P082_LEAN = Path(
    "problem_82_square_congruence_trivial_endpoint_boundary/workstreams/"
    "P082-W01-square-congruence-endpoint-classifier/square_endpoint_classifier.lean"
)
P082_REPORT = Path(
    "problem_82_square_congruence_trivial_endpoint_boundary/workstreams/"
    "P082-W01-square-congruence-endpoint-classifier/square_endpoint_replay_report.json"
)
REPORT_PATH = WORKSTREAM / "p084_denominator_endpoint_bridge_report.json"


FIXTURES = {
    "accepted": {
        "id": "w04_compact_repair_32-0_factor_recovery_sample_0",
        "expected": {
            "square_congruence_valid": True,
            "x_square_mod_N": 489482672,
            "y_square_mod_N": 489482672,
            "minus_gcd": 47609,
            "plus_gcd": 50129,
            "minus_endpoint_class": "nontrivial",
            "plus_endpoint_class": "nontrivial",
            "selected_branch": "minus",
            "reason_code": "selected_branch_nontrivial_factor",
        },
    },
    "rejected": {
        "id": "w03_original_malformed_32-0_factor_recovery_sample_0",
        "expected": {
            "square_congruence_valid": False,
            "x_square_mod_N": 489482672,
            "y_square_mod_N": 2375084726,
            "reason_code": "SQUARE_CONGRUENCE_MISMATCH",
            "endpoint_classification": "skipped_square_congruence_mismatch",
        },
    },
}


def sha256_path(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def endpoint_class(gcd_value: int, modulus: int) -> str:
    if gcd_value == 1:
        return "trivial_one"
    if gcd_value == modulus:
        return "trivial_N"
    if 1 < gcd_value < modulus:
        return "nontrivial"
    return "outside_endpoint_boundary"


def reason_code(square_valid: bool, selected_branch: str | None, observed: dict[str, Any]) -> str:
    if not square_valid:
        return "SQUARE_CONGRUENCE_MISMATCH"
    if selected_branch is None:
        return "NO_SELECTED_BRANCH"
    selected_class = observed[f"{selected_branch}_endpoint_class"]
    if selected_class == "nontrivial":
        return "selected_branch_nontrivial_factor"
    return f"selected_branch_{selected_class}"


def compare(expected: dict[str, Any], observed: dict[str, Any]) -> list[dict[str, Any]]:
    mismatches = []
    for key, expected_value in expected.items():
        observed_value = observed.get(key)
        if observed_value != expected_value:
            mismatches.append(
                {"field": key, "expected": expected_value, "observed": observed_value}
            )
    return mismatches


def selected_cases(p072_data: dict[str, Any]) -> dict[str, dict[str, Any]]:
    cases = {}
    for case in p072_data["selected_supplied_certificate_cases"]:
        cases[case["id"]] = case
    return cases


def replay_row(case: dict[str, Any], expected: dict[str, Any]) -> dict[str, Any]:
    modulus = int(case["N"])
    x_value = int(case["x"])
    y_value = int(case["y"])
    x_square = (x_value * x_value) % modulus
    y_square = (y_value * y_value) % modulus
    square_valid = x_square == y_square
    selected_branch = case.get("branch") if square_valid else None

    observed: dict[str, Any] = {
        "square_congruence_valid": square_valid,
        "x_square_mod_N": x_square,
        "y_square_mod_N": y_square,
    }
    if square_valid:
        minus_gcd = math.gcd(max(x_value - y_value, 0), modulus)
        plus_gcd = math.gcd(x_value + y_value, modulus)
        observed.update(
            {
                "minus_gcd": minus_gcd,
                "plus_gcd": plus_gcd,
                "minus_endpoint_class": endpoint_class(minus_gcd, modulus),
                "plus_endpoint_class": endpoint_class(plus_gcd, modulus),
                "selected_branch": selected_branch,
            }
        )
    else:
        observed["endpoint_classification"] = "skipped_square_congruence_mismatch"

    observed["reason_code"] = reason_code(square_valid, selected_branch, observed)

    return {
        "row_id": case["id"],
        "row_class": case["row_class"],
        "source_row_id": case["source_row_id"],
        "inputs": {
            "N": modulus,
            "x": x_value,
            "y": y_value,
            "declared_d": case.get("declared_d"),
            "declared_branch": case.get("branch"),
            "minus_branch_subtraction": "Nat.sub/max(x-y,0)",
        },
        "expected": expected,
        "observed": observed,
        "mismatches": compare(expected, observed),
    }


def build_report() -> dict[str, Any]:
    p072_data = json.loads(P072_RESULT.read_text())
    cases = selected_cases(p072_data)
    rows = []
    for fixture in (FIXTURES["accepted"], FIXTURES["rejected"]):
        row_id = fixture["id"]
        if row_id not in cases:
            raise KeyError(f"P072 source JSON does not contain required row {row_id}")
        rows.append(replay_row(cases[row_id], fixture["expected"]))

    mismatch_count = sum(len(row["mismatches"]) for row in rows)
    return {
        "schema_version": 1,
        "work_order_id": "P084-W01-denominator-endpoint-bridge-gate",
        "status": "passed" if mismatch_count == 0 else "failed",
        "rows": rows,
        "summary": {
            "rows_checked": len(rows),
            "expected_vs_observed_mismatch_count": mismatch_count,
            "zero_mismatches": mismatch_count == 0,
            "accepted_row_id": FIXTURES["accepted"]["id"],
            "rejected_row_id": FIXTURES["rejected"]["id"],
        },
        "source_paths": [
            str(P072_RESULT),
            str(P072_LEAN),
            str(P082_LEAN),
            str(P082_REPORT),
        ],
        "source_sha256": {
            str(path): sha256_path(path)
            for path in (P072_RESULT, P072_LEAN, P082_LEAN, P082_REPORT)
        },
        "claim_boundary": (
            "Finite replay only for the two named P072 supplied toy RSA-style "
            "CFRAC fixtures over N=2386591561. The replay verifies square "
            "congruence status and P082-style endpoint reason codes; it does "
            "not claim relation generation, smoothness yield, asymptotic "
            "speed-up, GNFS improvement, or practical RSA breakage."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()

    report = build_report()
    if args.self_test:
        assert report["summary"]["rows_checked"] == 2
        assert report["summary"]["zero_mismatches"] is True
        assert report["rows"][0]["observed"]["reason_code"] == "selected_branch_nontrivial_factor"
        assert report["rows"][1]["observed"]["reason_code"] == "SQUARE_CONGRUENCE_MISMATCH"
        print("self-test passed: 2 rows, zero mismatches")
        return 0

    REPORT_PATH.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(f"wrote {REPORT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
