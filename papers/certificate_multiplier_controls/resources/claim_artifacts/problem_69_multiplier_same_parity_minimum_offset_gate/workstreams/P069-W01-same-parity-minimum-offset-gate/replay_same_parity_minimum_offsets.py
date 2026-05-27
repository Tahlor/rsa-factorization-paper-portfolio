#!/usr/bin/env python3
"""Replay retained P034/P017 rows for the P069 same-parity minimum gate.

This audits existing toy fixtures only.  It joins retained P034 row checks back
to P017 rows and sample factors, factors only the retained small multiplier
`k`, enumerates divisors of `kN`, and compares square-found rows against the
minimum midpoint among same-parity factor pairs of the supplied target.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple


ROOT = Path(__file__).resolve().parents[3]
WORKSTREAM_DIR = Path(__file__).resolve().parent
P017_JSON = (
    ROOT
    / "problem_17_public_multiplier_near_square_bias_barrier"
    / "artifacts"
    / "public_near_square_multiplier_results.json"
)
P034_JSON = (
    ROOT
    / "problem_34_multiplier_fermat_offset_transfer_barrier"
    / "workstreams"
    / "P034-W01-factor-pair-offset-transfer"
    / "p017_multiplier_offset_replay.json"
)
DEFAULT_OUTPUT = WORKSTREAM_DIR / "same_parity_minimum_offset_replay.json"


Key = Tuple[str, int, str, int, int]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def ceil_sqrt(n: int) -> int:
    r = math.isqrt(n)
    return r if r * r == n else r + 1


def row_key(row: Dict[str, Any]) -> Key:
    return (
        str(row["sample_id"]),
        int(row["bits"]),
        str(row["family"]),
        int(row["retained_k"]),
        int(row["retained_rank"]),
    )


def factor_small(n: int) -> Dict[int, int]:
    factors: Dict[int, int] = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors[d] = factors.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors


def merge_factorizations(*factorizations: Dict[int, int]) -> Dict[int, int]:
    merged: Dict[int, int] = {}
    for factorization in factorizations:
        for prime, exponent in factorization.items():
            merged[prime] = merged.get(prime, 0) + exponent
    return merged


def divisors_from_factorization(factors: Dict[int, int]) -> List[int]:
    divisors = [1]
    for prime, exponent in sorted(factors.items()):
        powers = [prime**e for e in range(exponent + 1)]
        divisors = [d * p for d in divisors for p in powers]
    return sorted(divisors)


def same_parity_pairs(target: int, factors: Dict[int, int]) -> List[Dict[str, int]]:
    pairs: List[Dict[str, int]] = []
    for u in divisors_from_factorization(factors):
        v = target // u
        if u > v:
            break
        if u * v != target:
            raise AssertionError("divisor enumeration produced a non-divisor")
        if (u - v) % 2 != 0:
            continue
        A = (u + v) // 2
        B = (v - u) // 2
        pairs.append(
            {
                "u": u,
                "v": v,
                "A": A,
                "B": B,
                "offset": A - ceil_sqrt(target),
                "square_gap_identity": A * A - target == B * B,
            }
        )
    pairs.sort(key=lambda p: (p["A"], p["u"], p["v"]))
    return pairs


def pair_projection(pair: Optional[Dict[str, Any]]) -> Optional[Dict[str, int]]:
    if pair is None:
        return None
    return {k: int(pair[k]) for k in ("u", "v", "A", "B", "offset")}


def first_mismatch(
    mismatches: List[Dict[str, Any]],
    category: str,
    p034_row: Dict[str, Any],
    expected: Any,
    actual: Any,
) -> None:
    mismatches.append(
        {
            "category": category,
            "sample_id": p034_row["sample_id"],
            "bits": p034_row["bits"],
            "family": p034_row["family"],
            "retained_k": p034_row["retained_k"],
            "retained_rank": p034_row["retained_rank"],
            "expected": expected,
            "actual": actual,
        }
    )


def replay(p017_path: Path, p034_path: Path) -> Dict[str, Any]:
    p017 = json.loads(p017_path.read_text())
    p034 = json.loads(p034_path.read_text())

    p017_rows = {row_key(row): row for row in p017["rows"]}
    sample_rows = {sample["sample_id"]: sample for sample in p017["samples"]}
    mismatches: List[Dict[str, Any]] = []
    row_reports: List[Dict[str, Any]] = []

    summary: Dict[str, Any] = {
        "p034_row_count": len(p034["row_checks"]),
        "p017_row_count": len(p017["rows"]),
        "joined_row_count": 0,
        "square_found_count": 0,
        "no_square_mod4_count": 0,
        "scan_cap_exhausted_count": 0,
        "same_parity_pair_enumeration_status": "complete",
        "square_row_minimum_offset_mismatch_count": 0,
        "square_row_pair_explanation_mismatch_count": 0,
        "mod4_mismatch_count": 0,
        "scan_cap_classification_mismatch_count": 0,
        "rows_with_same_parity_pairs": 0,
        "scan_cap_exhausted_with_minimum_offset": 0,
        "scan_cap_exhausted_minimum_exceeds_cap": 0,
        "first_mismatch": None,
    }

    for p034_row in p034["row_checks"]:
        key = row_key(p034_row)
        if key not in p017_rows:
            first_mismatch(mismatches, "join_missing_p017_row", p034_row, "present", "missing")
            continue
        p017_row = p017_rows[key]
        sample = sample_rows.get(p034_row["sample_id"])
        if sample is None:
            first_mismatch(mismatches, "join_missing_sample", p034_row, "present", "missing")
            continue

        summary["joined_row_count"] += 1
        N = int(p017_row["N"])
        k = int(p017_row["retained_k"])
        target = k * N
        cap = int(p017_row["scan_cap"])
        p = int(sample["p"])
        q = int(sample["q"])
        if p * q != N:
            first_mismatch(mismatches, "sample_factor_product", p034_row, N, p * q)
            continue

        factors = merge_factorizations(factor_small(k), factor_small(p), factor_small(q))
        pairs = same_parity_pairs(target, factors)
        min_pair = pairs[0] if pairs else None
        if pairs:
            summary["rows_with_same_parity_pairs"] += 1

        target_mod4 = target % 4
        p034_square = bool(p034_row["square_found"])
        p034_skip = p034_row["skipped_reason"]

        if p034_square:
            summary["square_found_count"] += 1
            expected_offset = int(p034_row["first_square_offset"])
            actual_offset = None if min_pair is None else min_pair["offset"]
            if actual_offset != expected_offset:
                summary["square_row_minimum_offset_mismatch_count"] += 1
                first_mismatch(
                    mismatches,
                    "square_row_minimum_offset",
                    p034_row,
                    expected_offset,
                    actual_offset,
                )
            expected_pair = pair_projection(p034_row["pair_explanation"])
            actual_pair = pair_projection(min_pair)
            if actual_pair != expected_pair:
                summary["square_row_pair_explanation_mismatch_count"] += 1
                first_mismatch(
                    mismatches,
                    "square_row_pair_explanation",
                    p034_row,
                    expected_pair,
                    actual_pair,
                )

        if p034_skip == "kN_is_2_mod_4_no_difference_of_squares":
            summary["no_square_mod4_count"] += 1
            mod4_ok = target_mod4 == 2 and not pairs
            if not mod4_ok:
                summary["mod4_mismatch_count"] += 1
                first_mismatch(
                    mismatches,
                    "mod4_no_same_parity_pair",
                    p034_row,
                    {"target_mod4": 2, "same_parity_pairs": 0},
                    {"target_mod4": target_mod4, "same_parity_pairs": len(pairs)},
                )

        if p034_skip == "scan_cap_exhausted":
            summary["scan_cap_exhausted_count"] += 1
            if min_pair is not None:
                summary["scan_cap_exhausted_with_minimum_offset"] += 1
                if min_pair["offset"] >= cap:
                    summary["scan_cap_exhausted_minimum_exceeds_cap"] += 1
                else:
                    summary["scan_cap_classification_mismatch_count"] += 1
                    first_mismatch(
                        mismatches,
                        "scan_cap_exhausted_but_minimum_before_cap",
                        p034_row,
                        {"minimum_offset": f">= {cap}"},
                        {"minimum_offset": min_pair["offset"]},
                    )

        row_reports.append(
            {
                "sample_id": p034_row["sample_id"],
                "bits": int(p034_row["bits"]),
                "family": p034_row["family"],
                "retained_rank": int(p034_row["retained_rank"]),
                "retained_k": k,
                "target_mod4": target_mod4,
                "scan_cap": cap,
                "square_found": p034_square,
                "skipped_reason": p034_skip,
                "same_parity_pair_count": len(pairs),
                "minimum_pair": pair_projection(min_pair),
                "p034_first_square_offset": p034_row["first_square_offset"],
                "minimum_offset_exceeds_or_equals_scan_cap": (
                    None if min_pair is None else min_pair["offset"] >= cap
                ),
                "mod4_no_same_parity_pair_verified": (
                    target_mod4 == 2 and not pairs
                    if p034_skip == "kN_is_2_mod_4_no_difference_of_squares"
                    else False
                ),
            }
        )

    if mismatches:
        summary["same_parity_pair_enumeration_status"] = "complete_with_mismatches"
        summary["first_mismatch"] = mismatches[0]
    summary["zero_square_row_minimum_offset_mismatches"] = (
        summary["square_row_minimum_offset_mismatch_count"] == 0
    )
    summary["zero_mod4_mismatches"] = summary["mod4_mismatch_count"] == 0
    summary["zero_scan_cap_classification_mismatches"] = (
        summary["scan_cap_classification_mismatch_count"] == 0
    )
    summary["zero_mismatch_replay"] = not mismatches

    return {
        "problem_id": "problem_69",
        "work_order_id": "P069-W01-same-parity-minimum-offset-gate",
        "source_paths": {
            "p017_json": str(p017_path.relative_to(ROOT)),
            "p034_json": str(p034_path.relative_to(ROOT)),
        },
        "source_digests": {
            str(p017_path.relative_to(ROOT)): sha256_file(p017_path),
            str(p034_path.relative_to(ROOT)): sha256_file(p034_path),
        },
        "commands": [
            "python3 problem_69_multiplier_same_parity_minimum_offset_gate/workstreams/P069-W01-same-parity-minimum-offset-gate/replay_same_parity_minimum_offsets.py --write-json",
            "python3 -m json.tool problem_69_multiplier_same_parity_minimum_offset_gate/workstreams/P069-W01-same-parity-minimum-offset-gate/same_parity_minimum_offset_replay.json >/dev/null",
        ],
        "parameters": {
            "retained_rows_only": True,
            "factorization_source": "P017 toy sample p,q plus local trial division of retained k",
            "public_multiplier_search_rerun": False,
            "scan_cap_semantics": "P017 scans offsets 0 <= offset < scan_cap",
        },
        "summary": summary,
        "row_checks": row_reports,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--p017-json", type=Path, default=P017_JSON)
    parser.add_argument("--p034-json", type=Path, default=P034_JSON)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--write-json", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    payload = replay(args.p017_json.resolve(), args.p034_json.resolve())
    if args.write_json:
        args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps(payload["summary"], indent=2, sort_keys=True))
    if not payload["summary"]["zero_mismatch_replay"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
