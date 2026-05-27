#!/usr/bin/env python3
"""Deterministic P290 source-union coverage audit.

This verifier reads the retained P216/P236/P247/P272 CSV and JSON artifacts
directly and emits a compact source-bound coverage report and matrix. It does
not import predecessor builders or generate new factor-certificate evidence.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
from collections import Counter
from pathlib import Path


WORK_ORDER_ID = "P290-W01-source-union-coverage-matrix"
PROBLEM_ID = "problem_290"
GENERATED_AT = "deterministic_no_runtime_timestamp"

WORKSTREAM_REL = (
    "problem_290_factor_certificate_dictionary_source_union_coverage_audit/"
    "workstreams/P290-W01-source-union-coverage-matrix"
)
PROBLEM_REL = "problem_290_factor_certificate_dictionary_source_union_coverage_audit"

P216_REPORT = (
    "problem_216_factor_certificate_public_private_control_mutation_suite/"
    "workstreams/P216-W01-factor-certificate-control-mutation-suite/"
    "mutation_suite_report.json"
)
P216_TABLE = (
    "problem_216_factor_certificate_public_private_control_mutation_suite/"
    "workstreams/P216-W01-factor-certificate-control-mutation-suite/"
    "mutation_table.csv"
)
P236_TABLE = (
    "problem_236_cross_family_endpoint_schema_lean_core/"
    "workstreams/P236-W01-cross-family-endpoint-schema-lean-core/"
    "p236_constructor_table.csv"
)
P247_REPORT = (
    "problem_247_endpoint_mutation_label_dictionary_formalization/"
    "workstreams/P247-W01-endpoint-mutation-label-dictionary/"
    "p247_endpoint_mutation_label_dictionary_report.json"
)
P247_TABLE = (
    "problem_247_endpoint_mutation_label_dictionary_formalization/"
    "workstreams/P247-W01-endpoint-mutation-label-dictionary/"
    "p247_endpoint_mutation_label_dictionary_table.csv"
)
P272_REPORT = (
    "problem_272_factor_certificate_source_union_lean_guard/"
    "workstreams/P272-W01-factor-certificate-source-union-lean-guard/"
    "p272_source_union_guard_report.json"
)
P272_TABLE = (
    "problem_272_factor_certificate_source_union_lean_guard/"
    "workstreams/P272-W01-factor-certificate-source-union-lean-guard/"
    "p272_source_union_guard_table.csv"
)

REPORT_REL = f"{WORKSTREAM_REL}/p290_source_union_coverage_report.json"
MATRIX_REL = f"{WORKSTREAM_REL}/p290_source_union_coverage_matrix.csv"
SCRIPT_REL = f"{WORKSTREAM_REL}/p290_source_union_coverage_verifier.py"
RESULT_REL = f"{WORKSTREAM_REL}/RESULT.md"
MANIFEST_REL = f"{PROBLEM_REL}/artifacts/manifest.json"

EXPECTED_P216_VERDICTS = {
    "public_discovery": 3,
    "rejected_endpoint_payload_missing": 3,
    "rejected_private_seeded_only": 6,
    "rejected_schema_invalid": 27,
    "rejected_unsupported_public_claim": 3,
}
EXPECTED_P216_GUARD_TOTALS = {
    "invented_factor_evidence": 0,
    "private_seeded_only_public_discovery": 0,
    "public_claims_without_endpoint_payload": 0,
    "schema_invalid_acceptances": 0,
    "silent_drops": 0,
    "unknown_taxonomy_labels": 0,
    "unsupported_public_claims_accepted": 0,
}
EXPECTED_P236_BUCKETS = [
    "P236-W01:bucket:0144",
    "P236-W01:bucket:0145",
    "P236-W01:bucket:0146",
    "P236-W01:bucket:0147",
    "P236-W01:bucket:0148",
]
EXPECTED_P247_ROW_PERMISSION_COUNTS = {
    "allow_retained_positive_endpoint_evidence": 9,
    "deny_no_retained_positive_endpoint_evidence": 39,
}
EXPECTED_P272_GUARD_COUNTS = {"allowed": 4, "denied": 43}
EXPECTED_ZERO_P272_COUNTERS = {
    "guard_verdict_mismatches",
    "invented_endpoint_payload_fields",
    "invented_row_joins",
    "invented_source_paths",
    "schema_supported_denied_records",
    "silent_drops",
    "unmapped_certificate_labels",
    "unsupported_endpoint_promotions",
}

CSV_FIELDS = [
    "matrix_section",
    "row_index",
    "source_id",
    "record_type",
    "p216_verdict",
    "p246_label_or_bucket_verdict",
    "p236_bucket_id",
    "p236_schema_verdict",
    "p247_source_problem",
    "p247_source_label",
    "p247_normalized_class",
    "p247_aligned_p236_constructor",
    "p247_permission_verdict",
    "p247_certificate_source_union_relevant",
    "mapped_p272_constructor",
    "actual_guard_verdict",
    "accepted_or_denied",
    "coverage_reason",
    "fail_closed_reason",
    "evidence_paths",
    "source_paths",
]


class AuditFailure(Exception):
    pass


def repo_root() -> Path:
    return Path(__file__).resolve().parents[3]


def read_csv(root: Path, rel: str) -> list[dict[str, str]]:
    with (root / rel).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def read_json(root: Path, rel: str) -> object:
    with (root / rel).open(encoding="utf-8") as handle:
        return json.load(handle)


def sha256_file(root: Path, rel: str) -> str:
    digest = hashlib.sha256()
    with (root / rel).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def split_paths(value: str) -> list[str]:
    if not value:
        return []
    return [part for part in value.split(";") if part]


def join_paths(paths: list[str]) -> str:
    return ";".join(paths)


def verdict_to_acceptance(verdict: str) -> str:
    if verdict not in {"allowed", "denied"}:
        raise AuditFailure(f"unsupported guard verdict: {verdict}")
    return verdict


def p247_source_union_classification(row: dict[str, str], p272_guard_by_constructor: dict[str, str]) -> dict[str, str]:
    """Classify P247 rows for P290 coverage without promoting unsafe joins."""

    constructor = row["aligned_p236_constructor"]
    normalized = row["normalized_p247_class"]
    permission = row["permission_verdict"]

    safe_constructor_map = {
        "endpoint_payload_present": "retained_endpoint_payload",
        "payload_deleted": "payload_deleted",
        "unsupported_public_factor_claim": "unsupported_certificate_claim",
    }
    non_relevant_reason_by_constructor = {
        "source_only": "source_only_dictionary_row",
        "blocker_reason_present": "blocker_only_dictionary_row",
        "direct_divisibility": "no_p272_certificate_constructor",
        "exact_square_endpoint": "no_p272_certificate_constructor",
        "nontrivial_gcd_endpoint": "no_p272_certificate_constructor",
    }

    if constructor in safe_constructor_map:
        mapped = safe_constructor_map[constructor]
        if mapped not in p272_guard_by_constructor:
            return {
                "certificate_source_union_relevant": "true",
                "mapped_p272_constructor": "",
                "accepted_or_denied": "denied",
                "coverage_reason": "no_p272_certificate_constructor",
                "unsupported_public_discovery_promotion": "false",
            }
        accepted = p272_guard_by_constructor[mapped]
        unsupported_promotion = (
            normalized == "unsupported_claim"
            and permission == "allow_retained_positive_endpoint_evidence"
            and accepted == "allowed"
        )
        return {
            "certificate_source_union_relevant": "true",
            "mapped_p272_constructor": mapped,
            "accepted_or_denied": accepted,
            "coverage_reason": "safely_aligned_to_p272_constructor",
            "unsupported_public_discovery_promotion": str(unsupported_promotion).lower(),
        }

    return {
        "certificate_source_union_relevant": "false",
        "mapped_p272_constructor": "",
        "accepted_or_denied": "denied",
        "coverage_reason": non_relevant_reason_by_constructor.get(
            constructor, "not_factor_certificate_source_union_row"
        ),
        "unsupported_public_discovery_promotion": "false",
    }


def assert_expected_source_facts(
    p216_report: dict,
    p216_rows: list[dict[str, str]],
    p236_rows: list[dict[str, str]],
    p247_report: dict,
    p247_rows: list[dict[str, str]],
    p272_report: dict,
    p272_rows: list[dict[str, str]],
) -> dict[str, object]:
    failures: list[str] = []

    def check(condition: bool, message: str) -> None:
        if not condition:
            failures.append(message)

    check(p216_report.get("mutation_count") == 42, "P216 report mutation_count is not 42")
    check(len(p216_rows) == 42, "P216 CSV row count is not 42")
    check(p216_report.get("verdict_counts") == EXPECTED_P216_VERDICTS, "P216 verdict counts mismatch")
    check(dict(Counter(row["final_verdict"] for row in p216_rows)) == EXPECTED_P216_VERDICTS, "P216 CSV verdict counts mismatch")
    check(p216_report.get("guard_totals") == EXPECTED_P216_GUARD_TOTALS, "P216 guard totals are not all expected zeros")

    p236_by_id = {row["p236_bucket_id"]: row for row in p236_rows}
    check(all(bucket in p236_by_id for bucket in EXPECTED_P236_BUCKETS), "Missing expected P236 P216 buckets")
    check(
        sorted(bucket for bucket in p236_by_id if bucket in EXPECTED_P236_BUCKETS) == EXPECTED_P236_BUCKETS,
        "P236 P216 bucket coverage is not exact",
    )

    p247_summary = p247_report.get("summary", {})
    check(p247_report.get("status") == "passed", "P247 report status is not passed")
    check(len(p247_rows) == 48, "P247 CSV row count is not 48")
    check(p247_summary.get("row_count") == 48, "P247 report row_count is not 48")
    check(sum(int(row["source_count"]) for row in p247_rows) == 8005, "P247 represented source count is not 8005")
    check(p247_summary.get("represented_source_count") == 8005, "P247 report represented source count is not 8005")
    check(
        dict(Counter(row["permission_verdict"] for row in p247_rows)) == EXPECTED_P247_ROW_PERMISSION_COUNTS,
        "P247 row permission counts are not 9 allow / 39 deny",
    )
    check(not p247_report.get("failures"), "P247 report failures is nonempty")
    check(not p247_report.get("comparison", {}).get("p236_missing_alignments"), "P247 has missing P236 alignments")

    check(p272_report.get("status") == "passed", "P272 report status is not passed")
    check(len(p272_rows) == 47, "P272 CSV row count is not 47")
    check(p272_report.get("row_counts", {}).get("mapping_records") == 47, "P272 report mapping_records is not 47")
    check(sum(1 for row in p272_rows if row["record_type"] == "row") == 42, "P272 row-record count is not 42")
    check(sum(1 for row in p272_rows if row["record_type"] == "bucket") == 5, "P272 bucket-record count is not 5")
    check(p272_report.get("guard_verdict_counts") == EXPECTED_P272_GUARD_COUNTS, "P272 guard verdict counts mismatch")
    guard_counters = p272_report.get("guard_counters", {})
    check(
        all(guard_counters.get(counter) == 0 for counter in EXPECTED_ZERO_P272_COUNTERS),
        "P272 guard counters are not all expected zeros",
    )

    if failures:
        raise AuditFailure("; ".join(failures))

    return {
        "p216_mutation_rows": len(p216_rows),
        "p216_verdict_counts": EXPECTED_P216_VERDICTS,
        "p216_guard_totals": EXPECTED_P216_GUARD_TOTALS,
        "p236_expected_p216_buckets": EXPECTED_P236_BUCKETS,
        "p247_dictionary_rows": len(p247_rows),
        "p247_represented_source_count": 8005,
        "p247_row_permission_counts": EXPECTED_P247_ROW_PERMISSION_COUNTS,
        "p272_source_union_records": len(p272_rows),
        "p272_record_type_counts": dict(Counter(row["record_type"] for row in p272_rows)),
        "p272_guard_verdict_counts": EXPECTED_P272_GUARD_COUNTS,
        "p272_guard_counters": {counter: guard_counters.get(counter) for counter in sorted(EXPECTED_ZERO_P272_COUNTERS)},
    }


def build_artifacts(root: Path) -> tuple[dict[str, object], str]:
    p216_report = read_json(root, P216_REPORT)
    p216_rows = read_csv(root, P216_TABLE)
    p236_rows = read_csv(root, P236_TABLE)
    p247_report = read_json(root, P247_REPORT)
    p247_rows = read_csv(root, P247_TABLE)
    p272_report = read_json(root, P272_REPORT)
    p272_rows = read_csv(root, P272_TABLE)

    source_fact_summary = assert_expected_source_facts(
        p216_report, p216_rows, p236_rows, p247_report, p247_rows, p272_report, p272_rows
    )

    p216_by_id = {row["mutation_id"]: row for row in p216_rows}
    p236_by_id = {row["p236_bucket_id"]: row for row in p236_rows}
    p272_by_id = {row["source_id"]: row for row in p272_rows}
    p272_row_ids = {row["source_id"] for row in p272_rows if row["record_type"] == "row"}
    p272_bucket_ids = {row["source_id"] for row in p272_rows if row["record_type"] == "bucket"}

    p272_guard_by_constructor: dict[str, str] = {}
    for row in p272_rows:
        for constructor in row["mapped_p272_constructors"].split("|"):
            if not constructor:
                continue
            actual = verdict_to_acceptance(row["actual_guard_verdict"])
            previous = p272_guard_by_constructor.get(constructor)
            if previous is not None and previous != actual:
                raise AuditFailure(f"P272 constructor has inconsistent guard verdict: {constructor}")
            p272_guard_by_constructor[constructor] = actual

    matrix_rows: list[dict[str, str]] = []
    source_union_section: list[dict[str, str]] = []
    p216_section: list[dict[str, str]] = []
    p236_section: list[dict[str, str]] = []
    p247_section: list[dict[str, str]] = []

    p272_verdict_mismatches = 0
    p272_without_coverage = 0

    for index, row in enumerate(p272_rows, 1):
        actual = verdict_to_acceptance(row["actual_guard_verdict"])
        expected = row["expected_guard_verdict"]
        accepted_or_denied = actual
        if expected != actual or accepted_or_denied != actual:
            p272_verdict_mismatches += 1
        if accepted_or_denied not in {"allowed", "denied"}:
            p272_without_coverage += 1
        out = {
            "matrix_section": "p272_source_union_records",
            "row_index": str(index),
            "source_id": row["source_id"],
            "record_type": row["record_type"],
            "p216_verdict": row["p216_verdict"],
            "p246_label_or_bucket_verdict": row["p246_row_label_or_bucket_verdict"],
            "p236_bucket_id": row["source_id"] if row["record_type"] == "bucket" else "",
            "p236_schema_verdict": row["p236_schema_verdict"],
            "p247_source_problem": "",
            "p247_source_label": "",
            "p247_normalized_class": "",
            "p247_aligned_p236_constructor": "",
            "p247_permission_verdict": "",
            "p247_certificate_source_union_relevant": "",
            "mapped_p272_constructor": row["mapped_p272_constructors"],
            "actual_guard_verdict": actual,
            "accepted_or_denied": accepted_or_denied,
            "coverage_reason": "p272_actual_guard_verdict",
            "fail_closed_reason": row["fail_closed_reason"],
            "evidence_paths": row["evidence_paths"],
            "source_paths": row["predecessor_artifact_paths"],
        }
        matrix_rows.append(out)
        source_union_section.append(out)

    unmapped_p216_labels = 0
    invented_joins = 0
    for index, row in enumerate(p216_rows, 1):
        mutation_id = row["mutation_id"]
        p272 = p272_by_id.get(mutation_id)
        coverage_reason = "mapped_to_p272_row_record"
        if p272 is None or mutation_id not in p272_row_ids:
            unmapped_p216_labels += 1
            invented_joins += 1
            actual = "denied"
            mapped_constructor = ""
            fail_reason = "missing_p272_row_record"
        else:
            actual = verdict_to_acceptance(p272["actual_guard_verdict"])
            mapped_constructor = p272["mapped_p272_constructors"]
            fail_reason = p272["fail_closed_reason"]
            if p272["p216_verdict"] != row["final_verdict"]:
                invented_joins += 1
                coverage_reason = "p216_p272_verdict_mismatch"
        out = {
            "matrix_section": "p216_certificate_mutation_labels",
            "row_index": str(index),
            "source_id": mutation_id,
            "record_type": "mutation_label",
            "p216_verdict": row["final_verdict"],
            "p246_label_or_bucket_verdict": p272["p246_row_label_or_bucket_verdict"] if p272 else "",
            "p236_bucket_id": "",
            "p236_schema_verdict": "",
            "p247_source_problem": "",
            "p247_source_label": "",
            "p247_normalized_class": "",
            "p247_aligned_p236_constructor": "",
            "p247_permission_verdict": "",
            "p247_certificate_source_union_relevant": "",
            "mapped_p272_constructor": mapped_constructor,
            "actual_guard_verdict": actual,
            "accepted_or_denied": actual,
            "coverage_reason": coverage_reason,
            "fail_closed_reason": fail_reason,
            "evidence_paths": row["evidence_paths"],
            "source_paths": join_paths([P216_REPORT, P216_TABLE, P272_REPORT, P272_TABLE]),
        }
        matrix_rows.append(out)
        p216_section.append(out)

    unmapped_p236_buckets = 0
    for index, bucket_id in enumerate(EXPECTED_P236_BUCKETS, 1):
        source = p236_by_id[bucket_id]
        p272 = p272_by_id.get(bucket_id)
        coverage_reason = "mapped_to_p272_bucket_record"
        if p272 is None or bucket_id not in p272_bucket_ids:
            unmapped_p236_buckets += 1
            invented_joins += 1
            actual = "denied"
            mapped_constructor = ""
            fail_reason = "missing_p272_bucket_record"
        else:
            actual = verdict_to_acceptance(p272["actual_guard_verdict"])
            mapped_constructor = p272["mapped_p272_constructors"]
            fail_reason = p272["fail_closed_reason"]
            if p272["p246_row_label_or_bucket_verdict"] not in source["source_label_or_verdict"]:
                invented_joins += 1
                coverage_reason = "p236_p272_bucket_verdict_mismatch"
        out = {
            "matrix_section": "p236_p216_constructor_buckets",
            "row_index": str(index),
            "source_id": bucket_id,
            "record_type": "p236_bucket",
            "p216_verdict": "",
            "p246_label_or_bucket_verdict": p272["p246_row_label_or_bucket_verdict"] if p272 else source["source_label_or_verdict"],
            "p236_bucket_id": bucket_id,
            "p236_schema_verdict": source["p236_schema_verdict"],
            "p247_source_problem": "",
            "p247_source_label": "",
            "p247_normalized_class": "",
            "p247_aligned_p236_constructor": "",
            "p247_permission_verdict": "",
            "p247_certificate_source_union_relevant": "",
            "mapped_p272_constructor": mapped_constructor,
            "actual_guard_verdict": actual,
            "accepted_or_denied": actual,
            "coverage_reason": coverage_reason,
            "fail_closed_reason": fail_reason or source["fail_closed_reason"],
            "evidence_paths": source["evidence_path"],
            "source_paths": join_paths([P236_TABLE, P272_REPORT, P272_TABLE]),
        }
        matrix_rows.append(out)
        p236_section.append(out)

    p247_relevant_total = 0
    unmapped_p247_relevant = 0
    unsupported_public_discovery_promotions = 0
    for index, row in enumerate(p247_rows, 1):
        classification = p247_source_union_classification(row, p272_guard_by_constructor)
        relevant = classification["certificate_source_union_relevant"] == "true"
        if relevant:
            p247_relevant_total += 1
            if not classification["mapped_p272_constructor"]:
                unmapped_p247_relevant += 1
        if classification["unsupported_public_discovery_promotion"] == "true":
            unsupported_public_discovery_promotions += 1
        out = {
            "matrix_section": "p247_endpoint_dictionary_rows",
            "row_index": str(index),
            "source_id": f"{row['source_problem']}:{index:04d}:{row['source_label']}:{row['normalized_p247_class']}",
            "record_type": "p247_dictionary_row",
            "p216_verdict": "",
            "p246_label_or_bucket_verdict": "",
            "p236_bucket_id": "",
            "p236_schema_verdict": "",
            "p247_source_problem": row["source_problem"],
            "p247_source_label": row["source_label"],
            "p247_normalized_class": row["normalized_p247_class"],
            "p247_aligned_p236_constructor": row["aligned_p236_constructor"],
            "p247_permission_verdict": row["permission_verdict"],
            "p247_certificate_source_union_relevant": classification["certificate_source_union_relevant"],
            "mapped_p272_constructor": classification["mapped_p272_constructor"],
            "actual_guard_verdict": classification["accepted_or_denied"],
            "accepted_or_denied": classification["accepted_or_denied"],
            "coverage_reason": classification["coverage_reason"],
            "fail_closed_reason": row["unmapped_blocker_reason"] if row["unmapped_blocker_reason"] != "none" else "",
            "evidence_paths": row["source_report_path"],
            "source_paths": join_paths([P247_REPORT, P247_TABLE]),
        }
        matrix_rows.append(out)
        p247_section.append(out)

    invented_source_paths = 0
    checked_paths: set[str] = set()
    for row in matrix_rows:
        for field in ("evidence_paths", "source_paths"):
            for rel in split_paths(row[field]):
                checked_paths.add(rel)
                if not (root / rel).exists():
                    invented_source_paths += 1

    source_inputs = [P216_REPORT, P216_TABLE, P236_TABLE, P247_REPORT, P247_TABLE, P272_REPORT, P272_TABLE]
    digest_checks = []
    source_digest_mismatches = 0
    p272_source_digests = p272_report.get("source_digests", {})
    expected_digest_by_rel = {
        P216_REPORT: p272_source_digests.get("p216_report"),
        P216_TABLE: p272_source_digests.get("p216_table"),
        P236_TABLE: p272_source_digests.get("p236_table"),
    }
    for rel in source_inputs:
        actual = sha256_file(root, rel)
        expected = expected_digest_by_rel.get(rel)
        matched = expected is None or expected == actual
        if not matched:
            source_digest_mismatches += 1
        digest_checks.append(
            {
                "path": rel,
                "sha256": actual,
                "expected_sha256_from_p272_when_available": expected,
                "matched_expected": matched,
            }
        )

    p216_unsupported_allowed = sum(
        1
        for row in p272_rows
        if row["p216_verdict"] == "rejected_unsupported_public_claim"
        and row["actual_guard_verdict"] == "allowed"
    )
    p247_unsupported_allowed = sum(
        1
        for row in p247_section
        if row["p247_normalized_class"] == "unsupported_claim"
        and row["accepted_or_denied"] == "allowed"
    )
    unsupported_public_discovery_promotions += p216_unsupported_allowed + p247_unsupported_allowed

    counters = {
        "unmapped_p216_labels": unmapped_p216_labels,
        "unmapped_p236_buckets": unmapped_p236_buckets,
        "unmapped_p247_certificate_relevant_labels": unmapped_p247_relevant,
        "unsupported_public_discovery_promotions": unsupported_public_discovery_promotions,
        "p272_rows_without_accepted_or_denied_coverage": p272_without_coverage,
        "p272_verdict_mismatches": p272_verdict_mismatches,
        "invented_source_paths": invented_source_paths,
        "invented_joins": invented_joins,
        "source_digest_mismatches": source_digest_mismatches,
    }

    section_counts = dict(Counter(row["matrix_section"] for row in matrix_rows))
    report = {
        "schema": "p290_source_union_coverage_report_v1",
        "problem_id": PROBLEM_ID,
        "work_order_id": WORK_ORDER_ID,
        "status": "passed" if all(value == 0 for value in counters.values()) else "failed",
        "generated_at": GENERATED_AT,
        "claim_boundary": (
            "Finite CPU-local coverage audit over named retained P216/P236/P247/P272 "
            "factor-certificate, endpoint-dictionary, and source-union artifacts only; "
            "no factor recovery, new certificate discovery, public leakage, relation "
            "generation, Coppersmith/lattice/GNFS progress, GPU or remote compute, paid "
            "API, private credential, bounty, leaderboard, routine tuning, or practical "
            "RSA-break claim is made."
        ),
        "input_paths": {
            "p216_report": P216_REPORT,
            "p216_table": P216_TABLE,
            "p236_table": P236_TABLE,
            "p247_report": P247_REPORT,
            "p247_table": P247_TABLE,
            "p272_report": P272_REPORT,
            "p272_table": P272_TABLE,
        },
        "output_paths": {
            "verifier": SCRIPT_REL,
            "report": REPORT_REL,
            "coverage_matrix": MATRIX_REL,
            "result": RESULT_REL,
            "manifest": MANIFEST_REL,
        },
        "expected_source_facts": source_fact_summary,
        "coverage_counters": counters,
        "matrix_section_counts": section_counts,
        "p272_source_union_records": source_union_section,
        "p216_certificate_mutation_labels": p216_section,
        "p236_p216_constructor_buckets": p236_section,
        "p247_endpoint_dictionary_rows": p247_section,
        "p247_classification_summary": {
            "certificate_source_union_relevant_rows": p247_relevant_total,
            "non_relevant_rows": len(p247_section) - p247_relevant_total,
            "coverage_reason_counts": dict(Counter(row["coverage_reason"] for row in p247_section)),
            "accepted_or_denied_counts": dict(Counter(row["accepted_or_denied"] for row in p247_section)),
        },
        "source_digest_checks": digest_checks,
    }

    return report, serialize_csv(matrix_rows)


def serialize_report(report: dict[str, object]) -> str:
    return json.dumps(report, indent=2, sort_keys=True) + "\n"


def serialize_csv(rows: list[dict[str, str]]) -> str:
    handle = io.StringIO()
    writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS, lineterminator="\n")
    writer.writeheader()
    for row in rows:
        writer.writerow(row)
    return handle.getvalue()


def write_outputs(root: Path, report: dict[str, object], csv_text: str) -> None:
    (root / REPORT_REL).write_text(serialize_report(report), encoding="utf-8")
    (root / MATRIX_REL).write_text(csv_text, encoding="utf-8")


def output_digest_entries(root: Path) -> list[dict[str, str]]:
    rels = [SCRIPT_REL, REPORT_REL, MATRIX_REL]
    if (root / RESULT_REL).exists():
        rels.append(RESULT_REL)
    return [{"path": rel, "sha256": sha256_file(root, rel)} for rel in rels]


def update_manifest(root: Path, report: dict[str, object]) -> None:
    manifest_path = root / MANIFEST_REL
    manifest = {
        "problem": PROBLEM_ID,
        "work_order_id": WORK_ORDER_ID,
        "created_at": "2026-05-23T21:31:11Z",
        "updated_at": GENERATED_AT,
        "artifacts": output_digest_entries(root),
        "source_inputs": report["source_digest_checks"],
        "commands": [
            f"python3 {SCRIPT_REL} --self-test",
            f"python3 {SCRIPT_REL} --self-test --update-manifest",
            f"python3 -m json.tool {REPORT_REL} >/dev/null",
            f"python3 -m json.tool {MANIFEST_REL} >/dev/null",
        ],
        "expected_recomputed_counts": report["expected_source_facts"],
        "coverage_counters": report["coverage_counters"],
        "matrix_section_counts": report["matrix_section_counts"],
        "self_test_status": "passed" if report["status"] == "passed" else "failed",
        "claim_boundary": report["claim_boundary"],
    }
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def run_self_test(root: Path, report: dict[str, object], csv_text: str) -> None:
    if report["status"] != "passed":
        raise AuditFailure(f"coverage counters are nonzero: {report['coverage_counters']}")

    second_report, second_csv_text = build_artifacts(root)
    if serialize_report(report) != serialize_report(second_report) or csv_text != second_csv_text:
        raise AuditFailure("deterministic output check failed")

    json.loads(serialize_report(report))
    list(csv.DictReader(io.StringIO(csv_text)))

    counters = report["coverage_counters"]
    required_zero_keys = [
        "unmapped_p216_labels",
        "unmapped_p236_buckets",
        "unmapped_p247_certificate_relevant_labels",
        "unsupported_public_discovery_promotions",
        "p272_rows_without_accepted_or_denied_coverage",
        "p272_verdict_mismatches",
        "invented_source_paths",
        "invented_joins",
        "source_digest_mismatches",
    ]
    for key in required_zero_keys:
        if counters.get(key) != 0:
            raise AuditFailure(f"{key} is not zero")

    counts = report["matrix_section_counts"]
    expected_counts = {
        "p272_source_union_records": 47,
        "p216_certificate_mutation_labels": 42,
        "p236_p216_constructor_buckets": 5,
        "p247_endpoint_dictionary_rows": 48,
    }
    if counts != expected_counts:
        raise AuditFailure(f"matrix section counts mismatch: {counts}")

    for rel in [P216_REPORT, P216_TABLE, P236_TABLE, P247_REPORT, P247_TABLE, P272_REPORT, P272_TABLE]:
        if rel not in {entry["path"] for entry in report["source_digest_checks"]}:
            raise AuditFailure(f"missing source digest coverage for {rel}")

    if len(serialize_report(report).encode("utf-8")) > 512_000:
        raise AuditFailure("JSON report exceeds compact output size limit")
    if len(csv_text.encode("utf-8")) > 512_000:
        raise AuditFailure("CSV matrix exceeds compact output size limit")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="run deterministic validation checks")
    parser.add_argument("--update-manifest", action="store_true", help="refresh artifacts/manifest.json after validation")
    args = parser.parse_args()

    root = repo_root()
    report, csv_text = build_artifacts(root)
    write_outputs(root, report, csv_text)

    if args.self_test:
        run_self_test(root, report, csv_text)

    if args.update_manifest:
        if not args.self_test:
            raise AuditFailure("--update-manifest requires --self-test")
        update_manifest(root, report)

    print(
        json.dumps(
            {
                "status": report["status"],
                "work_order_id": WORK_ORDER_ID,
                "coverage_counters": report["coverage_counters"],
                "matrix_section_counts": report["matrix_section_counts"],
            },
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
