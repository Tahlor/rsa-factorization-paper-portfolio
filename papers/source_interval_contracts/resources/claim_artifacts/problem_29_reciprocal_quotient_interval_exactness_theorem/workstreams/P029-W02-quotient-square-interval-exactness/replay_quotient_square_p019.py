#!/usr/bin/env python3
"""Replay P019 quotient_floor_2U_times_q_over_p rows with exact endpoints."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
from typing import Any


WORKSTREAM = Path(__file__).resolve().parent
REPO = WORKSTREAM.parents[2]
P019_JSON = (
    REPO
    / "problem_19_reciprocal_quotient_leakage_barrier"
    / "workstreams"
    / "P019-W01-reciprocal-quotient-leakage-catalogue"
    / "reciprocal_quotient_catalogue.json"
)
DEFAULT_OUTPUT = WORKSTREAM / "quotient_square_p019_replay.json"
LEAK_MODEL = "quotient_floor_2U_times_q_over_p"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def interval_size(intervals: list[list[int]]) -> int:
    return sum(hi - lo + 1 for lo, hi in intervals)


def quotient_factor_interval(
    scaled_n: int,
    z_min: int,
    z_max: int,
    factor_lo: int,
    factor_hi: int,
) -> list[list[int]]:
    if z_max < z_min:
        return []
    lo = math.isqrt(scaled_n // (z_max + 1)) + 1
    hi = factor_hi if z_min == 0 else math.isqrt(scaled_n // z_min)
    lo = max(lo, factor_lo)
    hi = min(hi, factor_hi)
    if lo > hi:
        return []
    return [[lo, hi]]


def mismatch_record(row: dict[str, Any], recomputed: dict[str, Any]) -> dict[str, Any] | None:
    checks = {
        "intervals": row["intervals"] == recomputed["intervals"],
        "total_interval_width": row["total_interval_width"] == recomputed["total_interval_width"],
        "contains_expected_factor": row["contains_expected_factor"] == recomputed["contains_expected_factor"],
    }
    if all(checks.values()):
        return None
    return {
        "bit_size": row["bit_size"],
        "sample_id": row["sample_id"],
        "precision_bits": row["precision_bits"],
        "precision_kind": row["precision_kind"],
        "row_type": row["row_type"],
        "known_bits": row["known_bits"],
        "known_fraction": row["known_fraction"],
        "leak_min": row["leak_min"],
        "leak_max": row["leak_max"],
        "checks": checks,
        "recorded": {
            "intervals": row["intervals"],
            "total_interval_width": row["total_interval_width"],
            "contains_expected_factor": row["contains_expected_factor"],
        },
        "recomputed": recomputed,
    }


def build_replay(input_path: Path) -> dict[str, Any]:
    source = json.loads(input_path.read_text(encoding="utf-8"))
    rows = [row for row in source["rows"] if row["leak_model"] == LEAK_MODEL]
    mismatches: list[dict[str, Any]] = []
    zero_lower_rows = 0

    for row in rows:
        prime_bits = row["prime_bit_length"]
        precision_bits = row["precision_bits"]
        scaled_n = (1 << precision_bits) * row["N"]
        factor_lo = 1 << (prime_bits - 1)
        factor_hi = math.isqrt(row["N"])
        if row["leak_min"] == 0:
            zero_lower_rows += 1
        intervals = quotient_factor_interval(
            scaled_n=scaled_n,
            z_min=row["leak_min"],
            z_max=row["leak_max"],
            factor_lo=factor_lo,
            factor_hi=factor_hi,
        )
        recomputed = {
            "intervals": intervals,
            "total_interval_width": interval_size(intervals),
            "contains_expected_factor": any(lo <= row["p"] <= hi for lo, hi in intervals),
        }
        mismatch = mismatch_record(row, recomputed)
        if mismatch is not None:
            mismatches.append(mismatch)

    row_type_counts: dict[str, int] = {}
    precision_counts: dict[str, int] = {}
    bit_size_counts: dict[str, int] = {}
    for row in rows:
        row_type_counts[row["row_type"]] = row_type_counts.get(row["row_type"], 0) + 1
        precision_counts[str(row["precision_bits"])] = precision_counts.get(str(row["precision_bits"]), 0) + 1
        bit_size_counts[str(row["bit_size"])] = bit_size_counts.get(str(row["bit_size"]), 0) + 1

    return {
        "problem_id": "problem_29",
        "work_order_id": "P029-W02-quotient-square-interval-exactness",
        "source_catalogue": str(input_path),
        "source_catalogue_sha256": sha256_file(input_path),
        "leak_model": LEAK_MODEL,
        "formula": {
            "A": "(1 << precision_bits) * N",
            "positive_z_min": "isqrt(A // (z_max + 1)) + 1 <= p <= isqrt(A // z_min)",
            "zero_z_min": "isqrt(A // (z_max + 1)) + 1 <= p <= declared_factor_hi",
            "factor_range": "[2^(prime_bit_length-1), isqrt(N)]",
        },
        "row_count": len(rows),
        "row_type_counts": row_type_counts,
        "precision_bits_counts": precision_counts,
        "bit_size_counts": bit_size_counts,
        "zero_lower_rows": zero_lower_rows,
        "mismatch_count": len(mismatches),
        "first_mismatch": mismatches[0] if mismatches else None,
        "checked_fields": ["intervals", "total_interval_width", "contains_expected_factor"],
        "claim_boundary": (
            "Replay covers only explicit quotient_floor_2U_times_q_over_p side "
            "information from the P019 generated catalogue; it is not an "
            "ordinary-RSA leakage or factoring speed-up claim."
        ),
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=P019_JSON)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--write-json", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    replay = build_replay(args.input)
    if args.write_json:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(replay, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print(f"wrote {args.output}")
    print(f"rows: {replay['row_count']}")
    print(f"exact-leak rows: {replay['row_type_counts'].get('exact_leak', 0)}")
    print(f"high-bit-truncated rows: {replay['row_type_counts'].get('high_bits_truncated_leak', 0)}")
    print(f"zero-lower rows: {replay['zero_lower_rows']}")
    print(f"mismatches: {replay['mismatch_count']}")
    if replay["first_mismatch"] is not None:
        print(json.dumps(replay["first_mismatch"], indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
