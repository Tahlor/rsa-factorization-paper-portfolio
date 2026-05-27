#!/usr/bin/env python3
"""Replay P019 quotient rows through the P063 witness/range convention."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
from typing import Any


WORKSTREAM = Path(__file__).resolve().parent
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
    / "P029-W02-quotient-square-interval-exactness"
)
P031_WORKSTREAM = (
    REPO
    / "problem_31_quotient_square_root_endpoint_kernel"
    / "workstreams"
    / "P031-W01-sqrt-free-endpoint-kernel"
)
P019_JSON = P019_WORKSTREAM / "reciprocal_quotient_catalogue.json"
P029_JSON = P029_WORKSTREAM / "quotient_square_p019_replay.json"
DEFAULT_OUTPUT = WORKSTREAM / "quotient_band_p019_replay.json"
LEAK_MODEL = "quotient_floor_2U_times_q_over_p"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def interval_size(intervals: list[list[int]]) -> int:
    return sum(hi - lo + 1 for lo, hi in intervals)


def count_by(rows: list[dict[str, Any]], key: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for row in rows:
        value = str(row[key])
        counts[value] = counts.get(value, 0) + 1
    return dict(sorted(counts.items(), key=lambda item: item[0]))


def rootspec_holds(root: int, n: int) -> bool:
    return root * root <= n < (root + 1) * (root + 1)


def quotient_witness_interval(
    A: int,
    z_min: int,
    z_max: int,
    factor_lo: int,
    factor_hi: int,
) -> dict[str, Any]:
    if z_max < z_min:
        return {
            "intervals": [],
            "L": None,
            "H": None,
            "rlo": None,
            "rhi": None,
            "rootspec_checks": {"lower": False, "upper": None},
        }

    L = A // (z_max + 1) + 1
    rlo = math.isqrt(L - 1)
    lower_ok = rootspec_holds(rlo, L - 1)
    lower_endpoint = rlo + 1

    if z_min == 0:
        H = None
        rhi = None
        upper_ok = None
        upper_endpoint = factor_hi
    else:
        H = A // z_min
        rhi = math.isqrt(H)
        upper_ok = rootspec_holds(rhi, H)
        upper_endpoint = rhi

    lo = max(lower_endpoint, factor_lo)
    hi = min(upper_endpoint, factor_hi)
    intervals = [] if lo > hi else [[lo, hi]]
    return {
        "intervals": intervals,
        "L": L,
        "H": H,
        "rlo": rlo,
        "rhi": rhi,
        "rootspec_checks": {"lower": lower_ok, "upper": upper_ok},
    }


def mismatch_record(row: dict[str, Any], recomputed: dict[str, Any]) -> dict[str, Any] | None:
    checks = {
        "intervals": row["intervals"] == recomputed["intervals"],
        "total_interval_width": row["total_interval_width"] == recomputed["total_interval_width"],
        "contains_expected_factor": row["contains_expected_factor"] == recomputed["contains_expected_factor"],
        "root_witnesses": recomputed["root_witness_valid"],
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
        "recomputed": {
            "intervals": recomputed["intervals"],
            "total_interval_width": recomputed["total_interval_width"],
            "contains_expected_factor": recomputed["contains_expected_factor"],
            "L": recomputed["L"],
            "H": recomputed["H"],
            "rlo": recomputed["rlo"],
            "rhi": recomputed["rhi"],
            "rootspec_checks": recomputed["rootspec_checks"],
        },
    }


def build_replay(input_path: Path, p029_path: Path) -> dict[str, Any]:
    source = json.loads(input_path.read_text(encoding="utf-8"))
    p029 = json.loads(p029_path.read_text(encoding="utf-8"))
    rows = [row for row in source["rows"] if row["leak_model"] == LEAK_MODEL]
    mismatches: list[dict[str, Any]] = []
    zero_lower_rows = 0
    lower_rootspec_validation_count = 0
    upper_rootspec_validation_count = 0
    root_witness_validation_failures: list[dict[str, Any]] = []

    for row in rows:
        prime_bits = row["prime_bit_length"]
        A = (1 << row["precision_bits"]) * row["N"]
        factor_lo = 1 << (prime_bits - 1)
        factor_hi = math.isqrt(row["N"])
        if row["leak_min"] == 0:
            zero_lower_rows += 1
        witness = quotient_witness_interval(
            A=A,
            z_min=row["leak_min"],
            z_max=row["leak_max"],
            factor_lo=factor_lo,
            factor_hi=factor_hi,
        )
        lower_ok = witness["rootspec_checks"]["lower"]
        upper_ok = witness["rootspec_checks"]["upper"]
        if lower_ok:
            lower_rootspec_validation_count += 1
        if upper_ok is True:
            upper_rootspec_validation_count += 1
        root_witness_valid = lower_ok and (upper_ok is not False)
        if not root_witness_valid:
            root_witness_validation_failures.append(
                {
                    "sample_id": row["sample_id"],
                    "bit_size": row["bit_size"],
                    "precision_bits": row["precision_bits"],
                    "leak_min": row["leak_min"],
                    "leak_max": row["leak_max"],
                    "L": witness["L"],
                    "H": witness["H"],
                    "rlo": witness["rlo"],
                    "rhi": witness["rhi"],
                    "rootspec_checks": witness["rootspec_checks"],
                }
            )

        recomputed = {
            "intervals": witness["intervals"],
            "total_interval_width": interval_size(witness["intervals"]),
            "contains_expected_factor": any(lo <= row["p"] <= hi for lo, hi in witness["intervals"]),
            "root_witness_valid": root_witness_valid,
            "L": witness["L"],
            "H": witness["H"],
            "rlo": witness["rlo"],
            "rhi": witness["rhi"],
            "rootspec_checks": witness["rootspec_checks"],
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
        "work_order_id": "P063-W02-quotient-band-witness-composition-kernel",
        "leak_model": LEAK_MODEL,
        "selection_rule": "all P019 rows with leak_model == quotient_floor_2U_times_q_over_p",
        "row_count": len(rows),
        "exact_leak_count": row_type_counts.get("exact_leak", 0),
        "high_bit_truncated_count": row_type_counts.get("high_bits_truncated_leak", 0),
        "zero_z_min_count": zero_lower_rows,
        "mismatch_count": len(mismatches),
        "first_mismatch": mismatches[0] if mismatches else None,
        "root_witness_validation_count": {
            "lower_rlo": lower_rootspec_validation_count,
            "upper_rhi": upper_rootspec_validation_count,
            "total_emitted_witnesses": lower_rootspec_validation_count + upper_rootspec_validation_count,
        },
        "root_witness_validation_failure_count": len(root_witness_validation_failures),
        "first_root_witness_validation_failure": (
            root_witness_validation_failures[0] if root_witness_validation_failures else None
        ),
        "checked_fields": [
            "intervals",
            "total_interval_width",
            "contains_expected_factor",
            "RootSpec rlo (L - 1)",
            "RootSpec rhi H for positive z_min rows",
        ],
        "formula": {
            "A": "(1 << precision_bits) * N",
            "L": "A // (z_max + 1) + 1",
            "positive_H": "A // z_min",
            "rlo": "math.isqrt(L - 1)",
            "positive_rhi": "math.isqrt(H)",
            "declared_factor_range": "[2^(prime_bit_length-1), isqrt(N)]",
            "positive_z_min": "max(rlo + 1, factor_lo) <= p <= min(rhi, factor_hi)",
            "zero_z_min": "max(rlo + 1, factor_lo) <= p <= factor_hi",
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
                "path": str(P029_WORKSTREAM / "quotient_square_interval_exactness.lean"),
                "sha256": sha256_file(P029_WORKSTREAM / "quotient_square_interval_exactness.lean"),
            },
            "p029_result": {
                "path": str(P029_WORKSTREAM / "RESULT.md"),
                "sha256": sha256_file(P029_WORKSTREAM / "RESULT.md"),
            },
            "p031_lean": {
                "path": str(P031_WORKSTREAM / "sqrt_free_endpoint_kernel.lean"),
                "sha256": sha256_file(P031_WORKSTREAM / "sqrt_free_endpoint_kernel.lean"),
            },
            "p031_result": {
                "path": str(P031_WORKSTREAM / "RESULT.md"),
                "sha256": sha256_file(P031_WORKSTREAM / "RESULT.md"),
            },
        },
        "command_lines": [
            "lean problem_63_reciprocal_quotient_interval_composition_kernel/workstreams/P063-W02-quotient-band-witness-composition-kernel/quotient_band_witness_composition_kernel.lean",
            "python3 problem_63_reciprocal_quotient_interval_composition_kernel/workstreams/P063-W02-quotient-band-witness-composition-kernel/replay_quotient_band_p019.py --write-json",
            "python3 -m json.tool problem_63_reciprocal_quotient_interval_composition_kernel/workstreams/P063-W02-quotient-band-witness-composition-kernel/quotient_band_p019_replay.json >/dev/null",
        ],
        "bounded_claim": (
            "For the explicit P019 quotient_floor_2U_times_q_over_p fixture rows, "
            "the P063 witness/range interval recomputation matches the recorded "
            "interval endpoints, widths, and expected-factor containment, and all "
            "emitted local root witnesses satisfy the RootSpec inequalities. This "
            "is not a public-RSA leakage, speed-up, or practical factoring claim."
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
    print(f"zero-z_min rows: {replay['zero_z_min_count']}")
    print(f"mismatches: {replay['mismatch_count']}")
    print(f"root witness validation failures: {replay['root_witness_validation_failure_count']}")
    if replay["first_mismatch"] is not None:
        print(json.dumps(replay["first_mismatch"], indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
