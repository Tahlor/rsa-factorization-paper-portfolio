#!/usr/bin/env python3
"""Deterministic P246 source-union audit over named local artifacts."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
from collections import Counter
from pathlib import Path
from typing import Any


WORK_ORDER_ID = "P246-W01-factor-certificate-source-union-audit"
PROBLEM_ID = "problem_246"
EXPECTED_VERDICT_COUNTS = {
    "public_discovery": 3,
    "rejected_endpoint_payload_missing": 3,
    "rejected_private_seeded_only": 6,
    "rejected_schema_invalid": 27,
    "rejected_unsupported_public_claim": 3,
}
EXPECTED_ROW_COUNT = 42
EXPECTED_P227_FAMILIES = {
    "public_discovery": "P216_factor_certificate_mutation_controls:public_discovery",
    "rejected_endpoint_payload_missing": "P216_factor_certificate_mutation_controls:rejected_endpoint_payload_missing",
    "rejected_private_seeded_only": "P216_factor_certificate_mutation_controls:rejected_private_seeded_only",
    "rejected_schema_invalid": "P216_factor_certificate_mutation_controls:rejected_schema_invalid",
    "rejected_unsupported_public_claim": "P216_factor_certificate_mutation_controls:rejected_unsupported_public_claim",
}
ROW_LABELS = {
    "positive_local_control",
    "payload_deleted",
    "private_control_only",
    "invalid_certificate_mutation",
    "unsupported_certificate_claim",
}
BUCKET_LABELS = set(EXPECTED_VERDICT_COUNTS)
CSV_FIELDS = [
    "record_type",
    "mutation_id",
    "source_fixture",
    "mutation_operator",
    "p216_verdict",
    "p232_verdict",
    "certificate_payload_present",
    "private_control_only",
    "public_control_only",
    "payload_deleted",
    "invalid_certificate_mutation",
    "unsupported_certificate_claim",
    "row_level_permission",
    "row_label",
    "p224_before_constructor",
    "p224_after_constructors",
    "p224_after_verdict",
    "bucket_verdict",
    "represented_source_count",
    "p227_family",
    "p227_allowed_control_count",
    "p227_denied_row_count",
    "p236_bucket_id",
    "p236_mapped_constructors",
    "p236_schema_verdict",
    "fail_closed_reason",
    "evidence_paths",
]


def repo_root() -> Path:
    return Path(__file__).resolve().parents[3]


ROOT = repo_root()
PROBLEM_DIR = ROOT / "problem_246_factor_certificate_mutation_source_union_audit"
WORKSTREAM_DIR = PROBLEM_DIR / "workstreams" / WORK_ORDER_ID
REPORT_OUT = WORKSTREAM_DIR / "p246_factor_certificate_source_union_audit_report.json"
TABLE_OUT = WORKSTREAM_DIR / "p246_factor_certificate_source_union_audit_table.csv"
CHECKER_OUT = WORKSTREAM_DIR / "p246_factor_certificate_source_union_audit.py"
RESULT_OUT = WORKSTREAM_DIR / "RESULT.md"
MANIFEST_PATH = PROBLEM_DIR / "artifacts" / "manifest.json"

INPUTS = {
    "p216_report": ROOT / "problem_216_factor_certificate_public_private_control_mutation_suite/workstreams/P216-W01-factor-certificate-control-mutation-suite/mutation_suite_report.json",
    "p216_table": ROOT / "problem_216_factor_certificate_public_private_control_mutation_suite/workstreams/P216-W01-factor-certificate-control-mutation-suite/mutation_table.csv",
    "p232_report": ROOT / "problem_232_factor_certificate_mutation_lean_guard/workstreams/P232-W01-factor-certificate-mutation-lean-guard/mutation_guard_report.json",
    "p232_table": ROOT / "problem_232_factor_certificate_mutation_lean_guard/workstreams/P232-W01-factor-certificate-mutation-lean-guard/mutation_verdict_table.csv",
    "p227_report": ROOT / "problem_227_cross_family_endpoint_evidence_triage_refresh/workstreams/P227-W01-cross-family-endpoint-evidence-refresh-matrix/p227_cross_family_endpoint_evidence_refresh_report.json",
    "p227_table": ROOT / "problem_227_cross_family_endpoint_evidence_triage_refresh/workstreams/P227-W01-cross-family-endpoint-evidence-refresh-matrix/p227_cross_family_endpoint_evidence_refresh_matrix.csv",
    "p236_report": ROOT / "problem_236_cross_family_endpoint_schema_lean_core/workstreams/P236-W01-cross-family-endpoint-schema-lean-core/p236_endpoint_schema_report.json",
    "p236_table": ROOT / "problem_236_cross_family_endpoint_schema_lean_core/workstreams/P236-W01-cross-family-endpoint-schema-lean-core/p236_constructor_table.csv",
    "p224_report": ROOT / "problem_224_endpoint_payload_deletion_monotonicity_formal_barrier/workstreams/P224-W01-endpoint-payload-deletion-monotonicity/p224_endpoint_payload_deletion_monotonicity_report.json",
    "p224_table": ROOT / "problem_224_endpoint_payload_deletion_monotonicity_formal_barrier/workstreams/P224-W01-endpoint-payload-deletion-monotonicity/p224_endpoint_payload_deletion_monotonicity_table.csv",
}


class AuditError(RuntimeError):
    pass


def rel(path: Path) -> str:
    return path.resolve().relative_to(ROOT).as_posix()


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_json(path: Path) -> Any:
    if not path.exists():
        raise AuditError(f"missing input: {rel(path)}")
    try:
        return json.loads(path.read_text())
    except json.JSONDecodeError as exc:
        raise AuditError(f"invalid JSON in {rel(path)}: {exc}") from exc


def load_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        raise AuditError(f"missing input: {rel(path)}")
    try:
        with path.open(newline="") as handle:
            return list(csv.DictReader(handle))
    except csv.Error as exc:
        raise AuditError(f"invalid CSV in {rel(path)}: {exc}") from exc


def require_zero_mapping(name: str, mapping: dict[str, Any]) -> None:
    nonzero = {key: value for key, value in mapping.items() if value != 0}
    if nonzero:
        raise AuditError(f"{name} has nonzero totals: {nonzero}")


def require_counts(name: str, observed: dict[str, Any], expected: dict[str, int]) -> None:
    if observed != expected:
        raise AuditError(f"{name} count drift: observed={observed} expected={expected}")


def require_unique_key(rows: list[dict[str, Any]], key: str, name: str) -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    duplicates: list[str] = []
    for row in rows:
        value = str(row.get(key, ""))
        if not value:
            raise AuditError(f"{name} has row without {key}")
        if value in result:
            duplicates.append(value)
        result[value] = row
    if duplicates:
        raise AuditError(f"{name} duplicate {key}: {duplicates}")
    return result


def bool_text(value: Any) -> str:
    return "true" if value is True or value == "True" else "false"


def row_label(row: dict[str, Any], p224_row: dict[str, Any] | None) -> str:
    verdict = row["final_verdict"]
    if verdict == "public_discovery":
        return "positive_local_control"
    if verdict == "rejected_endpoint_payload_missing":
        return "payload_deleted"
    if verdict == "rejected_private_seeded_only":
        return "private_control_only"
    if verdict == "rejected_schema_invalid":
        return "invalid_certificate_mutation"
    if verdict == "rejected_unsupported_public_claim":
        return "unsupported_certificate_claim"
    raise AuditError(f"unknown P216 verdict: {verdict}")


def p216_rows_from_report(report: dict[str, Any], table_rows: list[dict[str, str]]) -> list[dict[str, Any]]:
    rows = report.get("mutation_rows")
    if not isinstance(rows, list):
        raise AuditError("P216 report missing mutation_rows")
    if len(rows) != EXPECTED_ROW_COUNT:
        raise AuditError(f"P216 mutation_rows count drift: {len(rows)}")
    if len(table_rows) != EXPECTED_ROW_COUNT:
        raise AuditError(f"P216 mutation_table count drift: {len(table_rows)}")
    report_by_id = require_unique_key(rows, "mutation_id", "P216 report")
    table_by_id = require_unique_key(table_rows, "mutation_id", "P216 table")
    if set(report_by_id) != set(table_by_id):
        raise AuditError("P216 report/table mutation_id drift")
    for mutation_id, row in report_by_id.items():
        table_row = table_by_id[mutation_id]
        for field in ("source_fixture", "mutation_operator", "final_verdict"):
            if str(row.get(field)) != str(table_row.get(field)):
                raise AuditError(f"P216 report/table field drift for {mutation_id}.{field}")
    return [report_by_id[key] for key in sorted(report_by_id)]


def p232_rows_from_table(report: dict[str, Any], table_rows: list[dict[str, str]]) -> dict[str, dict[str, str]]:
    if report.get("status") != "passed":
        raise AuditError(f"P232 unexpected status: {report.get('status')}")
    if report.get("mutation_count") != EXPECTED_ROW_COUNT:
        raise AuditError(f"P232 mutation count drift: {report.get('mutation_count')}")
    if len(table_rows) != EXPECTED_ROW_COUNT:
        raise AuditError(f"P232 mutation_verdict_table count drift: {len(table_rows)}")
    return require_unique_key(table_rows, "mutation_id", "P232 table")


def p224_rows_by_mutation(report: dict[str, Any], table_rows: list[dict[str, str]]) -> dict[str, dict[str, Any]]:
    summary = report.get("summary", {})
    if summary.get("row_counts_by_predecessor", {}).get("P216") != EXPECTED_ROW_COUNT:
        raise AuditError("P224 P216 row-count compatibility failed")
    if summary.get("source_record_counts_by_predecessor", {}).get("P216") != EXPECTED_ROW_COUNT:
        raise AuditError("P224 P216 source-record compatibility failed")
    if summary.get("invented_join_markers") != []:
        raise AuditError("P224 invented_join_markers is nonempty")
    if summary.get("unsupported_endpoint_promotions") != []:
        raise AuditError("P224 unsupported_endpoint_promotions is nonempty")
    report_rows = [
        row for row in report.get("rows", [])
        if row.get("source_problem") == "P216"
    ]
    csv_rows = [
        row for row in table_rows
        if row.get("source_problem") == "P216"
    ]
    if len(report_rows) != EXPECTED_ROW_COUNT or len(csv_rows) != EXPECTED_ROW_COUNT:
        raise AuditError(f"P224 P216 row count drift: report={len(report_rows)} csv={len(csv_rows)}")
    by_id = require_unique_key(report_rows, "source_row_id_or_bucket_id", "P224 report P216 rows")
    csv_by_id = require_unique_key(csv_rows, "source_row_id_or_bucket_id", "P224 table P216 rows")
    if set(by_id) != set(csv_by_id):
        raise AuditError("P224 report/table P216 row-key drift")
    if not all(key.startswith("mut_") for key in by_id):
        raise AuditError("P224 P216 rows lack deterministic mutation row keys")
    return by_id


def p227_buckets(report: dict[str, Any], table_rows: list[dict[str, str]]) -> dict[str, dict[str, Any]]:
    if report.get("source_counts", {}).get("P216_mutation_rows") != EXPECTED_ROW_COUNT:
        raise AuditError("P227 source_counts P216 drift")
    require_zero_mapping("P227 aggregate_guard_totals.P216", report.get("aggregate_guard_totals", {}).get("P216", {}))
    if report.get("unsupported_factor_claim_promoted_count") != 0:
        raise AuditError("P227 unsupported_factor_claim_promoted_count is nonzero")
    matrix = report.get("matrix")
    if not isinstance(matrix, list):
        raise AuditError("P227 report missing matrix")
    by_verdict: dict[str, dict[str, Any]] = {}
    for verdict, family in EXPECTED_P227_FAMILIES.items():
        matches = [row for row in matrix if row.get("family") == family]
        if len(matches) != 1:
            raise AuditError(f"P227 expected one bucket for {family}, found {len(matches)}")
        row = matches[0]
        count = int(row.get("source_row_count", -1))
        if count != EXPECTED_VERDICT_COUNTS[verdict]:
            raise AuditError(f"P227 {verdict} source count drift: {count}")
        if row.get("allowed_control_count", 0) + row.get("denied_row_count", 0) != count:
            raise AuditError(f"P227 {verdict} represented count does not sum to source count")
        require_zero_mapping(f"P227 {verdict} mutation_guard_totals", row.get("mutation_guard_totals", {}))
        by_verdict[verdict] = row
    csv_p216 = [row for row in table_rows if row.get("family", "").startswith("P216_factor_certificate_mutation_controls:")]
    if len(csv_p216) != 5:
        raise AuditError(f"P227 CSV P216 bucket count drift: {len(csv_p216)}")
    return by_verdict


def p236_p227_buckets(report: dict[str, Any], table_rows: list[dict[str, str]]) -> dict[str, dict[str, str]]:
    if report.get("status") != "passed":
        raise AuditError(f"P236 unexpected status: {report.get('status')}")
    summary = report.get("summary", {})
    if summary.get("unsupported_public_factor_promotions") != []:
        raise AuditError("P236 unsupported_public_factor_promotions is nonempty")
    if summary.get("denied_buckets_with_accepted_constructor") != []:
        raise AuditError("P236 denied_buckets_with_accepted_constructor is nonempty")
    buckets: dict[str, dict[str, str]] = {}
    for row in table_rows:
        if row.get("predecessor_artifact") != "P227" or row.get("source_problem") != "P216":
            continue
        label = row.get("source_label_or_verdict", "").split(";", 1)[0]
        prefix = "P216_factor_certificate_mutation_controls:"
        if not label.startswith(prefix):
            raise AuditError(f"P236 P227/P216 bucket has unknown source label: {label}")
        verdict = label[len(prefix):]
        if verdict in buckets:
            raise AuditError(f"P236 duplicate P227/P216 bucket: {verdict}")
        buckets[verdict] = row
    if set(buckets) != BUCKET_LABELS:
        raise AuditError(f"P236 P227/P216 bucket vocabulary drift: {sorted(buckets)}")
    for verdict, expected_count in EXPECTED_VERDICT_COUNTS.items():
        row = buckets[verdict]
        for field in ("represented_source_record_count", "represented_source_row_count"):
            if int(row[field]) != expected_count:
                raise AuditError(f"P236 {verdict} {field} drift: {row[field]}")
        schema_verdict = row["p236_schema_verdict"]
        if verdict == "public_discovery":
            if schema_verdict != "schema_supported" or row["mapped_p236_constructors"] != "endpoint_payload_present":
                raise AuditError("P236 public_discovery bucket is not endpoint_payload_present/schema_supported")
        else:
            if schema_verdict != "schema_denied":
                raise AuditError(f"P236 denied mutation bucket is schema-supported: {verdict}")
            if not row["fail_closed_reason"]:
                raise AuditError(f"P236 denied mutation bucket lacks fail_closed_reason: {verdict}")
    return buckets


def build_audit() -> tuple[dict[str, Any], str]:
    p216_report = load_json(INPUTS["p216_report"])
    p216_table = load_csv(INPUTS["p216_table"])
    p232_report = load_json(INPUTS["p232_report"])
    p232_table = load_csv(INPUTS["p232_table"])
    p227_report = load_json(INPUTS["p227_report"])
    p227_table = load_csv(INPUTS["p227_table"])
    p236_report = load_json(INPUTS["p236_report"])
    p236_table = load_csv(INPUTS["p236_table"])
    p224_report = load_json(INPUTS["p224_report"])
    p224_table = load_csv(INPUTS["p224_table"])

    require_counts("P216 verdict_counts", p216_report.get("verdict_counts", {}), EXPECTED_VERDICT_COUNTS)
    require_counts("P232 verdict_counts", p232_report.get("verdict_counts", {}), EXPECTED_VERDICT_COUNTS)
    if p216_report.get("mutation_count") != EXPECTED_ROW_COUNT:
        raise AuditError(f"P216 mutation_count drift: {p216_report.get('mutation_count')}")
    require_zero_mapping("P216 guard_totals", p216_report.get("guard_totals", {}))
    require_zero_mapping("P232 guard_totals", p232_report.get("guard_totals", {}))
    require_zero_mapping("P232 computed_p232_guard_totals", p232_report.get("computed_p232_guard_totals", {}))

    p216_rows = p216_rows_from_report(p216_report, p216_table)
    p232_by_id = p232_rows_from_table(p232_report, p232_table)
    p224_by_id = p224_rows_by_mutation(p224_report, p224_table)
    p227_by_verdict = p227_buckets(p227_report, p227_table)
    p236_by_verdict = p236_p227_buckets(p236_report, p236_table)

    p216_ids = {row["mutation_id"] for row in p216_rows}
    if p216_ids != set(p232_by_id):
        raise AuditError("P216/P232 mutation_id set drift")
    if p216_ids != set(p224_by_id):
        raise AuditError("P216/P224 mutation_id set drift")

    csv_rows: list[dict[str, str]] = []
    row_label_counts: Counter[str] = Counter()
    row_permission_counts: Counter[str] = Counter()
    p224_after_counts: Counter[str] = Counter()
    unmapped_labels: list[str] = []
    schema_supported_denied_rows = 0
    public_control_without_payload_supported = 0

    for p216_row in p216_rows:
        mutation_id = p216_row["mutation_id"]
        p232_row = p232_by_id[mutation_id]
        p224_row = p224_by_id[mutation_id]
        if p216_row["final_verdict"] != p232_row["final_verdict"]:
            raise AuditError(f"P216/P232 verdict drift for {mutation_id}")
        label = row_label(p216_row, p224_row)
        if label not in ROW_LABELS:
            unmapped_labels.append(label)
        row_label_counts[label] += 1
        p224_after = p224_row.get("remaining_constructors_after_deletion", [])
        if isinstance(p224_after, str):
            p224_after_list = [p224_after]
        else:
            p224_after_list = list(p224_after)
        p224_after_counts.update(p224_after_list)
        certificate_payload_present = bool(p216_row["endpoint_payload_present"])
        public_control_only = bool(p216_row["public_discovery_present"])
        if label != "positive_local_control" and p236_by_verdict[p216_row["final_verdict"]]["p236_schema_verdict"] == "schema_supported":
            schema_supported_denied_rows += 1
        if public_control_only and not certificate_payload_present and p236_by_verdict[p216_row["final_verdict"]]["p236_schema_verdict"] == "schema_supported":
            public_control_without_payload_supported += 1
        permission = "allowed_positive_local_control" if label == "positive_local_control" else "denied"
        row_permission_counts[permission] += 1
        csv_rows.append({
            "record_type": "row",
            "mutation_id": mutation_id,
            "source_fixture": str(p216_row["source_fixture"]),
            "mutation_operator": str(p216_row["mutation_operator"]),
            "p216_verdict": str(p216_row["final_verdict"]),
            "p232_verdict": str(p232_row["final_verdict"]),
            "certificate_payload_present": bool_text(certificate_payload_present),
            "private_control_only": bool_text(label == "private_control_only"),
            "public_control_only": bool_text(public_control_only),
            "payload_deleted": bool_text(label == "payload_deleted"),
            "invalid_certificate_mutation": bool_text(label == "invalid_certificate_mutation"),
            "unsupported_certificate_claim": bool_text(label == "unsupported_certificate_claim"),
            "row_level_permission": permission,
            "row_label": label,
            "p224_before_constructor": str(p224_row["retained_endpoint_constructor_before_deletion"]),
            "p224_after_constructors": "|".join(p224_after_list),
            "p224_after_verdict": str(p224_row["support_verdict_after_deletion"]),
            "bucket_verdict": "",
            "represented_source_count": "",
            "p227_family": "",
            "p227_allowed_control_count": "",
            "p227_denied_row_count": "",
            "p236_bucket_id": "",
            "p236_mapped_constructors": "",
            "p236_schema_verdict": "",
            "fail_closed_reason": "",
            "evidence_paths": ";".join(p216_row.get("evidence_paths", [])),
        })

    bucket_rows: list[dict[str, Any]] = []
    p236_schema_counts: Counter[str] = Counter()
    zero_schema_supported_for_denied_buckets = 0
    for verdict in sorted(EXPECTED_VERDICT_COUNTS):
        p227_row = p227_by_verdict[verdict]
        p236_row = p236_by_verdict[verdict]
        represented_count = int(p236_row["represented_source_record_count"])
        p236_schema_counts[p236_row["p236_schema_verdict"]] += represented_count
        is_denied_verdict = verdict != "public_discovery"
        if is_denied_verdict and p236_row["p236_schema_verdict"] == "schema_supported":
            zero_schema_supported_for_denied_buckets += represented_count
        bucket = {
            "bucket_verdict": verdict,
            "represented_source_count": represented_count,
            "p227_family": p227_row["family"],
            "p227_allowed_control_count": int(p227_row["allowed_control_count"]),
            "p227_denied_row_count": int(p227_row["denied_row_count"]),
            "p236_bucket_id": p236_row["p236_bucket_id"],
            "p236_mapped_constructors": p236_row["mapped_p236_constructors"],
            "p236_schema_verdict": p236_row["p236_schema_verdict"],
            "fail_closed_reason": p236_row["fail_closed_reason"],
            "evidence_paths": p236_row["evidence_path"],
        }
        bucket_rows.append(bucket)
        csv_rows.append({
            "record_type": "bucket",
            "mutation_id": "",
            "source_fixture": "",
            "mutation_operator": "",
            "p216_verdict": "",
            "p232_verdict": "",
            "certificate_payload_present": "",
            "private_control_only": "",
            "public_control_only": "",
            "payload_deleted": "",
            "invalid_certificate_mutation": "",
            "unsupported_certificate_claim": "",
            "row_level_permission": "",
            "row_label": "",
            "p224_before_constructor": "",
            "p224_after_constructors": "",
            "p224_after_verdict": "",
            "bucket_verdict": verdict,
            "represented_source_count": str(represented_count),
            "p227_family": p227_row["family"],
            "p227_allowed_control_count": str(p227_row["allowed_control_count"]),
            "p227_denied_row_count": str(p227_row["denied_row_count"]),
            "p236_bucket_id": p236_row["p236_bucket_id"],
            "p236_mapped_constructors": p236_row["mapped_p236_constructors"],
            "p236_schema_verdict": p236_row["p236_schema_verdict"],
            "fail_closed_reason": p236_row["fail_closed_reason"],
            "evidence_paths": p236_row["evidence_path"],
        })

    p216_verdict_counts = Counter(row["final_verdict"] for row in p216_rows)
    p232_verdict_counts = Counter(row["final_verdict"] for row in p232_by_id.values())
    p227_count_drift = {
        verdict: int(p227_by_verdict[verdict]["source_row_count"]) - EXPECTED_VERDICT_COUNTS[verdict]
        for verdict in EXPECTED_VERDICT_COUNTS
    }
    p236_count_drift = {
        verdict: int(p236_by_verdict[verdict]["represented_source_record_count"]) - EXPECTED_VERDICT_COUNTS[verdict]
        for verdict in EXPECTED_VERDICT_COUNTS
    }
    drift_counters = {
        "p216_p232_row_count_drift": len(p216_rows) - len(p232_by_id),
        "p216_p232_mutation_id_symmetric_difference": len(p216_ids.symmetric_difference(set(p232_by_id))),
        "p224_p216_row_count_drift": len(p224_by_id) - EXPECTED_ROW_COUNT,
        "p227_p216_bucket_represented_count_drift_total": sum(abs(value) for value in p227_count_drift.values()),
        "p236_p227_bucket_represented_count_drift_total": sum(abs(value) for value in p236_count_drift.values()),
        "unmapped_certificate_labels": len(unmapped_labels),
        "schema_supported_denied_row_count": schema_supported_denied_rows,
        "schema_supported_denied_bucket_record_count": zero_schema_supported_for_denied_buckets,
        "schema_supported_public_control_without_payload_count": public_control_without_payload_supported,
        "p224_invented_join_markers": len(p224_report["summary"]["invented_join_markers"]),
        "p224_unsupported_endpoint_promotions": len(p224_report["summary"]["unsupported_endpoint_promotions"]),
        "p227_unsupported_factor_claim_promoted_count": int(p227_report["unsupported_factor_claim_promoted_count"]),
        "p236_unsupported_public_factor_promotions": len(p236_report["summary"]["unsupported_public_factor_promotions"]),
    }
    nonzero_drift = {key: value for key, value in drift_counters.items() if value != 0}
    if nonzero_drift:
        raise AuditError(f"nonzero drift counters: {nonzero_drift}")

    csv_text = render_csv(csv_rows)
    report = {
        "schema": "p246_factor_certificate_source_union_audit_v1",
        "problem_id": PROBLEM_ID,
        "work_order_id": WORK_ORDER_ID,
        "status": "passed",
        "generated_at": "deterministic_no_runtime_timestamp",
        "claim_boundary": "Finite CPU-local source-union audit over named P216/P224/P227/P232/P236 predecessor artifacts only; no new factorization, factor discovery, relation generation, row join, asymptotic improvement, or practical RSA break is claimed.",
        "granularity_boundary": "P216 and P232 are reconciled at mutation_id row level. P227 and P236 are reconciled only at their P216 verdict-bucket granularity. P224 exposes deterministic P216 mutation row keys and is used for source-count and endpoint-payload deletion vocabulary compatibility.",
        "input_paths": {name: rel(path) for name, path in INPUTS.items()},
        "source_digests": {name: sha256(path) for name, path in INPUTS.items()},
        "output_paths": {
            "checker": rel(CHECKER_OUT),
            "report": rel(REPORT_OUT),
            "audit_table": rel(TABLE_OUT),
            "result": rel(RESULT_OUT),
        },
        "row_counts": {
            "row_level_records": len(p216_rows),
            "bucket_level_records": len(bucket_rows),
            "csv_records_total": len(csv_rows),
        },
        "verdict_counts": {
            "p216": dict(sorted(p216_verdict_counts.items())),
            "p232": dict(sorted(p232_verdict_counts.items())),
        },
        "row_label_counts": dict(sorted(row_label_counts.items())),
        "row_level_permission_counts": dict(sorted(row_permission_counts.items())),
        "p224_compatibility": {
            "p216_source_rows": len(p224_by_id),
            "represented_source_records": sum(int(row["source_record_count"]) for row in p224_by_id.values()),
            "deterministic_row_keys_exposed": True,
            "row_join_limitation": "P224 exposes P216 mutation row keys for this source, but no row-level joins are inferred for P227/P236 aggregate buckets.",
            "remaining_constructor_counts": dict(sorted(p224_after_counts.items())),
            "invented_join_markers": [],
            "unsupported_endpoint_promotions": [],
        },
        "bucket_rows": bucket_rows,
        "p236_schema_record_counts_for_p216_p227_buckets": dict(sorted(p236_schema_counts.items())),
        "drift_counters": drift_counters,
        "self_test": {
            "exact_source_counts": "passed",
            "closed_row_label_vocabulary": sorted(ROW_LABELS),
            "closed_bucket_label_vocabulary": sorted(BUCKET_LABELS),
            "json_csv_parseability": "checked_after_write",
            "deterministic_output": "checked_by_self_test_mode",
            "manifest_consistency": "checked_when_update_manifest_is_used",
        },
        "lean_theorem_names_cited_from_predecessors": {
            "p232": p232_report.get("lean_guard", {}).get("theorem_names", []),
            "p236": p236_report.get("lean", {}).get("theorem_names", []),
        },
    }
    return report, csv_text


def render_json(data: dict[str, Any]) -> str:
    return json.dumps(data, indent=2, sort_keys=True) + "\n"


def render_csv(rows: list[dict[str, str]]) -> str:
    handle = io.StringIO()
    writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS, lineterminator="\n")
    writer.writeheader()
    for row in rows:
        writer.writerow(row)
    return handle.getvalue()


def write_outputs(report: dict[str, Any], csv_text: str) -> None:
    WORKSTREAM_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_OUT.write_text(render_json(report))
    TABLE_OUT.write_text(csv_text)
    json.loads(REPORT_OUT.read_text())
    parsed_rows = list(csv.DictReader(io.StringIO(TABLE_OUT.read_text())))
    if len(parsed_rows) != report["row_counts"]["csv_records_total"]:
        raise AuditError("written CSV parseability row-count check failed")


def build_manifest_entry(report: dict[str, Any]) -> dict[str, Any]:
    return {
        "id": WORK_ORDER_ID,
        "kind": "source_union_audit",
        "status": "passed",
        "workstream": rel(WORKSTREAM_DIR),
        "commands": [
            f"python3 {rel(Path(__file__).resolve())} --self-test",
            f"python3 {rel(Path(__file__).resolve())} --self-test --update-manifest",
        ],
        "inputs": {
            name: {"path": rel(path), "sha256": digest}
            for name, (path, digest) in sorted(
                (name, (INPUTS[name], report["source_digests"][name])) for name in INPUTS
            )
        },
        "outputs": {
            "checker": {"path": rel(CHECKER_OUT), "sha256": sha256(CHECKER_OUT)},
            "report": {"path": rel(REPORT_OUT), "sha256": sha256(REPORT_OUT)},
            "audit_table": {"path": rel(TABLE_OUT), "sha256": sha256(TABLE_OUT)},
            "result": {"path": rel(RESULT_OUT), "sha256": sha256(RESULT_OUT)},
        },
        "row_counts": report["row_counts"],
        "bucket_counts": {"p216_p227_p236_buckets": len(report["bucket_rows"])},
        "verdict_counts": report["verdict_counts"],
        "schema_counts": report["p236_schema_record_counts_for_p216_p227_buckets"],
        "drift_counters": report["drift_counters"],
        "duplicate_or_supersession_check": {
            "supersedes_existing_p246_artifact": False,
            "duplicate_complete_source_union_audit_found": False,
            "basis": "P246 artifacts manifest had no prior W01 source-union audit entry before this update.",
        },
    }


def update_manifest(report: dict[str, Any]) -> None:
    if MANIFEST_PATH.exists():
        manifest = load_json(MANIFEST_PATH)
    else:
        manifest = {"problem": PROBLEM_ID, "artifacts": []}
    artifacts = manifest.setdefault("artifacts", [])
    if not isinstance(artifacts, list):
        raise AuditError("P246 manifest artifacts field is not a list")
    entry = build_manifest_entry(report)
    replaced = False
    for idx, artifact in enumerate(artifacts):
        if artifact.get("id") == WORK_ORDER_ID:
            artifacts[idx] = entry
            replaced = True
            break
    if not replaced:
        artifacts.append(entry)
    manifest["problem"] = PROBLEM_ID
    manifest.setdefault("created_at", "2026-05-23T07:47:36Z")
    MANIFEST_PATH.write_text(render_json(manifest))
    reloaded = load_json(MANIFEST_PATH)
    matches = [artifact for artifact in reloaded["artifacts"] if artifact.get("id") == WORK_ORDER_ID]
    if len(matches) != 1:
        raise AuditError("manifest consistency failed: W01 entry count is not one")
    for output in matches[0]["outputs"].values():
        path = ROOT / output["path"]
        if sha256(path) != output["sha256"]:
            raise AuditError(f"manifest digest mismatch for {output['path']}")


def self_test(update_manifest_flag: bool) -> dict[str, Any]:
    first_report, first_csv = build_audit()
    second_report, second_csv = build_audit()
    if render_json(first_report) != render_json(second_report) or first_csv != second_csv:
        raise AuditError("deterministic output check failed")
    write_outputs(first_report, first_csv)
    if update_manifest_flag:
        update_manifest(first_report)
    return first_report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="run fail-closed audit checks before writing outputs")
    parser.add_argument("--update-manifest", action="store_true", help="update P246 artifacts/manifest.json after writing outputs")
    args = parser.parse_args()
    try:
        if args.self_test:
            report = self_test(args.update_manifest)
        else:
            report, csv_text = build_audit()
            write_outputs(report, csv_text)
            if args.update_manifest:
                update_manifest(report)
        print(f"P246 W01 audit passed: rows={report['row_counts']['row_level_records']} buckets={report['row_counts']['bucket_level_records']}")
        print(f"report={rel(REPORT_OUT)}")
        print(f"table={rel(TABLE_OUT)}")
        if args.update_manifest:
            print(f"manifest={rel(MANIFEST_PATH)}")
        return 0
    except AuditError as exc:
        print(f"P246 W01 audit failed: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
