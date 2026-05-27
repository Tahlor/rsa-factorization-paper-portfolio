#!/usr/bin/env python3
"""Package the P102 W01 provenance report into paper-facing artifacts."""

from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
PROBLEM_DIR = ROOT / "problem_102_factor_seeded_certificate_provenance_gate"
WORKSTREAM_DIR = PROBLEM_DIR / "workstreams" / "P102-W02-paper-provenance-table-packaging"
W01_REPORT = (
    PROBLEM_DIR
    / "workstreams"
    / "P102-W01-factor-seeded-provenance-linter"
    / "provenance_linter_report.json"
)
TABLE_PATH = WORKSTREAM_DIR / "provenance_table.md"
SUMMARY_PATH = WORKSTREAM_DIR / "provenance_summary.json"
RESULT_PATH = WORKSTREAM_DIR / "RESULT.md"
MANIFEST_PATH = PROBLEM_DIR / "artifacts" / "manifest.json"

SELF_TEST_COMMAND = (
    "python3 problem_102_factor_seeded_certificate_provenance_gate/workstreams/"
    "P102-W02-paper-provenance-table-packaging/package_provenance_table.py --self-test"
)
UPDATE_MANIFEST_COMMAND = SELF_TEST_COMMAND + " --update-manifest"
SUMMARY_JSON_COMMAND = (
    "python3 -m json.tool "
    "problem_102_factor_seeded_certificate_provenance_gate/workstreams/"
    "P102-W02-paper-provenance-table-packaging/provenance_summary.json >/dev/null"
)
PY_COMPILE_COMMAND = (
    "python3 -m py_compile "
    "problem_102_factor_seeded_certificate_provenance_gate/workstreams/"
    "P102-W02-paper-provenance-table-packaging/package_provenance_table.py"
)
MANIFEST_JSON_COMMAND = (
    "python3 -m json.tool "
    "problem_102_factor_seeded_certificate_provenance_gate/artifacts/manifest.json >/dev/null"
)


class PackagingError(RuntimeError):
    """Raised when W01 cannot be packaged without changing its finite decisions."""


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2, sort_keys=True)
        handle.write("\n")


def md_escape(value: Any) -> str:
    if isinstance(value, bool):
        text = "yes" if value else "no"
    elif isinstance(value, list):
        text = "<br>".join(str(item) for item in value) if value else "none"
    elif value is None:
        text = "none"
    else:
        text = str(value)
    return text.replace("|", "\\|")


def upstream_outcome(row: dict[str, Any]) -> str:
    expected = row.get("upstream_expected_outcome")
    observed = row.get("upstream_observed_outcome")
    return f"expected={expected}; observed={observed}"


def build_table(rows: list[dict[str, Any]]) -> str:
    headers = [
        "source family",
        "row id",
        "upstream outcome",
        "retained factor-bearing fields",
        "P102 provenance label",
        "reason codes",
        "discovery-evidence permission",
    ]
    lines = [
        "# P102 W02 Provenance Table",
        "",
        "Derived mechanically from `workstreams/P102-W01-factor-seeded-provenance-linter/provenance_linter_report.json`.",
        "",
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
    ]
    for row in rows:
        fields = [
            row.get("source_family"),
            row.get("row_id"),
            upstream_outcome(row),
            row.get("factor_bearing_fields", []),
            row.get("p102_provenance_label"),
            row.get("reason_codes", []),
            row.get("discovery_evidence_permission"),
        ]
        lines.append("| " + " | ".join(md_escape(field) for field in fields) + " |")
    lines.append("")
    return "\n".join(lines)


def copied_counter(rows: list[dict[str, Any]], key: str, declared_keys: list[str] | None = None) -> dict[str, int]:
    counts = Counter(row[key] for row in rows)
    for declared_key in declared_keys or []:
        counts.setdefault(declared_key, 0)
    return dict(sorted(counts.items()))


def copied_reason_counts(rows: list[dict[str, Any]], declared_keys: list[str] | None = None) -> dict[str, int]:
    counts: Counter[str] = Counter()
    for row in rows:
        counts.update(row.get("reason_codes", []))
    for declared_key in declared_keys or []:
        counts.setdefault(declared_key, 0)
    return dict(sorted(counts.items()))


def build_summary(report: dict[str, Any]) -> dict[str, Any]:
    rows = report.get("rows", [])
    if not isinstance(rows, list):
        raise PackagingError("W01 report rows field is not a list")
    w01_summary = report.get("summary", {})
    guard_totals = w01_summary.get("unsupported_claim_guard_totals", {})
    declared_labels = list(w01_summary.get("label_counts", {}).keys())
    declared_reasons = list(w01_summary.get("reason_code_counts", {}).keys())
    expected_outcome_drift_total = w01_summary.get("expected_outcome_drift_total")
    mismatch_total = w01_summary.get("mismatch_total")
    factor_bearing_public_search = guard_totals.get("factor_bearing_public_search_labels")

    copied_factor_bearing_public_search = sum(
        1
        for row in rows
        if row.get("factor_bearing_fields") and row.get("p102_provenance_label") == "public_search_evidence"
    )
    copied_expected_drift = sum(
        1
        for row in rows
        if row.get("upstream_expected_outcome") != row.get("upstream_observed_outcome")
    )
    copied_mismatch_total = sum(len(row.get("mismatches", [])) for row in rows)

    return {
        "schema": "p102_paper_provenance_packaging_summary_v1",
        "problem_id": "problem_102",
        "work_order_id": "P102-W02-paper-provenance-table-packaging",
        "generated_at": "deterministic_no_runtime_timestamp",
        "input_report": {"path": rel(W01_REPORT), "sha256": sha256_file(W01_REPORT)},
        "output_paths": [
            rel(TABLE_PATH),
            rel(SUMMARY_PATH),
        ],
        "row_count": len(rows),
        "source_row_counts": dict(sorted(w01_summary.get("source_counts", {}).items())),
        "coverage_row_counts": dict(sorted(w01_summary.get("coverage", {}).items())),
        "provenance_label_counts": dict(sorted(w01_summary.get("label_counts", {}).items())),
        "reason_code_counts": dict(sorted(w01_summary.get("reason_code_counts", {}).items())),
        "provenance_status_counts": dict(sorted(w01_summary.get("provenance_status_counts", {}).items())),
        "expected_outcome_drift_total": expected_outcome_drift_total,
        "provenance_mismatch_total": mismatch_total,
        "factor_bearing_row_total": guard_totals.get("factor_bearing_rows"),
        "factor_bearing_public_search_label_total": factor_bearing_public_search,
        "discovery_permitted_rows": guard_totals.get("discovery_permitted_rows"),
        "accepted_or_discovery_factor_bearing_public_search_labels": guard_totals.get(
            "accepted_or_discovery_factor_bearing_public_search_labels"
        ),
        "copied_checks": {
            "row_count": len(rows),
            "source_row_counts": copied_counter(rows, "source_family"),
            "provenance_label_counts": copied_counter(rows, "p102_provenance_label", declared_labels),
            "reason_code_counts": copied_reason_counts(rows, declared_reasons),
            "expected_outcome_drift_total": copied_expected_drift,
            "provenance_mismatch_total": copied_mismatch_total,
            "factor_bearing_row_total": sum(1 for row in rows if row.get("factor_bearing_fields")),
            "factor_bearing_public_search_label_total": copied_factor_bearing_public_search,
        },
        "command_lines": [
            SELF_TEST_COMMAND,
            PY_COMPILE_COMMAND,
            SUMMARY_JSON_COMMAND,
            UPDATE_MANIFEST_COMMAND,
            MANIFEST_JSON_COMMAND,
        ],
        "paper_use_boundary": (
            "Finite provenance accounting for named W01 rows only; no factor discovery, relation "
            "discovery, leakage detection, asymptotic speed-up, or practical RSA break is claimed."
        ),
        "verification_status": "pending",
    }


def validate_summary(summary: dict[str, Any], report: dict[str, Any]) -> None:
    copied = summary["copied_checks"]
    w01_summary = report["summary"]
    guard_totals = w01_summary["unsupported_claim_guard_totals"]
    checks = [
        (summary["row_count"], 23, "W02 must cover exactly 23 W01 rows"),
        (summary["row_count"], w01_summary["row_count"], "row count must match W01 summary"),
        (summary["expected_outcome_drift_total"], 0, "expected-outcome drift must remain zero"),
        (summary["provenance_mismatch_total"], 0, "provenance mismatch total must remain zero"),
        (
            summary["factor_bearing_public_search_label_total"],
            0,
            "factor-bearing public-search labels must remain zero",
        ),
        (summary["provenance_label_counts"], copied["provenance_label_counts"], "label counts must copy from rows"),
        (summary["reason_code_counts"], copied["reason_code_counts"], "reason-code counts must copy from rows"),
        (
            summary["factor_bearing_row_total"],
            copied["factor_bearing_row_total"],
            "factor-bearing row total must copy from rows",
        ),
        (
            summary["factor_bearing_public_search_label_total"],
            copied["factor_bearing_public_search_label_total"],
            "factor-bearing public-search total must copy from rows",
        ),
        (
            guard_totals["factor_bearing_public_search_labels"],
            copied["factor_bearing_public_search_label_total"],
            "copied public-search guard total must match W01",
        ),
    ]
    for observed, expected, message in checks:
        if observed != expected:
            raise PackagingError(f"{message}: observed {observed!r}, expected {expected!r}")


def write_outputs() -> dict[str, Any]:
    report = load_json(W01_REPORT)
    rows = report["rows"]
    table = build_table(rows)
    summary = build_summary(report)
    validate_summary(summary, report)
    summary["verification_status"] = "passed"

    WORKSTREAM_DIR.mkdir(parents=True, exist_ok=True)
    TABLE_PATH.write_text(table, encoding="utf-8")
    write_json(SUMMARY_PATH, summary)
    return summary


def update_manifest(summary: dict[str, Any]) -> None:
    manifest = load_json(MANIFEST_PATH) if MANIFEST_PATH.is_file() else {"artifacts": []}
    artifacts = [entry for entry in manifest.get("artifacts", []) if entry.get("work_order_id") != summary["work_order_id"]]
    output_paths = [Path(__file__).resolve(), TABLE_PATH, SUMMARY_PATH]
    if RESULT_PATH.is_file():
        output_paths.append(RESULT_PATH)

    artifacts.append(
        {
            "work_order_id": summary["work_order_id"],
            "kind": "paper_provenance_table_packaging",
            "status": summary["verification_status"],
            "input_paths": [summary["input_report"]],
            "output_paths": [{"path": rel(path), "sha256": sha256_file(path)} for path in output_paths],
            "command_lines": summary["command_lines"],
            "row_counts": {
                "row_count": summary["row_count"],
                "source_row_counts": summary["source_row_counts"],
                "coverage_row_counts": summary["coverage_row_counts"],
            },
            "label_counts": summary["provenance_label_counts"],
            "reason_code_counts": summary["reason_code_counts"],
            "guard_totals": {
                "expected_outcome_drift_total": summary["expected_outcome_drift_total"],
                "provenance_mismatch_total": summary["provenance_mismatch_total"],
                "factor_bearing_row_total": summary["factor_bearing_row_total"],
                "factor_bearing_public_search_label_total": summary[
                    "factor_bearing_public_search_label_total"
                ],
                "discovery_permitted_rows": summary["discovery_permitted_rows"],
                "accepted_or_discovery_factor_bearing_public_search_labels": summary[
                    "accepted_or_discovery_factor_bearing_public_search_labels"
                ],
            },
            "paper_use_boundary": summary["paper_use_boundary"],
        }
    )
    manifest["artifacts"] = artifacts
    write_json(MANIFEST_PATH, manifest)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="write outputs and verify guard totals")
    parser.add_argument("--update-manifest", action="store_true", help="refresh the P102 artifact manifest entry")
    args = parser.parse_args()

    if not args.self_test:
        parser.error("--self-test is required")
    summary = write_outputs()
    if args.update_manifest:
        update_manifest(summary)
    print(
        "status=passed "
        f"row_count={summary['row_count']} "
        f"expected_outcome_drift_total={summary['expected_outcome_drift_total']} "
        f"provenance_mismatch_total={summary['provenance_mismatch_total']} "
        f"factor_bearing_public_search_label_total={summary['factor_bearing_public_search_label_total']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
