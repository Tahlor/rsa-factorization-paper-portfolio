#!/usr/bin/env python3
"""Verify the P084-W02 appendix table against the P084-W01 bridge report."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any


WORK_ORDER_ID = "P084-W02-denominator-endpoint-appendix-package"
WORKSTREAM = Path(
    "problem_84_cfrac_denominator_endpoint_bridge_gate/workstreams/"
    "P084-W02-denominator-endpoint-appendix-package"
)
W01_REPORT = Path(
    "problem_84_cfrac_denominator_endpoint_bridge_gate/workstreams/"
    "P084-W01-denominator-endpoint-bridge-gate/"
    "p084_denominator_endpoint_bridge_report.json"
)
TABLE_PATH = WORKSTREAM / "p084_w02_appendix_table.json"

W01_THEOREM_EVIDENCE = [
    "p084_w01_denominator_free_square_congruence",
    "p084_w01_denominator_free_minus_nontrivial_endpoint",
    "p084_w01_denominator_free_minus_nontrivial_factor",
]
BOUNDARY = (
    "Bridge starts from supplied denominator-free CFRAC aggregate rows and "
    "checks endpoint classification. It does not generate relations, discover "
    "dependencies, improve smoothness yield, tune GNFS, or claim practical RSA "
    "breakage."
)


class VerificationError(Exception):
    """Raised when the appendix table does not match the checked W01 report."""


def sha256_path(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_json_fail_closed(path: Path, label: str) -> Any:
    if not path.exists():
        raise VerificationError(f"{label} is missing: {path}")
    try:
        return json.loads(path.read_text())
    except json.JSONDecodeError as exc:
        raise VerificationError(f"{label} is invalid JSON: {path}: {exc}") from exc


def require(condition: bool, message: str) -> None:
    if not condition:
        raise VerificationError(message)


def validate_w01_report(report: dict[str, Any]) -> None:
    rows = report.get("rows")
    require(isinstance(rows, list), "W01 report has no rows array")
    require(len(rows) == 2, f"W01 report must have exactly two rows, found {len(rows)}")
    summary = report.get("summary", {})
    require(
        summary.get("expected_vs_observed_mismatch_count") == 0,
        "W01 report summary no longer has zero mismatches",
    )
    require(summary.get("zero_mismatches") is True, "W01 report zero_mismatches is not true")
    for row in rows:
        require(row.get("mismatches") == [], f"W01 row {row.get('row_id')} has mismatches")


def normalized_table_row(row: dict[str, Any]) -> dict[str, Any]:
    observed = row["observed"]
    inputs = row["inputs"]
    square_valid = observed["square_congruence_valid"]
    return {
        "row_id": row["row_id"],
        "source_row_id": row["source_row_id"],
        "N": inputs["N"],
        "x": inputs["x"],
        "y": inputs["y"],
        "square_congruence_status": "valid" if square_valid else "mismatch",
        "x_square_mod_N": observed["x_square_mod_N"],
        "y_square_mod_N": observed["y_square_mod_N"],
        "minus_gcd": observed.get("minus_gcd"),
        "minus_endpoint_class": observed.get("minus_endpoint_class"),
        "plus_gcd": observed.get("plus_gcd"),
        "plus_endpoint_class": observed.get("plus_endpoint_class"),
        "selected_branch": observed.get("selected_branch"),
        "reason_code": observed["reason_code"],
        "mismatch_count": len(row["mismatches"]),
        "theorem_evidence": (
            W01_THEOREM_EVIDENCE
            if row["row_id"] == "w04_compact_repair_32-0_factor_recovery_sample_0"
            else []
        ),
        "limitation": (
            "Finite supplied toy RSA-style CFRAC fixture row over N=2386591561; "
            "endpoint classification is checked from supplied row values only."
        ),
    }


def build_table(report: dict[str, Any]) -> dict[str, Any]:
    validate_w01_report(report)
    return {
        "schema_version": 1,
        "work_order_id": WORK_ORDER_ID,
        "source_report": str(W01_REPORT),
        "source_report_sha256": sha256_path(W01_REPORT),
        "rows_checked": 2,
        "expected_vs_observed_mismatch_count": 0,
        "paper_boundary": BOUNDARY,
        "rows": [normalized_table_row(row) for row in report["rows"]],
    }


def verify_table(table: dict[str, Any], expected: dict[str, Any]) -> None:
    require(table == expected, "appendix table disagrees with fields derived from W01 report")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--write",
        action="store_true",
        help="rebuild the appendix table from the checked W01 report before verifying",
    )
    args = parser.parse_args()

    report = load_json_fail_closed(W01_REPORT, "W01 report")
    expected = build_table(report)
    if args.write:
        TABLE_PATH.write_text(json.dumps(expected, indent=2, sort_keys=True) + "\n")
    table = load_json_fail_closed(TABLE_PATH, "W02 appendix table")
    verify_table(table, expected)
    print(
        "verified P084-W02 appendix table: "
        "2 W01 rows, zero mismatches, table fields agree"
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except VerificationError as exc:
        print(f"verification failed: {exc}")
        raise SystemExit(1)
