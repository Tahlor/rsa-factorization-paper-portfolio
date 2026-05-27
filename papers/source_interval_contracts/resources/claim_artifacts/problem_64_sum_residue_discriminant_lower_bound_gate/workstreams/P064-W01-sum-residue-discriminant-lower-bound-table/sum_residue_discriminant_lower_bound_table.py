#!/usr/bin/env python3
"""Replay P058 sum-residue rows into a grouped lower-bound table.

The script reads the fixed P058 JSON catalogue only. It recomputes each
induced discriminant congruence and direct CRT count with exact integer
arithmetic, then groups the finite evidence by modulus for P064-W01.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import statistics
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, Iterable, List, Sequence


WORK_ORDER_ID = "P064-W01-sum-residue-discriminant-lower-bound-table"
PROBLEM_ID = "problem_64"
PROBLEM_DIR = Path("problem_64_sum_residue_discriminant_lower_bound_gate")
WORKSTREAM_DIR = PROBLEM_DIR / "workstreams" / WORK_ORDER_ID
SCRIPT_PATH = WORKSTREAM_DIR / "sum_residue_discriminant_lower_bound_table.py"
SOURCE_JSON = Path(
    "problem_58_discriminant_sum_residue_transfer_gate/workstreams/"
    "P058-W01-sum-residue-discriminant-transfer-catalogue/"
    "sum_residue_discriminant_transfer_catalogue_results.json"
)
REPORT_JSON = WORKSTREAM_DIR / "sum_residue_discriminant_lower_bound_report.json"
TABLE_MD = WORKSTREAM_DIR / "sum_residue_discriminant_lower_bound_table.md"
TABLE_CSV = WORKSTREAM_DIR / "sum_residue_discriminant_lower_bound_table.csv"
RESULT_MD = WORKSTREAM_DIR / "RESULT.md"
MANIFEST_JSON = PROBLEM_DIR / "artifacts" / "manifest.json"
HIGHLIGHT_MODULI = [105, 256, 1155]
REQUIRED_MIN_ROWS = 100
EXPECTED_CURRENT_ROWS = 165
EXPECTED_CURRENT_MODULUS_COUNT = 11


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


def direct_crt_unit_roots(n: int, s_mod_m: int, modulus: int) -> List[int]:
    return [
        residue
        for residue in range(modulus)
        if math.gcd(residue, modulus) == 1
        and (residue * residue - s_mod_m * residue + n) % modulus == 0
    ]


def count_values_in_residue_classes(
    lo: int, hi: int, modulus: int, residues: Sequence[int]
) -> int:
    return sum(
        count_congruence(lo, hi, modulus, residue % modulus)
        for residue in sorted(set(residues))
    )


def median_int(values: Sequence[int]) -> int:
    return int(statistics.median(sorted(values)))


def require_int(row: Dict[str, object], key: str) -> int:
    if key not in row:
        raise KeyError(f"missing row field {key}")
    return int(row[key])


def require_bool(row: Dict[str, object], key: str) -> bool:
    if key not in row:
        raise KeyError(f"missing row field {key}")
    value = row[key]
    if not isinstance(value, bool):
        raise TypeError(f"row field {key} is not bool")
    return value


def compare_value(
    mismatches: List[Dict[str, object]], field: str, recomputed: object, stored: object
) -> None:
    if recomputed != stored:
        mismatches.append({"field": field, "recomputed": recomputed, "stored": stored})


def recompute_row(row: Dict[str, object], index: int) -> Dict[str, object]:
    modulus = require_int(row, "M")
    n = require_int(row, "N")
    p = require_int(row, "p")
    q = require_int(row, "q")
    s = require_int(row, "s")
    s_mod_m = require_int(row, "s_mod_M")
    actual_d = require_int(row, "actual_D")
    factor_bits = require_int(row, "factor_bits")
    bounds = row.get("candidate_d_bounds")
    if not isinstance(bounds, dict) or "low" not in bounds or "high" not in bounds:
        raise KeyError(f"row {index} missing candidate_d_bounds.low/high")
    d_low = int(bounds["low"])
    d_high = int(bounds["high"])
    if p * q != n:
        raise ValueError(f"row {index} has p*q != N")
    if s != p + q:
        raise ValueError(f"row {index} has s != p+q")
    if actual_d != (q - p) * (q - p):
        raise ValueError(f"row {index} has actual_D != (q-p)^2")

    induced_d_mod_m = (s_mod_m * s_mod_m - 4 * n) % modulus
    actual_d_mod_m = actual_d % modulus
    discr_candidate_count = count_congruence(d_low, d_high, modulus, induced_d_mod_m)
    roots = direct_crt_unit_roots(n, s_mod_m, modulus)
    factor_low = 1 << (factor_bits - 1)
    factor_high = (1 << factor_bits) - 1
    direct_p_count = count_values_in_residue_classes(factor_low, factor_high, modulus, roots)
    actual_p_in_roots = p % modulus in roots
    actual_q_in_roots = q % modulus in roots
    candidate_reduction_10x = direct_p_count > 0 and discr_candidate_count * 10 <= direct_p_count
    congruence_ok = actual_d_mod_m == induced_d_mod_m

    mismatches: List[Dict[str, object]] = []
    compare_value(mismatches, "s_mod_M", s % modulus, row.get("s_mod_M"))
    compare_value(mismatches, "induced_D_mod_M", induced_d_mod_m, row.get("induced_D_mod_M"))
    compare_value(mismatches, "actual_D_mod_M", actual_d_mod_m, row.get("actual_D_mod_M"))
    compare_value(
        mismatches,
        "actual_D_satisfies_induced_congruence",
        congruence_ok,
        row.get("actual_D_satisfies_induced_congruence"),
    )
    compare_value(
        mismatches,
        "discriminant_candidate_count",
        discr_candidate_count,
        row.get("discriminant_candidate_count"),
    )
    compare_value(mismatches, "direct_crt_unit_roots_mod_M", roots, row.get("direct_crt_unit_roots_mod_M"))
    compare_value(mismatches, "direct_crt_p_residue_classes", roots, row.get("direct_crt_p_residue_classes"))
    compare_value(mismatches, "direct_crt_residue_class_count", len(roots), row.get("direct_crt_residue_class_count"))
    compare_value(
        mismatches,
        "direct_crt_p_candidate_count_in_factor_interval",
        direct_p_count,
        row.get("direct_crt_p_candidate_count_in_factor_interval"),
    )
    compare_value(mismatches, "actual_p_residue_in_direct_crt", actual_p_in_roots, row.get("actual_p_residue_in_direct_crt"))
    compare_value(mismatches, "actual_q_residue_in_direct_crt", actual_q_in_roots, row.get("actual_q_residue_in_direct_crt"))
    compare_value(
        mismatches,
        "candidate_reduction_10x_vs_direct_crt_p_interval",
        candidate_reduction_10x,
        row.get("candidate_reduction_10x_vs_direct_crt_p_interval"),
    )

    audit = row.get("discriminant_recovery_audit", {})
    capped_discriminant_audit = isinstance(audit, dict) and not bool(audit.get("exhaustive"))
    return {
        "row_index": index,
        "sample_id": str(row.get("sample_id")),
        "M": modulus,
        "bit_size": require_int(row, "bit_size"),
        "factor_bits": factor_bits,
        "s_mod_M": s_mod_m,
        "induced_D_mod_M": induced_d_mod_m,
        "actual_D_mod_M": actual_d_mod_m,
        "actual_D_satisfies_induced_congruence": congruence_ok,
        "discriminant_candidate_count": discr_candidate_count,
        "direct_crt_unit_roots_mod_M": roots,
        "direct_crt_residue_class_count": len(roots),
        "direct_crt_p_candidate_count_in_factor_interval": direct_p_count,
        "candidate_reduction_10x_vs_direct_crt_p_interval": candidate_reduction_10x,
        "exact_transfer_factor_recovery": require_bool(row, "exact_transfer_factor_recovery"),
        "beats_direct_crt_by_predeclared_metric": require_bool(row, "beats_direct_crt_by_predeclared_metric"),
        "capped_discriminant_audit": capped_discriminant_audit,
        "recomputation_mismatches": mismatches,
    }


def group_rows(recomputed_rows: Iterable[Dict[str, object]]) -> List[Dict[str, object]]:
    by_modulus: Dict[int, List[Dict[str, object]]] = {}
    for row in recomputed_rows:
        by_modulus.setdefault(int(row["M"]), []).append(row)

    grouped = []
    for modulus in sorted(by_modulus):
        rows = by_modulus[modulus]
        discr_counts = [int(row["discriminant_candidate_count"]) for row in rows]
        direct_counts = [int(row["direct_crt_p_candidate_count_in_factor_interval"]) for row in rows]
        capped_audit_rows = sum(bool(row["capped_discriminant_audit"]) for row in rows)
        congruence_mismatches = sum(
            not bool(row["actual_D_satisfies_induced_congruence"]) for row in rows
        )
        row_mismatches = sum(bool(row["recomputation_mismatches"]) for row in rows)
        field_mismatches = sum(len(row["recomputation_mismatches"]) for row in rows)
        positive_rows = sum(bool(row["beats_direct_crt_by_predeclared_metric"]) for row in rows)
        min_direct = min(direct_counts)
        max_direct = max(direct_counts)
        min_discr = min(discr_counts)
        max_discr = max(discr_counts)
        if row_mismatches or congruence_mismatches:
            verdict = "failed_recomputation"
        elif positive_rows:
            verdict = "has_P058_positive_rows"
        else:
            verdict = (
                "finite_lower_bound_no_P058_positive_rows; "
                f"direct_CRT_p_candidates_{min_direct}_to_{max_direct}; "
                f"discriminant_candidates_{min_discr}_to_{max_discr}"
            )
        grouped.append(
            {
                "M": modulus,
                "highlighted": modulus in HIGHLIGHT_MODULI,
                "row_count": len(rows),
                "distinct_induced_D_mod_M_class_count": len(
                    {int(row["induced_D_mod_M"]) for row in rows}
                ),
                "discriminant_candidate_count": {
                    "min": min_discr,
                    "median": median_int(discr_counts),
                    "max": max_discr,
                },
                "direct_crt_p_candidate_count_in_factor_interval": {
                    "min": min_direct,
                    "median": median_int(direct_counts),
                    "max": max_direct,
                },
                "capped_discriminant_audit_rows": capped_audit_rows,
                "congruence_mismatches": congruence_mismatches,
                "recomputation_mismatch_rows": row_mismatches,
                "recomputation_mismatch_fields": field_mismatches,
                "positive_rows_by_P058_metric": positive_rows,
                "lower_bound_verdict": verdict,
            }
        )
    return grouped


def load_source() -> Dict[str, object]:
    if not SOURCE_JSON.exists():
        raise FileNotFoundError(f"required source JSON not found: {SOURCE_JSON}")
    with SOURCE_JSON.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    rows = data.get("rows")
    if not isinstance(rows, list):
        raise ValueError("source JSON does not contain a rows list")
    if len(rows) < REQUIRED_MIN_ROWS:
        raise ValueError(f"source row count {len(rows)} is below required {REQUIRED_MIN_ROWS}")
    return data


def build_report() -> Dict[str, object]:
    data = load_source()
    rows = data["rows"]
    recomputed_rows = [recompute_row(row, index) for index, row in enumerate(rows)]
    grouped = group_rows(recomputed_rows)
    moduli = sorted({int(row["M"]) for row in recomputed_rows})
    mismatch_rows = [row for row in recomputed_rows if row["recomputation_mismatches"]]
    mismatch_fields = sum(len(row["recomputation_mismatches"]) for row in recomputed_rows)
    congruence_mismatches = sum(
        not bool(row["actual_D_satisfies_induced_congruence"]) for row in recomputed_rows
    )
    missing_highlights = [modulus for modulus in HIGHLIGHT_MODULI if modulus not in moduli]
    positive_rows = sum(bool(row["beats_direct_crt_by_predeclared_metric"]) for row in recomputed_rows)
    if mismatch_rows:
        raise AssertionError(f"{len(mismatch_rows)} rows have recomputation mismatches")
    if missing_highlights:
        raise AssertionError(f"missing highlighted moduli: {missing_highlights}")
    return {
        "work_order_id": WORK_ORDER_ID,
        "problem_id": PROBLEM_ID,
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": {
            "path": str(SOURCE_JSON),
            "sha256": sha256_file(SOURCE_JSON),
            "work_order_id": data.get("work_order_id"),
            "row_count": len(rows),
            "moduli": moduli,
        },
        "parameters": {
            "required_min_rows": REQUIRED_MIN_ROWS,
            "highlight_moduli": HIGHLIGHT_MODULI,
            "candidate_count_formula": "count d in candidate_d_bounds with d == (s_mod_M^2 - 4*N) mod M",
            "direct_crt_formula": "unit roots r of r^2 - s_mod_M*r + N == 0 mod M, counted over the factor_bits interval",
            "row_generation": "no new rows; fixed P058 rows only",
        },
        "summary": {
            "row_count": len(rows),
            "modulus_count": len(moduli),
            "moduli": moduli,
            "covers_current_expected_165_rows": len(rows) == EXPECTED_CURRENT_ROWS,
            "covers_current_expected_11_moduli": len(moduli) == EXPECTED_CURRENT_MODULUS_COUNT,
            "highlight_moduli_present": all(modulus in moduli for modulus in HIGHLIGHT_MODULI),
            "recomputation_mismatch_rows": len(mismatch_rows),
            "recomputation_mismatch_fields": mismatch_fields,
            "congruence_mismatches": congruence_mismatches,
            "positive_rows_by_P058_metric": positive_rows,
            "candidate_reduction_10x_rows": sum(
                bool(row["candidate_reduction_10x_vs_direct_crt_p_interval"])
                for row in recomputed_rows
            ),
            "exact_transfer_factor_recovery_rows": sum(
                bool(row["exact_transfer_factor_recovery"]) for row in recomputed_rows
            ),
            "capped_discriminant_audit_rows": sum(
                bool(row["capped_discriminant_audit"]) for row in recomputed_rows
            ),
            "lower_bound_verdict": (
                "finite_lower_bound_gate_passed_no_P058_positive_rows"
                if positive_rows == 0 and not mismatch_rows and congruence_mismatches == 0
                else "review_required"
            ),
        },
        "highlighted_moduli": [row for row in grouped if int(row["M"]) in HIGHLIGHT_MODULI],
        "grouped_by_modulus": grouped,
        "row_recomputation_sample": recomputed_rows[:5],
        "claim_boundary": (
            "Finite P058/P015 fixture evidence only: explicitly supplied p+q mod M side "
            "information induces D = s^2 - 4N mod M rows, with no ordinary-RSA leakage, "
            "public-N-only derivation, Coppersmith handoff, GNFS relevance, or practical "
            "factorization claim."
        ),
    }


def write_json(path: Path, data: Dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2, sort_keys=True)
        handle.write("\n")


def table_rows(report: Dict[str, object]) -> List[Dict[str, object]]:
    return list(report["grouped_by_modulus"])


def write_markdown_table(path: Path, report: Dict[str, object]) -> None:
    rows = table_rows(report)

    def render(rows_to_render: Sequence[Dict[str, object]]) -> List[str]:
        lines = [
            "| M | Rows | Distinct D mod M | Discr candidates min/median/max | Direct CRT p candidates min/median/max | Capped discr audits | Congruence mismatches | Recompute mismatch rows | P058 positive rows | Verdict |",
            "| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |",
        ]
        for row in rows_to_render:
            discr = row["discriminant_candidate_count"]
            direct = row["direct_crt_p_candidate_count_in_factor_interval"]
            lines.append(
                "| {M} | {row_count} | {distinct_induced_D_mod_M_class_count} | "
                "{dmin}/{dmed}/{dmax} | {pmin}/{pmed}/{pmax} | "
                "{capped_discriminant_audit_rows} | {congruence_mismatches} | "
                "{recomputation_mismatch_rows} | {positive_rows_by_P058_metric} | "
                "{lower_bound_verdict} |".format(
                    dmin=discr["min"],
                    dmed=discr["median"],
                    dmax=discr["max"],
                    pmin=direct["min"],
                    pmed=direct["median"],
                    pmax=direct["max"],
                    **row,
                )
            )
        return lines

    highlighted = [row for row in rows if int(row["M"]) in HIGHLIGHT_MODULI]
    lines = [
        "# P064-W01 Sum-Residue Discriminant Lower-Bound Table",
        "",
        "## Highlighted Moduli",
        "",
        *render(highlighted),
        "",
        "## All Moduli",
        "",
        *render(rows),
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")


def write_csv_table(path: Path, report: Dict[str, object]) -> None:
    rows = table_rows(report)
    fieldnames = [
        "M",
        "highlighted",
        "row_count",
        "distinct_induced_D_mod_M_class_count",
        "discriminant_min",
        "discriminant_median",
        "discriminant_max",
        "direct_crt_p_min",
        "direct_crt_p_median",
        "direct_crt_p_max",
        "capped_discriminant_audit_rows",
        "congruence_mismatches",
        "recomputation_mismatch_rows",
        "recomputation_mismatch_fields",
        "positive_rows_by_P058_metric",
        "lower_bound_verdict",
    ]
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            discr = row["discriminant_candidate_count"]
            direct = row["direct_crt_p_candidate_count_in_factor_interval"]
            writer.writerow(
                {
                    "M": row["M"],
                    "highlighted": row["highlighted"],
                    "row_count": row["row_count"],
                    "distinct_induced_D_mod_M_class_count": row[
                        "distinct_induced_D_mod_M_class_count"
                    ],
                    "discriminant_min": discr["min"],
                    "discriminant_median": discr["median"],
                    "discriminant_max": discr["max"],
                    "direct_crt_p_min": direct["min"],
                    "direct_crt_p_median": direct["median"],
                    "direct_crt_p_max": direct["max"],
                    "capped_discriminant_audit_rows": row["capped_discriminant_audit_rows"],
                    "congruence_mismatches": row["congruence_mismatches"],
                    "recomputation_mismatch_rows": row["recomputation_mismatch_rows"],
                    "recomputation_mismatch_fields": row["recomputation_mismatch_fields"],
                    "positive_rows_by_P058_metric": row["positive_rows_by_P058_metric"],
                    "lower_bound_verdict": row["lower_bound_verdict"],
                }
            )


def write_outputs(report: Dict[str, object]) -> None:
    WORKSTREAM_DIR.mkdir(parents=True, exist_ok=True)
    write_json(REPORT_JSON, report)
    write_markdown_table(TABLE_MD, report)
    write_csv_table(TABLE_CSV, report)


def update_manifest(report: Dict[str, object]) -> None:
    write_outputs(report)
    MANIFEST_JSON.parent.mkdir(parents=True, exist_ok=True)
    if MANIFEST_JSON.exists():
        with MANIFEST_JSON.open("r", encoding="utf-8") as handle:
            manifest = json.load(handle)
    else:
        manifest = {"problem": PROBLEM_ID, "artifacts": []}
    manifest.setdefault("problem", PROBLEM_ID)
    manifest.setdefault("created_at", report["generated_at"])
    manifest["updated_at"] = report["generated_at"]
    manifest["commands"] = [
        "python3 problem_64_sum_residue_discriminant_lower_bound_gate/workstreams/P064-W01-sum-residue-discriminant-lower-bound-table/sum_residue_discriminant_lower_bound_table.py --self-test",
        "python3 problem_64_sum_residue_discriminant_lower_bound_gate/workstreams/P064-W01-sum-residue-discriminant-lower-bound-table/sum_residue_discriminant_lower_bound_table.py --update-manifest",
        "python3 -m json.tool problem_64_sum_residue_discriminant_lower_bound_gate/workstreams/P064-W01-sum-residue-discriminant-lower-bound-table/sum_residue_discriminant_lower_bound_report.json >/dev/null",
        "python3 -m json.tool problem_64_sum_residue_discriminant_lower_bound_gate/artifacts/manifest.json >/dev/null",
    ]
    manifest["parameters"] = report["parameters"]
    new_artifacts = [
        {
            "path": str(SCRIPT_PATH),
            "type": "script",
            "description": "CPU-local exact replay script for the P064-W01 grouped lower-bound table.",
        },
        {
            "path": str(REPORT_JSON),
            "type": "report_json",
            "description": "Compact JSON report with row recomputation checks and grouped modulus summaries.",
        },
        {
            "path": str(TABLE_MD),
            "type": "grouped_table_markdown",
            "description": "Markdown grouped lower-bound table highlighting moduli 105, 256, and 1155.",
        },
        {
            "path": str(TABLE_CSV),
            "type": "grouped_table_csv",
            "description": "CSV grouped lower-bound table by modulus.",
        },
    ]
    if RESULT_MD.exists():
        new_artifacts.append(
            {
                "path": str(RESULT_MD),
                "type": "result_note",
                "description": "Structured result note with commands, pass/fail criteria, highlighted moduli, and claim boundaries.",
            }
        )
    for artifact in new_artifacts:
        artifact["work_order_id"] = WORK_ORDER_ID
        artifact["sha256"] = sha256_file(Path(artifact["path"]))
    existing = [
        artifact
        for artifact in manifest.get("artifacts", [])
        if artifact.get("work_order_id") != WORK_ORDER_ID
    ]
    manifest["artifacts"] = existing + new_artifacts
    write_json(MANIFEST_JSON, manifest)


def run_self_test() -> None:
    for modulus in [1, 2, 3, 5, 8, 16, 105]:
        for lo in range(0, 9):
            for hi in range(lo, 12):
                for residue in range(modulus):
                    exact = sum(1 for value in range(lo, hi + 1) if value % modulus == residue)
                    got = count_congruence(lo, hi, modulus, residue)
                    if exact != got:
                        raise AssertionError((lo, hi, modulus, residue, exact, got))
    report = build_report()
    summary = report["summary"]
    if summary["row_count"] < REQUIRED_MIN_ROWS:
        raise AssertionError("required row count not met")
    if not summary["covers_current_expected_165_rows"]:
        raise AssertionError("current P058 source is expected to contain 165 rows")
    if not summary["covers_current_expected_11_moduli"]:
        raise AssertionError("current P058 source is expected to contain 11 moduli")
    if summary["recomputation_mismatch_rows"] != 0:
        raise AssertionError("recomputation mismatches present")
    if summary["congruence_mismatches"] != 0:
        raise AssertionError("congruence mismatches present")
    if not summary["highlight_moduli_present"]:
        raise AssertionError("highlight moduli are not all present")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--update-manifest", action="store_true")
    args = parser.parse_args()

    if args.self_test:
        run_self_test()
        print("self-test passed")
        return

    report = build_report()
    if args.update_manifest:
        update_manifest(report)
    else:
        write_outputs(report)
    print(json.dumps(report["summary"], indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
