#!/usr/bin/env python3
"""Replay the P058/P064 congruence candidate counts for the P080 W01 slice."""

from __future__ import annotations

import argparse
import hashlib
import json
import statistics
from pathlib import Path
from typing import Any, Dict, Iterable, List, Sequence


REPO_ROOT = Path(__file__).resolve().parents[3]
WORKSTREAM_DIR = Path(__file__).resolve().parent
P058_RESULTS = REPO_ROOT / (
    "problem_58_discriminant_sum_residue_transfer_gate/workstreams/"
    "P058-W01-sum-residue-discriminant-transfer-catalogue/"
    "sum_residue_discriminant_transfer_catalogue_results.json"
)
P064_REPORT = REPO_ROOT / (
    "problem_64_sum_residue_discriminant_lower_bound_gate/workstreams/"
    "P064-W01-sum-residue-discriminant-lower-bound-table/"
    "sum_residue_discriminant_lower_bound_report.json"
)
DEFAULT_REPORT = WORKSTREAM_DIR / "p080_w01_replay_report.json"
TARGET_MODULI = (105, 256)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def count_congruence(lo: int, hi: int, modulus: int, residue: int) -> int:
    if modulus <= 0:
        raise ValueError("modulus must be positive")
    if hi < lo:
        return 0
    first = lo + ((residue - lo) % modulus)
    if first > hi:
        return 0
    return ((hi - first) // modulus) + 1


def median_int(values: Sequence[int]) -> int:
    return int(statistics.median(sorted(values)))


def compare_value(mismatches: List[Dict[str, Any]], field: str, got: Any, expected: Any) -> None:
    if got != expected:
        mismatches.append({"field": field, "got": got, "expected": expected})


def direct_crt_unit_roots(n: int, s_mod_m: int, modulus: int) -> List[int]:
    roots = []
    for residue in range(modulus):
        if (
            __import__("math").gcd(residue, modulus) == 1
            and (residue * residue - s_mod_m * residue + n) % modulus == 0
        ):
            roots.append(residue)
    return roots


def count_values_in_residue_classes(
    lo: int, hi: int, modulus: int, residues: Iterable[int]
) -> int:
    return sum(count_congruence(lo, hi, modulus, r % modulus) for r in sorted(set(residues)))


def replay_row(row: Dict[str, Any], source_row_index: int) -> Dict[str, Any]:
    modulus = int(row["M"])
    n = int(row["N"])
    p = int(row["p"])
    q = int(row["q"])
    s = int(row["s"])
    s_mod_m = int(row["s_mod_M"])
    actual_d = int(row["actual_D"])
    factor_bits = int(row["factor_bits"])
    bounds = row["candidate_d_bounds"]
    d_low = int(bounds["low"])
    d_high = int(bounds["high"])

    if p * q != n:
        raise ValueError(f"row {source_row_index} has p*q != N")
    if s != p + q:
        raise ValueError(f"row {source_row_index} has s != p+q")
    if actual_d != (q - p) * (q - p):
        raise ValueError(f"row {source_row_index} has actual_D != (q-p)^2")

    induced_d_mod_m = (s_mod_m * s_mod_m - 4 * n) % modulus
    actual_d_mod_m = actual_d % modulus
    discr_count = count_congruence(d_low, d_high, modulus, induced_d_mod_m)
    roots = direct_crt_unit_roots(n, s_mod_m, modulus)
    factor_low = 1 << (factor_bits - 1)
    factor_high = (1 << factor_bits) - 1
    direct_p_count = count_values_in_residue_classes(factor_low, factor_high, modulus, roots)
    congruence_ok = actual_d_mod_m == induced_d_mod_m
    candidate_reduction_10x = direct_p_count > 0 and discr_count * 10 <= direct_p_count

    mismatches: List[Dict[str, Any]] = []
    compare_value(mismatches, "s_mod_M", s % modulus, row.get("s_mod_M"))
    compare_value(mismatches, "induced_D_mod_M", induced_d_mod_m, row.get("induced_D_mod_M"))
    compare_value(mismatches, "actual_D_mod_M", actual_d_mod_m, row.get("actual_D_mod_M"))
    compare_value(
        mismatches,
        "actual_D_satisfies_induced_congruence",
        congruence_ok,
        row.get("actual_D_satisfies_induced_congruence"),
    )
    compare_value(mismatches, "discriminant_candidate_count", discr_count, row.get("discriminant_candidate_count"))
    compare_value(mismatches, "direct_crt_unit_roots_mod_M", roots, row.get("direct_crt_unit_roots_mod_M"))
    compare_value(mismatches, "direct_crt_p_residue_classes", roots, row.get("direct_crt_p_residue_classes"))
    compare_value(mismatches, "direct_crt_residue_class_count", len(roots), row.get("direct_crt_residue_class_count"))
    compare_value(
        mismatches,
        "direct_crt_p_candidate_count_in_factor_interval",
        direct_p_count,
        row.get("direct_crt_p_candidate_count_in_factor_interval"),
    )
    compare_value(mismatches, "actual_p_residue_in_direct_crt", p % modulus in roots, row.get("actual_p_residue_in_direct_crt"))
    compare_value(mismatches, "actual_q_residue_in_direct_crt", q % modulus in roots, row.get("actual_q_residue_in_direct_crt"))
    compare_value(
        mismatches,
        "candidate_reduction_10x_vs_direct_crt_p_interval",
        candidate_reduction_10x,
        row.get("candidate_reduction_10x_vs_direct_crt_p_interval"),
    )

    return {
        "source_row_index": source_row_index,
        "sample_id": row.get("sample_id"),
        "M": modulus,
        "bit_size": row.get("bit_size"),
        "factor_bits": factor_bits,
        "candidate_d_bounds": {"low": d_low, "high": d_high},
        "induced_D_mod_M": induced_d_mod_m,
        "actual_D_mod_M": actual_d_mod_m,
        "discriminant_candidate_count": discr_count,
        "actual_D_satisfies_induced_congruence": congruence_ok,
        "mismatches": mismatches,
    }


def group_summary(rows: Sequence[Dict[str, Any]]) -> Dict[str, Any]:
    discr_counts = [int(row["discriminant_candidate_count"]) for row in rows]
    direct_counts = [int(row["direct_crt_p_candidate_count_in_factor_interval"]) for row in rows]
    return {
        "M": int(rows[0]["M"]),
        "row_count": len(rows),
        "distinct_induced_D_mod_M_class_count": len({int(row["induced_D_mod_M"]) for row in rows}),
        "discriminant_candidate_count": {
            "min": min(discr_counts),
            "median": median_int(discr_counts),
            "max": max(discr_counts),
        },
        "direct_crt_p_candidate_count_in_factor_interval": {
            "min": min(direct_counts),
            "median": median_int(direct_counts),
            "max": max(direct_counts),
        },
        "congruence_mismatches": sum(
            not bool(row["actual_D_satisfies_induced_congruence"]) for row in rows
        ),
        "positive_rows_by_P058_metric": sum(
            bool(row["beats_direct_crt_by_predeclared_metric"]) for row in rows
        ),
        "capped_discriminant_audit_rows": sum(
            row.get("discriminant_recovery_audit", {}).get("status") == "capped_non_exhaustive"
            for row in rows
        ),
    }


def compare_group(got: Dict[str, Any], expected: Dict[str, Any] | None) -> List[Dict[str, Any]]:
    mismatches: List[Dict[str, Any]] = []
    if expected is None:
        mismatches.append({"field": "grouped_by_modulus", "got": got["M"], "expected": "missing"})
        return mismatches
    for field in (
        "row_count",
        "distinct_induced_D_mod_M_class_count",
        "discriminant_candidate_count",
        "direct_crt_p_candidate_count_in_factor_interval",
        "congruence_mismatches",
        "positive_rows_by_P058_metric",
        "capped_discriminant_audit_rows",
    ):
        compare_value(mismatches, field, got[field], expected.get(field))
    return mismatches


def build_report() -> Dict[str, Any]:
    p058 = json.loads(P058_RESULTS.read_text())
    p064 = json.loads(P064_REPORT.read_text())
    source_rows = [
        (idx, row)
        for idx, row in enumerate(p058["rows"])
        if int(row["M"]) in TARGET_MODULI
    ]
    replayed_rows = [replay_row(row, idx) for idx, row in source_rows]
    p058_rows_by_m = {
        modulus: [row for _, row in source_rows if int(row["M"]) == modulus]
        for modulus in TARGET_MODULI
    }
    p064_groups = {int(row["M"]): row for row in p064["grouped_by_modulus"]}
    grouped_comparisons = []
    for modulus in TARGET_MODULI:
        got = group_summary(p058_rows_by_m[modulus])
        expected = p064_groups.get(modulus)
        grouped_comparisons.append(
            {
                "M": modulus,
                "recomputed": got,
                "p064_grouped_source": expected,
                "mismatches": compare_group(got, expected),
            }
        )

    row_mismatches = [row for row in replayed_rows if row["mismatches"]]
    group_mismatches = [g for g in grouped_comparisons if g["mismatches"]]
    return {
        "work_order_id": "P080-W01-congruence-cardinality-lean-and-30-row-replay",
        "target_moduli": list(TARGET_MODULI),
        "row_count": len(replayed_rows),
        "candidate_count_semantics": {
            "stored_field": "discriminant_candidate_count",
            "formula": "count d in candidate_d_bounds with d == induced_D_mod_M mod M",
            "square_filtered": False,
            "square_filter_evidence": "Replay uses only interval bounds and congruence residue; no row field supplies a square predicate for discriminant_candidate_count.",
        },
        "source_files": {
            str(P058_RESULTS.relative_to(REPO_ROOT)): sha256_file(P058_RESULTS),
            str(P064_REPORT.relative_to(REPO_ROOT)): sha256_file(P064_REPORT),
        },
        "row_replay": replayed_rows,
        "grouped_comparisons": grouped_comparisons,
        "summary": {
            "row_mismatch_count": len(row_mismatches),
            "row_mismatch_fields": sum(len(row["mismatches"]) for row in row_mismatches),
            "p064_group_mismatch_count": len(group_mismatches),
            "p064_group_mismatch_fields": sum(len(group["mismatches"]) for group in group_mismatches),
            "zero_candidate_count_mismatches": len(row_mismatches) == 0 and len(group_mismatches) == 0,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=DEFAULT_REPORT)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()

    report = build_report()
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    if args.self_test:
        summary = report["summary"]
        assert report["row_count"] >= 30, report["row_count"]
        assert summary["row_mismatch_count"] == 0, summary
        assert summary["row_mismatch_fields"] == 0, summary
        assert summary["p064_group_mismatch_count"] == 0, summary
        assert summary["p064_group_mismatch_fields"] == 0, summary
    print(json.dumps(report["summary"], sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
