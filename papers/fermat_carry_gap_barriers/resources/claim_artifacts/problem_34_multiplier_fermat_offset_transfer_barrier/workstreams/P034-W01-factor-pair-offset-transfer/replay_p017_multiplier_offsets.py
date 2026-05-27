#!/usr/bin/env python3
"""Replay retained P017 multiplier rows for P034-W01.

The script reads the existing P017 JSON artifact and recomputes only the
recorded rows.  It does not enumerate new multiplier families or search for new
`k` values.
"""

from __future__ import annotations

import argparse
import json
import math
import time
from pathlib import Path
from typing import Any, Dict, List, Optional


ROOT = Path(__file__).resolve().parents[3]
WORKSTREAM_DIR = Path(__file__).resolve().parent
P017_JSON = (
    ROOT
    / "problem_17_public_multiplier_near_square_bias_barrier"
    / "artifacts"
    / "public_near_square_multiplier_results.json"
)
DEFAULT_OUTPUT = WORKSTREAM_DIR / "p017_multiplier_offset_replay.json"


def ceil_sqrt(n: int) -> int:
    r = math.isqrt(n)
    return r if r * r == n else r + 1


def score_k(N: int, k: int) -> Dict[str, float | int]:
    target = k * N
    a0 = ceil_sqrt(target)
    delta = a0 * a0 - target
    return {
        "ceil_sqrt_kN": a0,
        "delta_score": delta,
        "normalized_score": delta / math.sqrt(target),
    }


def nontrivial_factors(N: int, *values: int) -> List[int]:
    return sorted({g for g in values if 1 < g < N and N % g == 0})


def scan_row(N: int, k: int, cap: int) -> Dict[str, Any]:
    target = k * N
    a0 = ceil_sqrt(target)
    start = time.perf_counter()
    if target % 4 == 2:
        return {
            "offsets_scanned": 0,
            "square_found": False,
            "first_square_offset": None,
            "gcd_a_minus_b_N": 1,
            "gcd_a_plus_b_N": 1,
            "nontrivial_factors": [],
            "runtime_s": time.perf_counter() - start,
            "skipped_reason": "kN_is_2_mod_4_no_difference_of_squares",
            "pair_explanation": None,
        }

    for offset in range(cap):
        a = a0 + offset
        b2 = a * a - target
        b = math.isqrt(b2)
        if b * b == b2:
            left = a - b
            right = a + b
            gcd_left = math.gcd(left, N)
            gcd_right = math.gcd(right, N)
            A = (left + right) // 2
            B = (right - left) // 2
            pair_explanation = {
                "u": left,
                "v": right,
                "A": A,
                "B": B,
                "offset": offset,
                "u_times_v_equals_kN": left * right == target,
                "same_parity": (left - right) % 2 == 0,
                "midpoint_equals_a": A == a,
                "gap_equals_b": B == b,
                "offset_equals_A_minus_ceil_sqrt": offset == A - a0,
                "square_gap_identity": A * A - target == B * B,
                "gcd_a_minus_b_N": gcd_left,
                "gcd_a_plus_b_N": gcd_right,
            }
            return {
                "offsets_scanned": offset + 1,
                "square_found": True,
                "first_square_offset": offset,
                "gcd_a_minus_b_N": gcd_left,
                "gcd_a_plus_b_N": gcd_right,
                "nontrivial_factors": nontrivial_factors(N, gcd_left, gcd_right),
                "runtime_s": time.perf_counter() - start,
                "skipped_reason": None,
                "pair_explanation": pair_explanation,
            }

    return {
        "offsets_scanned": cap,
        "square_found": False,
        "first_square_offset": None,
        "gcd_a_minus_b_N": 1,
        "gcd_a_plus_b_N": 1,
        "nontrivial_factors": [],
        "runtime_s": time.perf_counter() - start,
        "skipped_reason": "scan_cap_exhausted",
        "pair_explanation": None,
    }


def mod4_no_difference_of_squares_verified(target: int) -> bool:
    residues = {(x * x - y * y) % 4 for x in range(4) for y in range(4)}
    return target % 4 == 2 and 2 not in residues


def mismatch(category: str, row: Dict[str, Any], field: str, expected: Any, actual: Any) -> Dict[str, Any]:
    return {
        "category": category,
        "sample_id": row["sample_id"],
        "family": row["family"],
        "retained_rank": row["retained_rank"],
        "retained_k": row["retained_k"],
        "field": field,
        "expected": expected,
        "actual": actual,
    }


def replay(p017_path: Path) -> Dict[str, Any]:
    source = json.loads(p017_path.read_text())
    rows = source["rows"]
    summary = {
        "source_path": str(p017_path.relative_to(ROOT)),
        "row_count": len(rows),
        "square_found_count": 0,
        "skipped_mod4_count": 0,
        "gcd_recovery_count": 0,
        "near_square_score_mismatches": 0,
        "first_offset_mismatches": 0,
        "gcd_branch_mismatches": 0,
        "mod4_disposition_mismatches": 0,
        "first_mismatch": None,
        "mod4_no_difference_of_squares_rows_verified": 0,
        "pair_explanations_checked": 0,
        "pair_explanation_mismatches": 0,
    }
    row_checks: List[Dict[str, Any]] = []
    mismatches: List[Dict[str, Any]] = []

    for row in rows:
        N = int(row["N"])
        k = int(row["retained_k"])
        cap = int(row["scan_cap"])
        target = k * N
        score = score_k(N, k)
        scan = scan_row(N, k, cap)

        if int(row["delta_score"]) != score["delta_score"]:
            summary["near_square_score_mismatches"] += 1
            mismatches.append(mismatch("near_square_score", row, "delta_score", row["delta_score"], score["delta_score"]))
        if not math.isclose(
            float(row["normalized_score"]),
            float(score["normalized_score"]),
            rel_tol=0.0,
            abs_tol=1e-15,
        ):
            summary["near_square_score_mismatches"] += 1
            mismatches.append(
                mismatch(
                    "near_square_score",
                    row,
                    "normalized_score",
                    row["normalized_score"],
                    score["normalized_score"],
                )
            )

        for field in ("square_found", "first_square_offset", "offsets_scanned", "skipped_reason"):
            if row[field] != scan[field]:
                summary["first_offset_mismatches"] += 1
                mismatches.append(mismatch("first_offset", row, field, row[field], scan[field]))

        for field in ("gcd_a_minus_b_N", "gcd_a_plus_b_N", "nontrivial_factors"):
            if row[field] != scan[field]:
                summary["gcd_branch_mismatches"] += 1
                mismatches.append(mismatch("gcd_branch", row, field, row[field], scan[field]))

        expected_mod4_skip = target % 4 == 2
        recorded_mod4_skip = row["skipped_reason"] == "kN_is_2_mod_4_no_difference_of_squares"
        replayed_mod4_skip = scan["skipped_reason"] == "kN_is_2_mod_4_no_difference_of_squares"
        mod4_verified = mod4_no_difference_of_squares_verified(target) if expected_mod4_skip else False
        if expected_mod4_skip:
            summary["skipped_mod4_count"] += 1
            if mod4_verified:
                summary["mod4_no_difference_of_squares_rows_verified"] += 1
        if recorded_mod4_skip != expected_mod4_skip or replayed_mod4_skip != expected_mod4_skip:
            summary["mod4_disposition_mismatches"] += 1
            mismatches.append(
                mismatch(
                    "mod4_disposition",
                    row,
                    "kN_mod_4_skip",
                    {"target_mod4": target % 4, "recorded": recorded_mod4_skip},
                    {"target_mod4": target % 4, "replayed": replayed_mod4_skip},
                )
            )

        pair_explanation = scan["pair_explanation"]
        if scan["square_found"]:
            summary["square_found_count"] += 1
            if scan["nontrivial_factors"]:
                summary["gcd_recovery_count"] += 1
            summary["pair_explanations_checked"] += 1
            pair_ok = bool(pair_explanation) and all(
                bool(pair_explanation[key])
                for key in (
                    "u_times_v_equals_kN",
                    "same_parity",
                    "midpoint_equals_a",
                    "gap_equals_b",
                    "offset_equals_A_minus_ceil_sqrt",
                    "square_gap_identity",
                )
            )
            if not pair_ok:
                summary["pair_explanation_mismatches"] += 1
                mismatches.append(mismatch("pair_explanation", row, "factor_pair_explanation", True, pair_explanation))

        row_checks.append(
            {
                "sample_id": row["sample_id"],
                "bits": row["bits"],
                "family": row["family"],
                "retained_rank": row["retained_rank"],
                "retained_k": k,
                "target_mod4": target % 4,
                "ceil_sqrt_kN": score["ceil_sqrt_kN"],
                "delta_score": score["delta_score"],
                "square_found": scan["square_found"],
                "first_square_offset": scan["first_square_offset"],
                "skipped_reason": scan["skipped_reason"],
                "nontrivial_factors": scan["nontrivial_factors"],
                "pair_explanation": pair_explanation,
                "mod4_no_difference_of_squares_verified": mod4_verified,
            }
        )

    if mismatches:
        summary["first_mismatch"] = mismatches[0]

    summary["zero_mismatch_replay"] = not mismatches
    return {
        "problem_id": "problem_34",
        "work_order_id": "P034-W01-factor-pair-offset-transfer",
        "source_problem_id": source["problem_id"],
        "source_work_order_id": source["work_order_id"],
        "parameters": {
            "p017_json": str(p017_path.relative_to(ROOT)),
            "replayed_existing_rows_only": True,
            "scan_cap_source": "per-row P017 scan_cap",
            "normalized_score_abs_tolerance": 1e-15,
        },
        "summary": summary,
        "row_checks": row_checks,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--p017-json", type=Path, default=P017_JSON)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--write-json", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    payload = replay(args.p017_json.resolve())
    if args.write_json:
        args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps(payload["summary"], indent=2, sort_keys=True))
    if not payload["summary"]["zero_mismatch_replay"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

