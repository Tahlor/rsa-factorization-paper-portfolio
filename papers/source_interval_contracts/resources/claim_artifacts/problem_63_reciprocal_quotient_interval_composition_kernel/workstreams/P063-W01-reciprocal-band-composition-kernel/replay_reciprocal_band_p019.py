#!/usr/bin/env python3
"""Replay P019 reciprocal rows through the P063 band/range convention."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any


WORKSTREAM = Path(__file__).resolve().parent
PROBLEM = WORKSTREAM.parents[1]
REPO = WORKSTREAM.parents[2]
P019_WORKSTREAM = (
    REPO
    / "problem_19_reciprocal_quotient_leakage_barrier"
    / "workstreams"
    / "P019-W01-reciprocal-quotient-leakage-catalogue"
)
P029_WORKSTREAM = (
    REPO
    / "problem_29_reciprocal_quotient_interval_exactness_theorem"
    / "workstreams"
    / "P029-W01-reciprocal-floor-interval-exactness"
)
P019_JSON = P019_WORKSTREAM / "reciprocal_quotient_catalogue.json"
P029_JSON = P029_WORKSTREAM / "reciprocal_floor_p019_replay.json"
DEFAULT_OUTPUT = WORKSTREAM / "reciprocal_band_p019_replay.json"
LEAK_MODEL = "reciprocal_floor_2T_over_p"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def interval_size(intervals: list[list[int]]) -> int:
    return sum(hi - lo + 1 for lo, hi in intervals)


def reciprocal_band_interval(
    scale: int,
    y_min: int,
    y_max: int,
    factor_lo: int,
    factor_hi: int,
) -> list[list[int]]:
    if y_max < y_min:
        return []
    reciprocal_lo = scale // (y_max + 1) + 1
    reciprocal_hi = factor_hi if y_min == 0 else scale // y_min
    lo = max(reciprocal_lo, factor_lo)
    hi = min(reciprocal_hi, factor_hi)
    if lo > hi:
        return []
    return [[lo, hi]]


def count_by(rows: list[dict[str, Any]], key: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for row in rows:
        value = str(row[key])
        counts[value] = counts.get(value, 0) + 1
    return dict(sorted(counts.items(), key=lambda item: item[0]))


def mismatch_record(row: dict[str, Any], recomputed: dict[str, Any]) -> dict[str, Any] | None:
    checks = {
        "intervals": row["intervals"] == recomputed["intervals"],
        "total_interval_width": row["total_interval_width"] == recomputed["total_interval_width"],
        "contains_expected_factor": row["contains_expected_factor"] == recomputed["contains_expected_factor"],
    }
    if all(checks.values()):
        return None
    return {
        "sample_id": row["sample_id"],
        "bit_size": row["bit_size"],
        "prime_bit_length": row["prime_bit_length"],
        "precision_bits": row["precision_bits"],
        "row_type": row["row_type"],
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


def build_replay(input_path: Path, p029_path: Path) -> dict[str, Any]:
    source = json.loads(input_path.read_text(encoding="utf-8"))
    p029 = json.loads(p029_path.read_text(encoding="utf-8"))
    rows = [row for row in source["rows"] if row["leak_model"] == LEAK_MODEL]
    mismatches: list[dict[str, Any]] = []
    zero_lower_rows = 0

    for row in rows:
        prime_bits = row["prime_bit_length"]
        precision_bits = row["precision_bits"]
        scale = 1 << (prime_bits + precision_bits)
        factor_lo = 1 << (prime_bits - 1)
        factor_hi = (1 << prime_bits) - 1
        if row["leak_min"] == 0:
            zero_lower_rows += 1
        intervals = reciprocal_band_interval(
            scale=scale,
            y_min=row["leak_min"],
            y_max=row["leak_max"],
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

    row_type_counts = count_by(rows, "row_type")
    p029_summary_match = {
        "row_count": len(rows) == p029.get("row_count"),
        "exact_leak_count": row_type_counts.get("exact_leak", 0)
        == p029.get("row_type_counts", {}).get("exact_leak"),
        "high_bit_truncated_count": row_type_counts.get("high_bits_truncated_leak", 0)
        == p029.get("row_type_counts", {}).get("high_bits_truncated_leak"),
        "zero_lower_rows": zero_lower_rows == p029.get("zero_lower_rows"),
        "mismatch_count": len(mismatches) == p029.get("mismatch_count"),
    }

    return {
        "problem_id": "problem_63",
        "work_order_id": "P063-W01-reciprocal-band-composition-kernel",
        "leak_model": LEAK_MODEL,
        "selection_rule": "all P019 rows with leak_model == reciprocal_floor_2T_over_p",
        "row_count": len(rows),
        "exact_leak_count": row_type_counts.get("exact_leak", 0),
        "high_bit_truncated_count": row_type_counts.get("high_bits_truncated_leak", 0),
        "zero_lower_rows": zero_lower_rows,
        "mismatch_count": len(mismatches),
        "first_mismatch": mismatches[0] if mismatches else None,
        "checked_fields": [
            "intervals",
            "total_interval_width",
            "contains_expected_factor",
        ],
        "formula": {
            "scale": "S = 2^(prime_bit_length + precision_bits)",
            "declared_factor_range": "[2^(prime_bit_length-1), 2^prime_bit_length - 1]",
            "positive_y_min": "max(S // (y_max + 1) + 1, factor_lo) <= p <= min(S // y_min, factor_hi)",
            "zero_y_min": "max(S // (y_max + 1) + 1, factor_lo) <= p <= factor_hi",
        },
        "row_type_counts": row_type_counts,
        "precision_bits_counts": count_by(rows, "precision_bits"),
        "bit_size_counts": count_by(rows, "bit_size"),
        "p029_summary_match": p029_summary_match,
        "source_digests": {
            "p019_catalogue": {
                "path": str(input_path),
                "sha256": sha256_file(input_path),
            },
            "p019_result": {
                "path": str(P019_WORKSTREAM / "RESULT.md"),
                "sha256": sha256_file(P019_WORKSTREAM / "RESULT.md"),
            },
            "p029_replay_json": {
                "path": str(p029_path),
                "sha256": sha256_file(p029_path),
            },
            "p029_lean": {
                "path": str(P029_WORKSTREAM / "reciprocal_floor_interval_exactness.lean"),
                "sha256": sha256_file(P029_WORKSTREAM / "reciprocal_floor_interval_exactness.lean"),
            },
            "p029_result": {
                "path": str(P029_WORKSTREAM / "RESULT.md"),
                "sha256": sha256_file(P029_WORKSTREAM / "RESULT.md"),
            },
        },
        "command_lines": [
            "lean problem_63_reciprocal_quotient_interval_composition_kernel/workstreams/P063-W01-reciprocal-band-composition-kernel/reciprocal_band_composition_kernel.lean",
            "python3 problem_63_reciprocal_quotient_interval_composition_kernel/workstreams/P063-W01-reciprocal-band-composition-kernel/replay_reciprocal_band_p019.py --write-json",
            "python3 -m json.tool problem_63_reciprocal_quotient_interval_composition_kernel/workstreams/P063-W01-reciprocal-band-composition-kernel/reciprocal_band_p019_replay.json >/dev/null",
        ],
        "bounded_claim": (
            "For the explicit P019 reciprocal_floor_2T_over_p fixture rows, the "
            "P063 band/range interval recomputation matches the recorded interval "
            "endpoints, widths, and expected-factor containment. This is not a "
            "public-RSA leakage, speed-up, or practical factoring claim."
        ),
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=P019_JSON)
    parser.add_argument("--p029-replay", type=Path, default=P029_JSON)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--write-json", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    replay = build_replay(args.input, args.p029_replay)
    if args.write_json:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(replay, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print(f"wrote {args.output}")
    print(f"rows: {replay['row_count']}")
    print(f"exact-leak rows: {replay['exact_leak_count']}")
    print(f"high-bit-truncated rows: {replay['high_bit_truncated_count']}")
    print(f"zero-lower rows: {replay['zero_lower_rows']}")
    print(f"mismatches: {replay['mismatch_count']}")
    if replay["first_mismatch"] is not None:
        print(json.dumps(replay["first_mismatch"], indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
