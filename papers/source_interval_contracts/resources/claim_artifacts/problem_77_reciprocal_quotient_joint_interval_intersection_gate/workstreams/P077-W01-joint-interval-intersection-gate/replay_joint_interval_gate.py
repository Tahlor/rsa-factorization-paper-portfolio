#!/usr/bin/env python3
"""Replay P019 reciprocal/quotient row pairs through a joint interval gate."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
from statistics import median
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
P063_RECIPROCAL_WORKSTREAM = (
    REPO
    / "problem_63_reciprocal_quotient_interval_composition_kernel"
    / "workstreams"
    / "P063-W01-reciprocal-band-composition-kernel"
)
P063_QUOTIENT_WORKSTREAM = (
    REPO
    / "problem_63_reciprocal_quotient_interval_composition_kernel"
    / "workstreams"
    / "P063-W02-quotient-band-witness-composition-kernel"
)

P019_JSON = P019_WORKSTREAM / "reciprocal_quotient_catalogue.json"
DEFAULT_OUTPUT = WORKSTREAM / "joint_interval_gate_report.json"
RECIPROCAL_MODEL = "reciprocal_floor_2T_over_p"
QUOTIENT_MODEL = "quotient_floor_2U_times_q_over_p"
PAIR_KEY_FIELDS = [
    "sample_id",
    "N",
    "p",
    "q",
    "prime_bit_length",
    "precision_bits",
    "row_type",
    "known_fraction",
    "known_bits",
    "truncation_side",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def interval_size(intervals: list[list[int]]) -> int:
    return sum(hi - lo + 1 for lo, hi in intervals)


def reciprocal_interval(row: dict[str, Any]) -> list[list[int]]:
    prime_bits = row["prime_bit_length"]
    precision_bits = row["precision_bits"]
    scale = 1 << (prime_bits + precision_bits)
    factor_lo = 1 << (prime_bits - 1)
    factor_hi = (1 << prime_bits) - 1
    y_min = row["leak_min"]
    y_max = row["leak_max"]
    if y_max < y_min:
        return []
    lo = max(scale // (y_max + 1) + 1, factor_lo)
    hi = factor_hi if y_min == 0 else min(scale // y_min, factor_hi)
    return [] if lo > hi else [[lo, hi]]


def quotient_interval(row: dict[str, Any]) -> dict[str, Any]:
    prime_bits = row["prime_bit_length"]
    precision_bits = row["precision_bits"]
    z_min = row["leak_min"]
    z_max = row["leak_max"]
    if z_max < z_min:
        return {"intervals": [], "L": None, "rlo": None, "rhi": None, "H": None}

    A = (1 << precision_bits) * row["N"]
    L = A // (z_max + 1) + 1
    rlo = math.isqrt(L - 1)
    factor_lo = 1 << (prime_bits - 1)
    factor_hi = math.isqrt(row["N"])
    if z_min == 0:
        H = None
        rhi = None
        hi = factor_hi
    else:
        H = A // z_min
        rhi = math.isqrt(H)
        hi = min(rhi, factor_hi)
    lo = max(rlo + 1, factor_lo)
    return {
        "intervals": [] if lo > hi else [[lo, hi]],
        "L": L,
        "rlo": rlo,
        "rhi": rhi,
        "H": H,
    }


def contains(intervals: list[list[int]], value: int) -> bool:
    return any(lo <= value <= hi for lo, hi in intervals)


def intersect_one(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    intersections: list[list[int]] = []
    for alo, ahi in a:
        for blo, bhi in b:
            lo = max(alo, blo)
            hi = min(ahi, bhi)
            if lo <= hi:
                intersections.append([lo, hi])
    return intersections


def pair_key(row: dict[str, Any]) -> tuple[Any, ...]:
    return tuple(row[field] for field in PAIR_KEY_FIELDS)


def count_by(records: list[dict[str, Any]], field: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for record in records:
        value = str(record[field])
        counts[value] = counts.get(value, 0) + 1
    return dict(sorted(counts.items(), key=lambda item: item[0]))


def ratio(numerator: int, denominator: int) -> dict[str, Any]:
    return {
        "numerator": numerator,
        "denominator": denominator,
        "float": None if denominator == 0 else numerator / denominator,
    }


def summarize_ints(values: list[int]) -> dict[str, Any]:
    if not values:
        return {"count": 0}
    ordered = sorted(values)
    return {
        "count": len(values),
        "min": ordered[0],
        "median": median(ordered),
        "max": ordered[-1],
        "sum": sum(ordered),
    }


def summarize_ratios(pairs: list[tuple[int, int]]) -> dict[str, Any]:
    floats = [num / den for num, den in pairs if den != 0]
    if not floats:
        return {"count": 0}
    ordered = sorted(floats)
    return {
        "count": len(ordered),
        "min": ordered[0],
        "median": median(ordered),
        "max": ordered[-1],
    }


def baseline_width(row: dict[str, Any]) -> int:
    direct = row.get("direct_interval_enumeration", {})
    candidates = [row["total_interval_width"]]
    if "candidate_space_size" in direct:
        candidates.append(direct["candidate_space_size"])
    return min(candidates)


def mismatch_record(
    row: dict[str, Any],
    recomputed_intervals: list[list[int]],
    source_name: str,
) -> dict[str, Any] | None:
    recomputed = {
        "intervals": recomputed_intervals,
        "total_interval_width": interval_size(recomputed_intervals),
        "contains_expected_factor": contains(recomputed_intervals, row["p"]),
    }
    checks = {
        "intervals": row["intervals"] == recomputed["intervals"],
        "total_interval_width": row["total_interval_width"] == recomputed["total_interval_width"],
        "contains_expected_factor": row["contains_expected_factor"]
        == recomputed["contains_expected_factor"],
    }
    if all(checks.values()):
        return None
    return {
        "source": source_name,
        "key": {field: row[field] for field in PAIR_KEY_FIELDS},
        "checks": checks,
        "recorded": {
            "intervals": row["intervals"],
            "total_interval_width": row["total_interval_width"],
            "contains_expected_factor": row["contains_expected_factor"],
        },
        "recomputed": recomputed,
    }


def build_report(input_path: Path) -> dict[str, Any]:
    source = json.loads(input_path.read_text(encoding="utf-8"))
    reciprocal_rows = [row for row in source["rows"] if row["leak_model"] == RECIPROCAL_MODEL]
    quotient_rows = [row for row in source["rows"] if row["leak_model"] == QUOTIENT_MODEL]
    reciprocal_by_key = {pair_key(row): row for row in reciprocal_rows}
    quotient_by_key = {pair_key(row): row for row in quotient_rows}
    duplicate_key_count = (len(reciprocal_rows) - len(reciprocal_by_key)) + (
        len(quotient_rows) - len(quotient_by_key)
    )
    shared_keys = sorted(set(reciprocal_by_key) & set(quotient_by_key))

    source_mismatches: list[dict[str, Any]] = []
    pair_records: list[dict[str, Any]] = []
    for key in shared_keys:
        reciprocal = reciprocal_by_key[key]
        quotient = quotient_by_key[key]
        reciprocal_intervals = reciprocal_interval(reciprocal)
        quotient_witness = quotient_interval(quotient)
        quotient_intervals = quotient_witness["intervals"]
        for mismatch in [
            mismatch_record(reciprocal, reciprocal_intervals, "reciprocal"),
            mismatch_record(quotient, quotient_intervals, "quotient"),
        ]:
            if mismatch is not None:
                source_mismatches.append(mismatch)

        joint_intervals = intersect_one(reciprocal_intervals, quotient_intervals)
        reciprocal_width = interval_size(reciprocal_intervals)
        quotient_width = interval_size(quotient_intervals)
        joint_width = interval_size(joint_intervals)
        best_source_direct_width = min(baseline_width(reciprocal), baseline_width(quotient))
        pair_records.append(
            {
                "key": {field: reciprocal[field] for field in PAIR_KEY_FIELDS},
                "bit_size": reciprocal["bit_size"],
                "prime_bit_length": reciprocal["prime_bit_length"],
                "precision_bits": reciprocal["precision_bits"],
                "row_type": reciprocal["row_type"],
                "known_fraction": reciprocal["known_fraction"],
                "known_bits": reciprocal["known_bits"],
                "truncation_side": reciprocal["truncation_side"],
                "reciprocal": {
                    "leak_min": reciprocal["leak_min"],
                    "leak_max": reciprocal["leak_max"],
                    "intervals": reciprocal_intervals,
                    "width": reciprocal_width,
                    "contains_p": contains(reciprocal_intervals, reciprocal["p"]),
                    "recorded_width": reciprocal["total_interval_width"],
                },
                "quotient": {
                    "leak_min": quotient["leak_min"],
                    "leak_max": quotient["leak_max"],
                    "intervals": quotient_intervals,
                    "width": quotient_width,
                    "contains_p": contains(quotient_intervals, quotient["p"]),
                    "recorded_width": quotient["total_interval_width"],
                    "witness": quotient_witness,
                },
                "joint": {
                    "intervals": joint_intervals,
                    "width": joint_width,
                    "contains_p": contains(joint_intervals, reciprocal["p"]),
                    "width_ratio_vs_reciprocal": ratio(joint_width, reciprocal_width),
                    "width_ratio_vs_quotient": ratio(joint_width, quotient_width),
                    "best_single_source_direct_width": best_source_direct_width,
                    "width_ratio_vs_best_single_source_direct": ratio(
                        joint_width, best_source_direct_width
                    ),
                },
            }
        )

    source_consistent_pairs = len(pair_records) if not source_mismatches else 0
    joint_widths = [record["joint"]["width"] for record in pair_records]
    by_bit_size = count_by(pair_records, "bit_size")
    by_precision_bits = count_by(pair_records, "precision_bits")
    by_row_type = count_by(pair_records, "row_type")
    by_truncation_side = count_by(pair_records, "truncation_side")
    nonempty_joint_count = sum(1 for record in pair_records if record["joint"]["width"] > 0)
    joint_contains_p_count = sum(1 for record in pair_records if record["joint"]["contains_p"])

    return {
        "problem_id": "problem_77",
        "work_order_id": "P077-W01-joint-interval-intersection-gate",
        "selection_rule": (
            "pair P019 reciprocal_floor_2T_over_p and "
            "quotient_floor_2U_times_q_over_p rows matching all declared key fields"
        ),
        "pair_key_fields": PAIR_KEY_FIELDS,
        "input_row_counts": {
            "reciprocal_rows": len(reciprocal_rows),
            "quotient_rows": len(quotient_rows),
            "shared_pair_keys": len(shared_keys),
            "duplicate_key_count": duplicate_key_count,
            "unpaired_reciprocal_rows": len(set(reciprocal_by_key) - set(quotient_by_key)),
            "unpaired_quotient_rows": len(set(quotient_by_key) - set(reciprocal_by_key)),
        },
        "source_consistency": {
            "checked_fields": [
                "intervals",
                "total_interval_width",
                "contains_expected_factor",
            ],
            "mismatch_count": len(source_mismatches),
            "first_mismatch": source_mismatches[0] if source_mismatches else None,
            "source_consistent_pair_count": source_consistent_pairs,
            "successful_replay_claim_promoted": len(source_mismatches) == 0
            and len(pair_records) >= 120,
        },
        "paired_row_counts": {
            "by_bit_size": by_bit_size,
            "by_precision_bits": by_precision_bits,
            "by_row_type": by_row_type,
            "by_truncation_side": by_truncation_side,
        },
        "joint_summary": {
            "pair_count": len(pair_records),
            "nonempty_joint_count": nonempty_joint_count,
            "empty_joint_count": len(pair_records) - nonempty_joint_count,
            "true_factor_containment_count": joint_contains_p_count,
            "true_factor_containment_failures": len(pair_records) - joint_contains_p_count,
            "joint_width": summarize_ints(joint_widths),
            "width_ratio_vs_reciprocal": summarize_ratios(
                [
                    (record["joint"]["width"], record["reciprocal"]["width"])
                    for record in pair_records
                ]
            ),
            "width_ratio_vs_quotient": summarize_ratios(
                [
                    (record["joint"]["width"], record["quotient"]["width"])
                    for record in pair_records
                ]
            ),
            "width_ratio_vs_best_single_source_direct": summarize_ratios(
                [
                    (
                        record["joint"]["width"],
                        record["joint"]["best_single_source_direct_width"],
                    )
                    for record in pair_records
                ]
            ),
            "strictly_tighter_than_both_single_sources_count": sum(
                1
                for record in pair_records
                if record["joint"]["width"] < record["reciprocal"]["width"]
                and record["joint"]["width"] < record["quotient"]["width"]
            ),
            "equal_to_best_single_source_direct_count": sum(
                1
                for record in pair_records
                if record["joint"]["width"]
                == record["joint"]["best_single_source_direct_width"]
            ),
        },
        "sample_pair_records": pair_records[:10],
        "all_pair_records": pair_records,
        "formula": {
            "reciprocal": {
                "S": "2^(prime_bit_length + precision_bits)",
                "factor_lo": "2^(prime_bit_length-1)",
                "factor_hi": "2^prime_bit_length - 1",
                "lo": "max(S // (y_max + 1) + 1, factor_lo)",
                "positive_y_min_hi": "min(S // y_min, factor_hi)",
                "zero_y_min_hi": "factor_hi",
            },
            "quotient": {
                "A": "(1 << precision_bits) * N",
                "L": "A // (z_max + 1) + 1",
                "rlo": "isqrt(L - 1)",
                "factor_lo": "2^(prime_bit_length-1)",
                "factor_hi": "isqrt(N)",
                "lo": "max(rlo + 1, factor_lo)",
                "positive_z_min_hi": "min(isqrt(A // z_min), factor_hi)",
                "zero_z_min_hi": "factor_hi",
            },
            "joint": "exact integer intersection of recomputed reciprocal and quotient intervals",
        },
        "source_digests": {
            "p019_catalogue": {"path": str(input_path), "sha256": sha256_file(input_path)},
            "p019_result": {
                "path": str(P019_WORKSTREAM / "RESULT.md"),
                "sha256": sha256_file(P019_WORKSTREAM / "RESULT.md"),
            },
            "p063_reciprocal_script": {
                "path": str(P063_RECIPROCAL_WORKSTREAM / "replay_reciprocal_band_p019.py"),
                "sha256": sha256_file(P063_RECIPROCAL_WORKSTREAM / "replay_reciprocal_band_p019.py"),
            },
            "p063_reciprocal_lean": {
                "path": str(P063_RECIPROCAL_WORKSTREAM / "reciprocal_band_composition_kernel.lean"),
                "sha256": sha256_file(
                    P063_RECIPROCAL_WORKSTREAM / "reciprocal_band_composition_kernel.lean"
                ),
            },
            "p063_quotient_script": {
                "path": str(P063_QUOTIENT_WORKSTREAM / "replay_quotient_band_p019.py"),
                "sha256": sha256_file(P063_QUOTIENT_WORKSTREAM / "replay_quotient_band_p019.py"),
            },
            "p063_quotient_lean": {
                "path": str(
                    P063_QUOTIENT_WORKSTREAM / "quotient_band_witness_composition_kernel.lean"
                ),
                "sha256": sha256_file(
                    P063_QUOTIENT_WORKSTREAM / "quotient_band_witness_composition_kernel.lean"
                ),
            },
        },
        "command_lines": [
            "python3 problem_77_reciprocal_quotient_joint_interval_intersection_gate/workstreams/P077-W01-joint-interval-intersection-gate/replay_joint_interval_gate.py --write-json",
            "lean problem_77_reciprocal_quotient_joint_interval_intersection_gate/workstreams/P077-W01-joint-interval-intersection-gate/joint_interval_intersection.lean",
            "rg -n \"s[o]rry|adm[i]t|ax[i]om|uns[a]fe\" problem_77_reciprocal_quotient_joint_interval_intersection_gate/workstreams/P077-W01-joint-interval-intersection-gate",
            "python3 -m json.tool problem_77_reciprocal_quotient_joint_interval_intersection_gate/workstreams/P077-W01-joint-interval-intersection-gate/joint_interval_gate_report.json >/dev/null",
            "python3 -m json.tool problem_77_reciprocal_quotient_joint_interval_intersection_gate/artifacts/manifest.json >/dev/null",
        ],
        "bounded_claim": (
            "For the named P019 toy fixtures with explicit reciprocal and quotient "
            "leak bands, the P077 replay pairs matching rows, recomputes both "
            "P063 single-source p-intervals, and reports the exact integer "
            "intersection. This does not claim public-N-only leakage, practical "
            "RSA factorization, or asymptotic speed-up."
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
    report = build_report(args.input)
    if args.write_json:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print(f"wrote {args.output}")
    print(f"paired rows: {report['joint_summary']['pair_count']}")
    print(f"source-consistent pairs: {report['source_consistency']['source_consistent_pair_count']}")
    print(f"source mismatches: {report['source_consistency']['mismatch_count']}")
    print(f"joint true-factor containment failures: {report['joint_summary']['true_factor_containment_failures']}")
    print(f"joint width min/median/max: {report['joint_summary']['joint_width']['min']}/"
          f"{report['joint_summary']['joint_width']['median']}/"
          f"{report['joint_summary']['joint_width']['max']}")


if __name__ == "__main__":
    main()
