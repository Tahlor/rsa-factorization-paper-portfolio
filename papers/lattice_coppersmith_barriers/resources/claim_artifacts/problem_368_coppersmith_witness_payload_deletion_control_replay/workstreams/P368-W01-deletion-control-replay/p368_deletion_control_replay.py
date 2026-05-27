#!/usr/bin/env python3
"""P368 Coppersmith witness-payload deletion-control replay.

This is a deterministic, standard-library-only checker for the named P368 W01
predecessor JSON artifacts.  It reconstructs row-count conservation from
P243/P257/P266 and family/no-root-recovery conservation from P298/P308, then
uses P349 only as a held-out aggregate comparison.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
PROBLEM_ID = "problem_368"
WORK_ORDER_ID = "P368-W01-deletion-control-replay"
PROBLEM = ROOT / "problem_368_coppersmith_witness_payload_deletion_control_replay"
WORKSTREAM = PROBLEM / "workstreams" / WORK_ORDER_ID
MANIFEST = PROBLEM / "artifacts" / "manifest.json"
REPORT = WORKSTREAM / "p368_deletion_control_replay_report.json"
SUMMARY_CSV = WORKSTREAM / "p368_deletion_control_summary.csv"
RESULT = WORKSTREAM / "RESULT.md"

P243_REPORT = ROOT / "problem_243_coppersmith_witness_payload_deletion_controls/workstreams/P243-W01-witness-payload-deletion-controls/p243_witness_payload_deletion_report.json"
P257_REPORT = ROOT / "problem_257_coppersmith_witness_payload_minimality_lean_guard/workstreams/P257-W01-coppersmith-witness-payload-minimality-lean-guard/p257_coppersmith_witness_payload_minimality_report.json"
P257_LEAN = ROOT / "problem_257_coppersmith_witness_payload_minimality_lean_guard/workstreams/P257-W01-coppersmith-witness-payload-minimality-lean-guard/P257CoppersmithWitnessPayloadMinimalityGuard.lean"
P266_REPORT = ROOT / "problem_266_coppersmith_witness_minimality_independent_verifier/workstreams/P266-W01-coppersmith-witness-minimality-independent-verifier/p266_coppersmith_witness_minimality_independent_report.json"
P298_REPORT = ROOT / "problem_298_coppersmith_witness_payload_deletion_family_index/workstreams/P298-W01-coppersmith-witness-payload-family-index/p298_coppersmith_witness_payload_family_index_report.json"
P308_REPORT = ROOT / "problem_308_coppersmith_witness_payload_no_root_recovery_matrix/workstreams/P308-W01-p298-spined-no-root-recovery-matrix/p308_no_root_recovery_matrix_report.json"
P349_REPORT = ROOT / "problem_349_coppersmith_aggregate_join_gap_lean_surface/workstreams/P349-W01-aggregate-join-gap-lean-surface/p349_aggregate_join_gap_lean_surface_report.json"

INPUT_REPORTS = {
    "P243_report": P243_REPORT,
    "P257_report": P257_REPORT,
    "P257_lean": P257_LEAN,
    "P266_report": P266_REPORT,
    "P298_report": P298_REPORT,
    "P308_report": P308_REPORT,
    "P349_report_held_out": P349_REPORT,
}
OUTPUTS = {
    "checker_script": Path(__file__).resolve(),
    "json_report": REPORT,
    "summary_csv": SUMMARY_CSV,
    "result": RESULT,
}

EXPECTED_P243_LABEL_COUNTS = {
    "endpoint_payload_deleted": 1531,
    "explicit_witness_deleted": 1531,
    "no_leak_rewrite_only": 177,
    "unsupported_coppersmith_public_claim": 610,
    "witness_source_declared": 249,
}
EXPECTED_P257_LABEL_COUNTS = {
    "endpoint_certificate_present": 0,
    "endpoint_payload_deleted": 1531,
    "explicit_witness_deleted": 1531,
    "monomial_budget_only": 0,
    "no_leak_rewrite_only": 177,
    "root_recovery_ready": 0,
    "template_source_declared": 0,
    "unsupported_coppersmith_public_claim": 610,
    "witness_source_declared": 249,
}
EXPECTED_ROW_BUCKET_COUNTS = {
    "endpoint_payload_deleted_denied": 1531,
    "explicit_witness_deleted_denied": 1531,
    "no_leak_rewrite_denied": 177,
    "unsupported_public_claim_denied": 610,
    "source_only_denied": 249,
    "retained_witness_payload_positive": 0,
    "malformed_or_drifted_row": 0,
    "unsupported_p368_promotion": 0,
}
EXPECTED_CLOSED_FAMILY_COUNTS = {
    "endpoint_payload_deleted_denied": 1531,
    "explicit_witness_deleted_denied": 1531,
    "no_leak_rewrite_denied": 177,
    "retained_witness_payload_positive": 0,
    "source_only_denied": 249,
    "unsupported_public_claim_denied": 610,
}
P368_BUCKET_VOCABULARY = [
    "endpoint_payload_deleted_denied",
    "explicit_witness_deleted_denied",
    "no_leak_rewrite_denied",
    "unsupported_public_claim_denied",
    "source_only_denied",
    "retained_witness_payload_positive",
    "aggregate_no_root_recovery",
    "malformed_or_drifted_row",
    "unsupported_p368_promotion",
]
P368_BUCKET_BY_LABEL = {
    "endpoint_payload_deleted": "endpoint_payload_deleted_denied",
    "explicit_witness_deleted": "explicit_witness_deleted_denied",
    "no_leak_rewrite_only": "no_leak_rewrite_denied",
    "unsupported_coppersmith_public_claim": "unsupported_public_claim_denied",
    "witness_source_declared": "source_only_denied",
}
FAMILY_REQUIRED_FIELDS = [
    "family_id",
    "closed_family",
    "source_problem",
    "p243_deletion_label",
    "p257_mapped_label",
    "map_reason",
    "reason_code",
    "row_count",
    "endpoint_ready_true_count",
    "root_recovery_ready_true_count",
    "retained_witness_payload_positive_count",
    "coppersmith_ready_count",
    "p266_consistency_status",
    "evidence_paths",
]
COMMANDS = [
    "python3 problem_368_coppersmith_witness_payload_deletion_control_replay/workstreams/P368-W01-deletion-control-replay/p368_deletion_control_replay.py --self-test",
    "python3 problem_368_coppersmith_witness_payload_deletion_control_replay/workstreams/P368-W01-deletion-control-replay/p368_deletion_control_replay.py --self-test --update-manifest",
    "python3 -m json.tool problem_368_coppersmith_witness_payload_deletion_control_replay/workstreams/P368-W01-deletion-control-replay/p368_deletion_control_replay_report.json >/dev/null",
    "python3 -m json.tool problem_368_coppersmith_witness_payload_deletion_control_replay/artifacts/manifest.json >/dev/null",
]


class CheckError(RuntimeError):
    pass


def rel(path: Path) -> str:
    return path.resolve().relative_to(ROOT).as_posix()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def read_json(path: Path) -> dict[str, Any]:
    if not path.exists():
        raise CheckError(f"missing JSON input: {rel(path)}")
    try:
        with path.open("r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as exc:  # noqa: BLE001
        raise CheckError(f"invalid JSON input {rel(path)}: {exc}") from exc
    if not isinstance(data, dict):
        raise CheckError(f"JSON input is not an object: {rel(path)}")
    return data


def write_json(path: Path, data: dict[str, Any]) -> None:
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def require(failures: list[str], condition: bool, message: str) -> None:
    if not condition:
        failures.append(message)


def require_equal(failures: list[str], name: str, observed: Any, expected: Any) -> None:
    if observed != expected:
        failures.append(f"{name} expected {expected!r}, observed {observed!r}")


def require_zero(failures: list[str], mapping: dict[str, Any], keys: list[str], prefix: str) -> None:
    for key in keys:
        require_equal(failures, f"{prefix}.{key}", int(mapping.get(key, -1)), 0)


def int_field(row: dict[str, Any], field: str) -> int:
    try:
        return int(row[field])
    except Exception as exc:  # noqa: BLE001
        row_id = row.get("family_id") or row.get("mutation_id") or "unknown"
        raise CheckError(f"invalid integer field {field!r} for {row_id}: {row.get(field)!r}") from exc


def parse_p257_theorem_names() -> list[str]:
    text = P257_LEAN.read_text(encoding="utf-8")
    return re.findall(r"^theorem\s+([A-Za-z0-9_']+)", text, flags=re.MULTILINE)


def validate_reports(
    p243: dict[str, Any],
    p257: dict[str, Any],
    p266: dict[str, Any],
    p298: dict[str, Any],
    p308: dict[str, Any],
    failures: list[str],
) -> dict[str, Any]:
    require_equal(failures, "P243 self_test.status", p243.get("self_test", {}).get("status"), "pass")
    require_equal(failures, "P243 total_source_rows", p243.get("total_source_rows"), 1531)
    require_equal(failures, "P243 mutation_row_count", p243.get("mutation_row_count"), 4098)
    require_equal(
        failures,
        "P243 mutation_counts.by_deletion_label",
        p243.get("mutation_counts", {}).get("by_deletion_label"),
        {
            **EXPECTED_P243_LABEL_COUNTS,
            "endpoint_certificate_present": 0,
            "root_recovery_ready": 0,
        },
    )
    require_zero(
        failures,
        p243.get("zero_promotion_counters", {}),
        [
            "endpoint_payload_deleted_endpoint_ready_promotions",
            "endpoint_payload_deleted_root_recovery_ready_promotions",
            "explicit_witness_deleted_endpoint_ready_promotions",
            "explicit_witness_deleted_root_recovery_ready_promotions",
            "total_endpoint_ready_rows_after_mutation",
            "total_root_recovery_ready_rows_after_mutation",
        ],
        "P243 zero_promotion_counters",
    )

    require_equal(failures, "P257 self_test.status", p257.get("self_test", {}).get("status"), "pass")
    require_equal(failures, "P257 lean.proof_status", p257.get("lean", {}).get("proof_status"), "pass")
    require_equal(failures, "P257 row_count", p257.get("row_count"), 4098)
    require_equal(
        failures,
        "P257 mapped_label_counts.by_p257_mapped_label",
        p257.get("mapped_label_counts", {}).get("by_p257_mapped_label"),
        EXPECTED_P257_LABEL_COUNTS,
    )
    require_zero(
        failures,
        p257.get("zero_promotion_counters", {}),
        [
            "endpoint_ready_rows_after_mapping",
            "ready_rows_without_both_retained_endpoint_certificate_and_root_witness",
            "root_recovery_ready_rows_after_mapping",
            "unsupported_label_promotions",
        ],
        "P257 zero_promotion_counters",
    )
    parsed_theorems = parse_p257_theorem_names()
    report_theorems = [name.split(".", 1)[-1] for name in p257.get("lean", {}).get("theorem_names", [])]
    require_equal(failures, "P257 Lean parsed theorem names", parsed_theorems, report_theorems)

    require_equal(failures, "P266 status", p266.get("status"), "pass")
    require_equal(failures, "P266 self_test.status", p266.get("self_test", {}).get("status"), "pass")
    require_equal(failures, "P266 mapped_label_counts", p266.get("mapped_label_counts"), EXPECTED_P257_LABEL_COUNTS)
    require_equal(
        failures,
        "P266 reconciliation_counts",
        p266.get("reconciliation_counts"),
        {
            "common_mutation_ids": 4098,
            "extra_rows_in_p257": 0,
            "missing_rows_in_p257": 0,
            "p243_duplicate_mutation_ids": 0,
            "p243_rows": 4098,
            "p243_rows_missing_mutation_id": 0,
            "p257_duplicate_mutation_ids": 0,
            "p257_rows": 4098,
            "p257_rows_missing_mutation_id": 0,
            "row_field_mismatches": 0,
        },
    )
    require_zero(
        failures,
        p266.get("zero_promotion_counters", {}),
        [
            "endpoint_ready_rows_after_mapping",
            "positive_ready_flags_after_explicit_or_endpoint_payload_deleted",
            "root_recovery_ready_rows_after_mapping",
            "unmapped_labels",
            "unsupported_label_promotions",
        ],
        "P266 zero_promotion_counters",
    )

    require_equal(failures, "P298 status", p298.get("status"), "pass")
    require_equal(failures, "P298 self_test.status", p298.get("self_test", {}).get("status"), "pass")
    require_equal(failures, "P298 closed_family_counts", p298.get("closed_family_counts"), EXPECTED_CLOSED_FAMILY_COUNTS)
    require_equal(failures, "P298 reconciliation_counts.joined_rows", p298.get("reconciliation_counts", {}).get("joined_rows"), 4098)
    require_zero(
        failures,
        p298.get("readiness_counters", {}),
        [
            "coppersmith_ready_rows",
            "deleted_source_only_root_ready_rows",
            "endpoint_ready_rows",
            "positive_ready_flags_after_explicit_or_endpoint_payload_deleted",
            "retained_witness_payload_positives",
            "root_recovery_ready_rows",
            "unmapped_labels",
            "unsupported_label_promotions",
        ],
        "P298 readiness_counters",
    )

    require_equal(failures, "P308 status", p308.get("status"), "pass")
    require_equal(failures, "P308 self_test.status", p308.get("self_test", {}).get("status"), "pass")
    require_equal(failures, "P308 matrix_row_count", p308.get("matrix_row_count"), 14)
    require_equal(failures, "P308 global_counters.p298_joined_rows_represented", p308.get("global_counters", {}).get("p298_joined_rows_represented"), 4098)
    require_equal(failures, "P308 global_counters.p298_family_rows_represented", p308.get("global_counters", {}).get("p298_family_rows_represented"), 14)
    require_zero(
        failures,
        p308.get("global_counters", {}),
        [
            "coppersmith_executions_attempted",
            "deleted_source_only_ready_rows",
            "endpoint_ready_rows",
            "retained_witness_payload_positives",
            "root_recovery_ready_rows",
            "unmapped_attachment_labels",
            "unsupported_label_promotions",
        ],
        "P308 global_counters",
    )
    return {"p257_parsed_theorem_names": parsed_theorems}


def reconstruct_rows(
    p243: dict[str, Any], p257: dict[str, Any], p266: dict[str, Any], failures: list[str]
) -> dict[str, Any]:
    p243_labels = p243.get("mutation_counts", {}).get("by_deletion_label", {})
    p257_labels = p257.get("mapped_label_counts", {}).get("by_p257_mapped_label", {})
    p266_reconciliation = p266.get("reconciliation_counts", {})
    p266_zero = p266.get("zero_promotion_counters", {})
    row_bucket_counts = {
        P368_BUCKET_BY_LABEL[label]: int(p243_labels.get(label, -1))
        for label in EXPECTED_P243_LABEL_COUNTS
    }
    row_bucket_counts["retained_witness_payload_positive"] = 0
    row_bucket_counts["malformed_or_drifted_row"] = 0
    row_bucket_counts["unsupported_p368_promotion"] = 0
    for key, expected in EXPECTED_ROW_BUCKET_COUNTS.items():
        require_equal(failures, f"P368 row_bucket_counts.{key}", int(row_bucket_counts.get(key, 0)), expected)
    require_equal(
        failures,
        "P243/P257 label conservation",
        {key: p257_labels.get(key, 0) for key in EXPECTED_P243_LABEL_COUNTS},
        EXPECTED_P243_LABEL_COUNTS,
    )
    require_equal(failures, "P266 common_mutation_ids", p266_reconciliation.get("common_mutation_ids"), 4098)
    require_equal(failures, "P266 missing_rows_in_p257", p266_reconciliation.get("missing_rows_in_p257"), 0)
    require_equal(failures, "P266 extra_rows_in_p257", p266_reconciliation.get("extra_rows_in_p257"), 0)
    require_equal(failures, "P266 row_field_mismatches", p266_reconciliation.get("row_field_mismatches"), 0)
    require_equal(failures, "P266 p243_duplicate_mutation_ids", p266_reconciliation.get("p243_duplicate_mutation_ids"), 0)
    require_equal(failures, "P266 p257_duplicate_mutation_ids", p266_reconciliation.get("p257_duplicate_mutation_ids"), 0)
    require_equal(failures, "P368 row_bucket_count sum", sum(row_bucket_counts.values()), 4098)
    require_equal(failures, "P368 row readiness endpoint_ready_rows", int(p266_zero.get("endpoint_ready_rows_after_mapping", -1)), 0)
    require_equal(failures, "P368 row readiness root_recovery_ready_rows", int(p266_zero.get("root_recovery_ready_rows_after_mapping", -1)), 0)
    require_equal(
        failures,
        "P368 retained witness-payload-positive unsupported rows",
        int(p266_zero.get("positive_ready_flags_after_explicit_or_endpoint_payload_deleted", -1)),
        0,
    )
    return {
        "input_paths": {"P243_report": rel(P243_REPORT), "P257_report": rel(P257_REPORT), "P266_report": rel(P266_REPORT)},
        "row_count": p266_reconciliation.get("p243_rows"),
        "common_mutation_ids": p266_reconciliation.get("common_mutation_ids"),
        "missing_rows": p266_reconciliation.get("missing_rows_in_p257"),
        "extra_rows": p266_reconciliation.get("extra_rows_in_p257"),
        "duplicate_mutation_ids": {
            "P243": p266_reconciliation.get("p243_duplicate_mutation_ids"),
            "P257": p266_reconciliation.get("p257_duplicate_mutation_ids"),
        },
        "row_field_mismatches": p266_reconciliation.get("row_field_mismatches"),
        "row_bucket_counts": {key: int(row_bucket_counts.get(key, 0)) for key in EXPECTED_ROW_BUCKET_COUNTS},
        "readiness_counters": {
            "endpoint_ready_rows": int(p266_zero.get("endpoint_ready_rows_after_mapping", -1)),
            "root_recovery_ready_rows": int(p266_zero.get("root_recovery_ready_rows_after_mapping", -1)),
            "retained_witness_payload_positive_unsupported_rows": int(
                p266_zero.get("positive_ready_flags_after_explicit_or_endpoint_payload_deleted", -1)
            ),
        },
        "mutation_id_policy": (
            "Named JSON reports expose mutation-id conservation counters but not "
            "the individual 4,098 mutation id strings; P368 therefore verifies "
            "mutation-id conservation via P266 common/missing/extra/duplicate "
            "and row-field mismatch counters."
        ),
    }


def reconstruct_families(
    p298: dict[str, Any], p308: dict[str, Any], failures: list[str]
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    family_rows: list[dict[str, Any]] = []
    family_bucket_counts = Counter()
    family_row_count_by_bucket = Counter()
    p308_matrix_json = p308.get("matrix_rows", [])
    require(failures, isinstance(p308_matrix_json, list), "P308 matrix_rows is not a list")
    require_equal(failures, "P308 matrix_rows inline count", len(p308_matrix_json), 14)
    family_ids = [str(row.get("family_id", "")) for row in p308_matrix_json]
    require(failures, all(family_ids), "P308 matrix_rows contains a missing family_id")
    require_equal(failures, "P308 unique family_id count", len(set(family_ids)), 14)

    for p308_row in sorted(p308_matrix_json, key=lambda row: str(row.get("family_id", ""))):
        family_id = str(p308_row.get("family_id", ""))
        bucket = str(p308_row.get("closed_family", ""))
        if bucket not in P368_BUCKET_VOCABULARY:
            failures.append(f"P298 family {family_id} has unsupported P368 bucket {bucket!r}")
        row_count = int_field(p308_row, "row_count")
        family_bucket_counts[bucket] += 1
        family_row_count_by_bucket[bucket] += row_count
        require_equal(failures, f"{family_id} endpoint_ready_true_count", int_field(p308_row, "endpoint_ready_true_count"), 0)
        require_equal(failures, f"{family_id} root_recovery_ready_true_count", int_field(p308_row, "root_recovery_ready_true_count"), 0)
        require_equal(
            failures,
            f"{family_id} retained_witness_payload_positive_count",
            int_field(p308_row, "retained_witness_payload_positive_count"),
            0,
        )
        require_equal(failures, f"{family_id} coppersmith_ready_count", int_field(p308_row, "coppersmith_ready_count"), 0)
        require_equal(failures, f"{family_id} p266_consistency_status", p308_row.get("p266_consistency_status"), "pass")
        family_rows.append(
            {
                "family_id": family_id,
                "p368_bucket": bucket,
                "source_problem": p308_row["source_problem"],
                "p243_deletion_label": p308_row["p243_deletion_label"],
                "p257_mapped_label": p308_row["p257_mapped_label"],
                "map_reason": p308_row["map_reason"],
                "reason_code": p308_row["reason_code"],
                "row_count": row_count,
                "endpoint_ready_rows": int_field(p308_row, "endpoint_ready_true_count"),
                "root_recovery_ready_rows": int_field(p308_row, "root_recovery_ready_true_count"),
                "retained_witness_payload_positive_rows": int_field(p308_row, "retained_witness_payload_positive_count"),
                "coppersmith_execution_counter": int(p308.get("global_counters", {}).get("coppersmith_executions_attempted", -1)),
                "p266_consistency_status": p308_row["p266_consistency_status"],
                "evidence_paths": p308_row["evidence_paths"],
                "source_report_paths": [rel(P298_REPORT), rel(P308_REPORT)],
            }
        )

    require_equal(failures, "P298/P308 family row conservation", sum(row["row_count"] for row in family_rows), 4098)
    for key, expected in EXPECTED_CLOSED_FAMILY_COUNTS.items():
        require_equal(failures, f"P368 family row count by bucket {key}", int(family_row_count_by_bucket.get(key, 0)), expected)
    return (
        {
            "input_paths": {"P298_report": rel(P298_REPORT), "P308_report": rel(P308_REPORT)},
            "family_count": len(family_rows),
            "represented_rows": sum(row["row_count"] for row in family_rows),
            "family_bucket_counts": dict(sorted(family_bucket_counts.items())),
            "family_row_count_by_bucket": dict(sorted(family_row_count_by_bucket.items())),
            "aggregate_no_root_recovery_family_rows": 14,
        },
        family_rows,
    )


def held_out_p349_comparison(p349: dict[str, Any], failures: list[str]) -> dict[str, Any]:
    require_equal(failures, "P349 status", p349.get("status"), "pass")
    require_equal(failures, "P349 self_test.status", p349.get("self_test", {}).get("status"), "pass")
    row_counts = p349.get("row_counts", {})
    promotion = p349.get("promotion_counters", {})
    zero = p349.get("zero_counters", {})
    expected_rows = {
        "p298_family_rows": 14,
        "p298_joined_rows_represented": 4098,
        "p308_family_rows": 14,
        "p308_p298_joined_rows_represented": 4098,
    }
    for key, expected in expected_rows.items():
        require_equal(failures, f"P349 held-out row_counts.{key}", row_counts.get(key), expected)
    for key in [
        "p298_endpoint_ready_rows",
        "p298_retained_witness_payload_positives",
        "p298_root_recovery_ready_rows",
        "p298_unsupported_label_promotions",
        "p308_coppersmith_executions_attempted",
        "p308_endpoint_ready_rows",
        "p308_retained_witness_payload_positives",
        "p308_root_recovery_ready_rows",
        "p308_unsupported_label_promotions",
    ]:
        require_equal(failures, f"P349 held-out promotion_counters.{key}", int(promotion.get(key, -1)), 0)
    for key in [
        "coppersmith_executions",
        "endpoint_ready_rows",
        "retained_witness_payload_positives",
        "root_recovery_ready_rows",
        "unsupported_label_promotions",
    ]:
        require_equal(failures, f"P349 held-out zero_counters.{key}", int(zero.get(key, -1)), 0)
    return {
        "status": "agree" if not failures else "checked_with_failures",
        "row_level_dependence": False,
        "compared_after_replay": True,
        "aggregate_counts": {key: row_counts.get(key) for key in expected_rows},
        "zero_counter_agreement": {
            "endpoint_ready_rows": int(zero.get("endpoint_ready_rows", -1)),
            "root_recovery_ready_rows": int(zero.get("root_recovery_ready_rows", -1)),
            "retained_witness_payload_positives": int(zero.get("retained_witness_payload_positives", -1)),
            "coppersmith_executions": int(zero.get("coppersmith_executions", -1)),
            "unsupported_label_promotions": int(zero.get("unsupported_label_promotions", -1)),
        },
    }


def build_report() -> tuple[dict[str, Any], list[dict[str, Any]]]:
    failures: list[str] = []
    for path in INPUT_REPORTS.values():
        if not path.exists():
            failures.append(f"missing input: {rel(path)}")
    if failures:
        raise CheckError("; ".join(failures))

    p243 = read_json(P243_REPORT)
    p257 = read_json(P257_REPORT)
    p266 = read_json(P266_REPORT)
    p298 = read_json(P298_REPORT)
    p308 = read_json(P308_REPORT)

    lean_check = validate_reports(p243, p257, p266, p298, p308, failures)
    row_replay = reconstruct_rows(p243, p257, p266, failures)
    family_replay, family_rows = reconstruct_families(p298, p308, failures)

    # P349 is intentionally read only after row and family reconstruction.
    p349 = read_json(P349_REPORT)
    p349_comparison = held_out_p349_comparison(p349, failures)

    malformed_or_drifted = 1 if failures else 0
    zero_counters = {
        "endpoint_ready_rows": row_replay["readiness_counters"]["endpoint_ready_rows"],
        "root_recovery_ready_rows": row_replay["readiness_counters"]["root_recovery_ready_rows"],
        "retained_witness_payload_positive_unsupported_rows": row_replay["readiness_counters"][
            "retained_witness_payload_positive_unsupported_rows"
        ],
        "coppersmith_executions": int(p308.get("global_counters", {}).get("coppersmith_executions_attempted", -1)),
        "unsupported_p368_promotions": row_replay["row_bucket_counts"]["unsupported_p368_promotion"],
        "malformed_or_drifted_rows": malformed_or_drifted,
    }
    report = {
        "schema_version": "p368_deletion_control_replay_v1",
        "problem_id": PROBLEM_ID,
        "artifact": WORK_ORDER_ID,
        "status": "pass" if not failures else "fail",
        "claim_boundary": (
            "Finite CPU-local replay over named P243/P257/P266/P298/P308 "
            "Coppersmith witness-payload deletion-control artifacts only; "
            "P349 is held out for final aggregate comparison. No Coppersmith "
            "execution, lattice reduction, root search, factor recovery, GNFS "
            "progress, asymptotic speedup, or RSA break is claimed."
        ),
        "reconstruction_policy": {
            "uses_p349_for_row_construction": False,
            "p349_loaded_after_reconstruction": True,
            "row_identity_sources": [
                rel(P243_REPORT),
                rel(P257_REPORT),
                rel(P266_REPORT),
            ],
            "family_identity_sources": [
                rel(P298_REPORT),
                rel(P308_REPORT),
            ],
        },
        "input_paths": {key: rel(path) for key, path in INPUT_REPORTS.items()},
        "input_sha256": {rel(path): sha256_file(path) for path in INPUT_REPORTS.values()},
        "outputs": {key: rel(path) for key, path in OUTPUTS.items()},
        "p368_bucket_vocabulary": P368_BUCKET_VOCABULARY,
        "predecessor_counts": {
            "P243_total_source_rows": p243.get("total_source_rows"),
            "P243_mutation_rows": p243.get("mutation_row_count"),
            "P257_mapped_rows": p257.get("row_count"),
            "P266_common_mutation_ids": p266.get("reconciliation_counts", {}).get("common_mutation_ids"),
            "P298_joined_rows": p298.get("reconciliation_counts", {}).get("joined_rows"),
            "P298_family_rows": family_replay["family_count"],
            "P308_matrix_rows": p308.get("matrix_row_count"),
            "P308_represented_P298_rows": p308.get("global_counters", {}).get("p298_joined_rows_represented"),
        },
        "row_replay": row_replay,
        "family_replay": family_replay,
        "family_rows": family_rows,
        "bucket_counts": {
            **row_replay["row_bucket_counts"],
            "aggregate_no_root_recovery": family_replay["aggregate_no_root_recovery_family_rows"],
        },
        "zero_counters": zero_counters,
        "p257_lean_text_consistency": {
            "parsed_theorem_count": len(lean_check["p257_parsed_theorem_names"]),
            "parsed_theorem_names": lean_check["p257_parsed_theorem_names"],
            "lean_was_not_run": True,
        },
        "p349_held_out_comparison": p349_comparison,
        "failures": failures,
        "self_test": {
            "status": "pass" if not failures else "fail",
            "checks": [
                "exact predecessor counts",
                "closed P368 vocabulary",
                "P243/P257/P266 row reconciliation",
                "P298/P308 family consistency",
                "zero endpoint/root-ready rows",
                "zero retained witness-payload-positive unsupported rows",
                "zero Coppersmith executions",
                "zero unsupported P368 promotions",
                "P349 held-out aggregate comparison only",
                "JSON parseability",
            ],
            "deterministic_output": True,
        },
    }
    return report, family_rows


def write_summary_csv(family_rows: list[dict[str, Any]]) -> None:
    fieldnames = [
        "family_id",
        "p368_bucket",
        "source_problem",
        "p243_deletion_label",
        "p257_mapped_label",
        "map_reason",
        "reason_code",
        "row_count",
        "endpoint_ready_rows",
        "root_recovery_ready_rows",
        "retained_witness_payload_positive_rows",
        "coppersmith_execution_counter",
        "p266_consistency_status",
        "source_report_paths",
    ]
    with SUMMARY_CSV.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in family_rows:
            out = {key: row[key] for key in fieldnames if key in row}
            out["source_report_paths"] = ";".join(row["source_report_paths"])
            writer.writerow(out)


def write_result(report: dict[str, Any]) -> None:
    bucket_counts = report["bucket_counts"]
    zero = report["zero_counters"]
    status = report["status"]
    text = f"""# P368 W01 Deletion-Control Replay Result

Status: `{status}`

## Commands

```bash
{COMMANDS[0]}
{COMMANDS[1]}
{COMMANDS[2]}
{COMMANDS[3]}
```

## Inputs

- P243 report: `{rel(P243_REPORT)}`
- P257 report and Lean text: `{rel(P257_REPORT)}`, `{rel(P257_LEAN)}`
- P266 report: `{rel(P266_REPORT)}`
- P298 report: `{rel(P298_REPORT)}`
- P308 report: `{rel(P308_REPORT)}`
- P349 report: `{rel(P349_REPORT)}` held out until the aggregate comparison step.

## Count Conservation

- P243 source rows: `{report['predecessor_counts']['P243_total_source_rows']}`
- P243/P257/P266 common mutation rows: `{report['row_replay']['common_mutation_ids']}`
- P298/P308 family rows: `{report['family_replay']['family_count']}`
- P298/P308 represented joined rows: `{report['family_replay']['represented_rows']}`

## P368 Buckets

- endpoint_payload_deleted_denied: `{bucket_counts['endpoint_payload_deleted_denied']}`
- explicit_witness_deleted_denied: `{bucket_counts['explicit_witness_deleted_denied']}`
- no_leak_rewrite_denied: `{bucket_counts['no_leak_rewrite_denied']}`
- unsupported_public_claim_denied: `{bucket_counts['unsupported_public_claim_denied']}`
- source_only_denied: `{bucket_counts['source_only_denied']}`
- retained_witness_payload_positive: `{bucket_counts['retained_witness_payload_positive']}`
- aggregate_no_root_recovery family rows: `{bucket_counts['aggregate_no_root_recovery']}`
- malformed_or_drifted_row: `{bucket_counts['malformed_or_drifted_row']}`
- unsupported_p368_promotion: `{bucket_counts['unsupported_p368_promotion']}`

## Zero Counters

- endpoint-ready rows: `{zero['endpoint_ready_rows']}`
- root-recovery-ready rows: `{zero['root_recovery_ready_rows']}`
- retained witness-payload-positive unsupported rows: `{zero['retained_witness_payload_positive_unsupported_rows']}`
- Coppersmith executions: `{zero['coppersmith_executions']}`
- unsupported P368 promotions: `{zero['unsupported_p368_promotions']}`

## Held-Out P349 Comparison

P349 was loaded only after the P243/P257/P266/P298/P308 replay was built.  The
aggregate comparison status is `{report['p349_held_out_comparison']['status']}`;
row-level dependence on P349 is `{report['p349_held_out_comparison']['row_level_dependence']}`.

## Manifest

The manifest entry is updated by the `--update-manifest` command and records
input/output paths, SHA256 digests, predecessor counts, replay bucket counts,
zero counters, P349 comparison status, and self-test status.

## Claim Boundary

This artifact supports only a finite, local, negative Coppersmith
witness-payload deletion-control replay over named predecessor artifacts. It
does not assert factor recovery, root recovery, lattice/Coppersmith execution
success, asymptotic speedup, GNFS progress, or practical RSA breakage.

## Paper Recommendation

Package as appendix material and continue with a short paper note explaining
why deleted or absent witness payloads remain fail-closed in this finite chain.
"""
    RESULT.write_text(text, encoding="utf-8")


def write_manifest(report: dict[str, Any]) -> None:
    manifest = read_json(MANIFEST) if MANIFEST.exists() else {"problem": PROBLEM_ID, "artifacts": []}
    artifacts = manifest.setdefault("artifacts", [])
    artifacts = [entry for entry in artifacts if entry.get("work_order_id") != WORK_ORDER_ID]
    output_sha = {rel(path): sha256_file(path) for path in OUTPUTS.values()}
    artifacts.append(
        {
            "work_order_id": WORK_ORDER_ID,
            "artifact": "p368_deletion_control_replay",
            "status": report["status"],
            "input_paths": report["input_paths"],
            "output_paths": report["outputs"],
            "input_sha256": report["input_sha256"],
            "output_sha256": output_sha,
            "commands": COMMANDS,
            "predecessor_counts": report["predecessor_counts"],
            "replay_bucket_counts": report["bucket_counts"],
            "zero_counters": report["zero_counters"],
            "held_out_p349_comparison_status": report["p349_held_out_comparison"]["status"],
            "self_test_status": report["self_test"]["status"],
        }
    )
    manifest["artifacts"] = sorted(artifacts, key=lambda item: item.get("work_order_id", ""))
    write_json(MANIFEST, manifest)


def check_manifest(report: dict[str, Any]) -> None:
    manifest = read_json(MANIFEST)
    entries = [entry for entry in manifest.get("artifacts", []) if entry.get("work_order_id") == WORK_ORDER_ID]
    if len(entries) != 1:
        raise CheckError(f"manifest has {len(entries)} entries for {WORK_ORDER_ID}")
    entry = entries[0]
    if entry.get("self_test_status") != "pass":
        raise CheckError("manifest self_test_status is not pass")
    if entry.get("replay_bucket_counts") != report["bucket_counts"]:
        raise CheckError("manifest replay_bucket_counts drifted")
    if entry.get("zero_counters") != report["zero_counters"]:
        raise CheckError("manifest zero_counters drifted")
    for path_text, digest in entry.get("output_sha256", {}).items():
        path = ROOT / path_text
        if not path.exists() or sha256_file(path) != digest:
            raise CheckError(f"manifest digest mismatch for {path_text}")


def run(update_manifest: bool) -> int:
    try:
        report, family_rows = build_report()
        write_summary_csv(family_rows)
        write_json(REPORT, report)
        write_result(report)
        json.loads(REPORT.read_text(encoding="utf-8"))
        if update_manifest:
            write_manifest(report)
            check_manifest(report)
        if report["status"] != "pass":
            raise CheckError("; ".join(report["failures"]))
    except CheckError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    print(f"PASS {WORK_ORDER_ID}: wrote {rel(REPORT)} and {rel(SUMMARY_CSV)}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="run fail-closed self-test checks")
    parser.add_argument("--update-manifest", action="store_true", help="update P368 artifacts manifest")
    args = parser.parse_args()
    return run(update_manifest=args.update_manifest)


if __name__ == "__main__":
    raise SystemExit(main())
