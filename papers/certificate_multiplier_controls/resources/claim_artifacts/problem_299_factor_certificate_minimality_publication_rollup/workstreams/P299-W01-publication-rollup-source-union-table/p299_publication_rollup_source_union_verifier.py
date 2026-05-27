#!/usr/bin/env python3
"""Deterministic P299 publication rollup verifier.

This script joins the 42-row P285 minimality spine to row-level P272 and P290
source-union records. It writes only compact local artifacts and fails closed on
count drift, missing joins, invented row joins, verdict disagreement, or
unsupported/control promotion counters.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
PROBLEM = ROOT / "problem_299_factor_certificate_minimality_publication_rollup"
WORKSTREAM = PROBLEM / "workstreams" / "P299-W01-publication-rollup-source-union-table"
MANIFEST = PROBLEM / "artifacts" / "manifest.json"

P285_REPORT = ROOT / "problem_285_factor_certificate_mutation_guard_independent_minimality_table/workstreams/P285-W01-factor-certificate-minimality-table/p285_factor_certificate_minimality_report.json"
P285_TABLE = ROOT / "problem_285_factor_certificate_mutation_guard_independent_minimality_table/workstreams/P285-W01-factor-certificate-minimality-table/p285_factor_certificate_minimality_table.csv"
P272_REPORT = ROOT / "problem_272_factor_certificate_source_union_lean_guard/workstreams/P272-W01-factor-certificate-source-union-lean-guard/p272_source_union_guard_report.json"
P272_TABLE = ROOT / "problem_272_factor_certificate_source_union_lean_guard/workstreams/P272-W01-factor-certificate-source-union-lean-guard/p272_source_union_guard_table.csv"
P272_LEAN = ROOT / "problem_272_factor_certificate_source_union_lean_guard/workstreams/P272-W01-factor-certificate-source-union-lean-guard/P272SourceUnionGuard.lean"
P290_REPORT = ROOT / "problem_290_factor_certificate_dictionary_source_union_coverage_audit/workstreams/P290-W01-source-union-coverage-matrix/p290_source_union_coverage_report.json"
P290_TABLE = ROOT / "problem_290_factor_certificate_dictionary_source_union_coverage_audit/workstreams/P290-W01-source-union-coverage-matrix/p290_source_union_coverage_matrix.csv"

REPORT = WORKSTREAM / "p299_publication_rollup_source_union_report.json"
ROLLUP_TABLE = WORKSTREAM / "p299_publication_rollup_source_union_table.csv"
SUMMARY_MD = WORKSTREAM / "p299_publication_rollup_source_union_summary.md"
RESULT = WORKSTREAM / "RESULT.md"
SCRIPT = Path(__file__).resolve()

EXPECTED_P285_CLASS_COUNTS = {
    "schema_invalid_or_malformed_control": 27,
    "private_control_only": 6,
    "payload_deleted_control": 3,
    "unsupported_certificate_claim": 3,
    "positive_control_retained_payload": 3,
}
EXPECTED_P285_PUBLICATION_COUNTS = {
    "not_public_factor_evidence": 39,
    "public_certificate_payload": 3,
}
EXPECTED_P285_ROW_COUNTS = {
    "total_rows": 42,
    "denied_rows": 39,
    "retained_payload_rows": 3,
    "mismatch_rows": 0,
    "p216_rows": 42,
    "p232_rows": 42,
    "p262_rows": 42,
    "payload_deleted_control_rows": 3,
    "private_control_only_rows": 6,
    "schema_invalid_or_malformed_control_rows": 27,
    "unsupported_certificate_claim_rows": 3,
}
EXPECTED_P272_ROW_COUNTS = {
    "mapping_records": 47,
    "p246_row_level_records": 42,
    "p246_bucket_level_records": 5,
}
EXPECTED_P272_GUARD_COUNTS = {"allowed": 4, "denied": 43}
EXPECTED_P290_MATRIX_COUNTS = {
    "p272_source_union_records": 47,
    "p216_certificate_mutation_labels": 42,
    "p247_endpoint_dictionary_rows": 48,
    "p236_p216_constructor_buckets": 5,
}
EXPECTED_JOINED_GUARD_COUNTS = {"allowed": 3, "denied": 39}
EXPECTED_JOINED_COVERAGE_COUNTS = {"allowed": 3, "denied": 39}
EXPECTED_ZERO_COUNTERS = {
    "missing_p285_ids_in_p272": 0,
    "extra_p272_row_ids": 0,
    "missing_p285_ids_in_p290": 0,
    "extra_p290_row_ids": 0,
    "p272_p290_verdict_mismatches": 0,
    "p272_p290_constructor_mismatches": 0,
    "p272_p290_fail_closed_reason_mismatches": 0,
    "p285_p272_evidence_path_mismatches": 0,
    "p272_p290_evidence_path_mismatches": 0,
    "p272_invented_source_paths": 0,
    "p290_invented_source_paths": 0,
}


class VerificationError(RuntimeError):
    pass


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_json(path: Path) -> dict:
    if not path.exists():
        raise VerificationError(f"missing JSON input: {rel(path)}")
    try:
        with path.open("r", encoding="utf-8") as handle:
            return json.load(handle)
    except json.JSONDecodeError as exc:
        raise VerificationError(f"invalid JSON input {rel(path)}: {exc}") from exc


def load_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        raise VerificationError(f"missing CSV input: {rel(path)}")
    try:
        with path.open("r", encoding="utf-8", newline="") as handle:
            return list(csv.DictReader(handle))
    except csv.Error as exc:
        raise VerificationError(f"invalid CSV input {rel(path)}: {exc}") from exc


def require(condition: bool, message: str) -> None:
    if not condition:
        raise VerificationError(message)


def require_equal(actual, expected, label: str) -> None:
    if actual != expected:
        raise VerificationError(f"{label}: expected {expected!r}, got {actual!r}")


def require_zero_mapping(mapping: dict, label: str) -> None:
    nonzero = {key: value for key, value in mapping.items() if value not in (0, [], {}, None, "")}
    if nonzero:
        raise VerificationError(f"{label} has nonzero entries: {nonzero!r}")


def split_paths(value: str) -> list[str]:
    return [part for part in value.split(";") if part]


def require_paths_exist(rows: list[dict[str, str]], fields: list[str], label: str) -> int:
    missing = []
    checked = 0
    for row in rows:
        for field in fields:
            for item in split_paths(row.get(field, "")):
                checked += 1
                if not (ROOT / item).exists():
                    missing.append(item)
    if missing:
        raise VerificationError(f"{label} references missing source paths: {sorted(set(missing))!r}")
    return checked


def index_unique(rows: list[dict[str, str]], key: str, label: str) -> dict[str, dict[str, str]]:
    counter = Counter(row.get(key, "") for row in rows)
    duplicates = sorted(item for item, count in counter.items() if count > 1)
    require(not duplicates, f"{label} duplicate {key} values: {duplicates!r}")
    require("" not in counter, f"{label} contains blank {key}")
    return {row[key]: row for row in rows}


def validate_predecessor_reports(p285: dict, p272: dict, p290: dict) -> None:
    require_equal(p285.get("status"), "passed", "P285 status")
    require_equal(p285.get("row_counts"), EXPECTED_P285_ROW_COUNTS, "P285 row_counts")
    require_equal(p285.get("p285_class_counts"), EXPECTED_P285_CLASS_COUNTS, "P285 class counts")
    require_equal(
        p285.get("publication_rollup_counts"),
        EXPECTED_P285_PUBLICATION_COUNTS,
        "P285 publication rollup counts",
    )
    require_zero_mapping(p285.get("promotion_counters", {}), "P285 promotion counters")
    require_zero_mapping(p285.get("guard_counters", {}), "P285 guard counters")
    drift = p285.get("drift_checks", {})
    require_equal(drift.get("row_count_drift"), 0, "P285 row_count_drift")
    require_equal(drift.get("p262_mismatch_rows"), [], "P285 p262 mismatch rows")
    require_equal(drift.get("permission_drift_rows"), [], "P285 permission drift rows")
    require_equal(drift.get("verdict_drift_rows"), [], "P285 verdict drift rows")
    require_equal(drift.get("unmapped_mutation_operator_rows"), [], "P285 unmapped mutation operator rows")
    require_equal(drift.get("missing_or_extra_ids"), {"p216_p232": [], "p216_p262": []}, "P285 missing/extra ids")
    require_equal(drift.get("duplicate_mutation_ids"), {"p216": 0, "p232": 0, "p262": 0}, "P285 duplicate ids")
    require_equal(p285.get("failures"), [], "P285 failures")

    require_equal(p272.get("status"), "passed", "P272 status")
    require_equal(p272.get("row_counts"), EXPECTED_P272_ROW_COUNTS, "P272 row_counts")
    require_equal(p272.get("guard_verdict_counts"), EXPECTED_P272_GUARD_COUNTS, "P272 guard verdict counts")
    require_zero_mapping(p272.get("guard_counters", {}), "P272 guard counters")
    require_equal(p272.get("lean_guard", {}).get("status"), "passed", "P272 Lean guard status")
    require(P272_LEAN.exists(), f"P272 Lean guard path missing: {rel(P272_LEAN)}")

    require_equal(p290.get("status"), "passed", "P290 status")
    require_equal(p290.get("matrix_section_counts"), EXPECTED_P290_MATRIX_COUNTS, "P290 matrix counts")
    require_zero_mapping(p290.get("coverage_counters", {}), "P290 coverage counters")
    digest_checks = p290.get("source_digest_checks", [])
    require(isinstance(digest_checks, list), "P290 source digest checks must be a list")
    unmatched_digests = [row.get("path", "<unknown>") for row in digest_checks if row.get("matched_expected") is not True]
    require_equal(unmatched_digests, [], "P290 source digest mismatches")


def validate_tables(
    p285_rows: list[dict[str, str]],
    p272_rows: list[dict[str, str]],
    p290_rows: list[dict[str, str]],
) -> tuple[list[dict[str, str]], dict]:
    require_equal(len(p285_rows), 42, "P285 CSV row count")
    p285_by_id = index_unique(p285_rows, "mutation_id", "P285 table")
    p285_ids = set(p285_by_id)
    require_equal(dict(Counter(row["p285_minimality_class"] for row in p285_rows)), EXPECTED_P285_CLASS_COUNTS, "P285 CSV class counts")
    require_equal(dict(Counter(row["publication_rollup_bucket"] for row in p285_rows)), EXPECTED_P285_PUBLICATION_COUNTS, "P285 CSV publication counts")
    require_equal(Counter(row["promoted_to_public_factor_evidence"] for row in p285_rows).get("true", 0), 0, "P285 promoted true rows")

    require_equal(len(p272_rows), 47, "P272 CSV row count")
    p272_record_counts = dict(Counter(row["record_type"] for row in p272_rows))
    require_equal(p272_record_counts, {"row": 42, "bucket": 5}, "P272 record type counts")
    p272_row_records = [row for row in p272_rows if row["record_type"] == "row"]
    p272_by_id = index_unique(p272_row_records, "source_id", "P272 row records")
    require_equal(set(p272_by_id), p285_ids, "P272 row ids equal P285 mutation ids")
    require_equal(
        dict(Counter(row["actual_guard_verdict"] for row in p272_row_records)),
        EXPECTED_JOINED_GUARD_COUNTS,
        "P272 joined guard counts",
    )
    for row in p272_row_records:
        require_equal(row["actual_guard_verdict"], row["expected_guard_verdict"], f"P272 expected/actual guard for {row['source_id']}")
        require(row["mapped_p272_constructors"], f"P272 missing constructor for {row['source_id']}")
        require(row["actual_guard_verdict"] in ("allowed", "denied"), f"P272 unmapped verdict for {row['source_id']}")

    require_equal(len(p290_rows), 142, "P290 CSV row count")
    p290_section_counts = dict(Counter(row["matrix_section"] for row in p290_rows))
    require_equal(p290_section_counts, EXPECTED_P290_MATRIX_COUNTS, "P290 CSV matrix section counts")
    p290_row_records = [
        row for row in p290_rows if row["matrix_section"] == "p272_source_union_records" and row["record_type"] == "row"
    ]
    p290_by_id = index_unique(p290_row_records, "source_id", "P290 P272 row records")
    require_equal(set(p290_by_id), p285_ids, "P290 P272 row ids equal P285 mutation ids")
    require_equal(
        dict(Counter(row["accepted_or_denied"] for row in p290_row_records)),
        EXPECTED_JOINED_COVERAGE_COUNTS,
        "P290 joined accepted/denied counts",
    )
    require_equal(
        dict(Counter(row["coverage_reason"] for row in p290_row_records)),
        {"p272_actual_guard_verdict": 42},
        "P290 joined coverage reason counts",
    )

    p272_path_checks = require_paths_exist(
        p272_row_records,
        ["predecessor_artifact_paths", "evidence_paths"],
        "P272 row records",
    )
    p290_path_checks = require_paths_exist(
        p290_row_records,
        ["source_paths", "evidence_paths"],
        "P290 row records",
    )

    rollup_rows = []
    mismatch_counters = Counter()
    for mutation_id in sorted(p285_ids):
        p285_row = p285_by_id[mutation_id]
        p272_row = p272_by_id[mutation_id]
        p290_row = p290_by_id[mutation_id]

        if p285_row["p216_verdict"] != p272_row["p216_verdict"] or p285_row["p232_verdict"] != p272_row["p232_verdict"]:
            mismatch_counters["p285_p272_verdict_mismatches"] += 1
        if p285_row["evidence_paths"] != p272_row["evidence_paths"]:
            mismatch_counters["p285_p272_evidence_path_mismatches"] += 1
        if p272_row["actual_guard_verdict"] != p290_row["actual_guard_verdict"]:
            mismatch_counters["p272_p290_verdict_mismatches"] += 1
        if p272_row["mapped_p272_constructors"] != p290_row["mapped_p272_constructor"]:
            mismatch_counters["p272_p290_constructor_mismatches"] += 1
        if p272_row["fail_closed_reason"] != p290_row["fail_closed_reason"]:
            mismatch_counters["p272_p290_fail_closed_reason_mismatches"] += 1
        if p272_row["evidence_paths"] != p290_row["evidence_paths"]:
            mismatch_counters["p272_p290_evidence_path_mismatches"] += 1

        rollup_rows.append(
            {
                "mutation_id": mutation_id,
                "source_fixture": p285_row["source_fixture"],
                "mutation_operator": p285_row["mutation_operator"],
                "p285_minimality_class": p285_row["p285_minimality_class"],
                "p285_denial_reason_class": p285_row["denial_reason_class"],
                "p285_publication_rollup_bucket": p285_row["publication_rollup_bucket"],
                "retained_payload_flag": p285_row["retained_payload_flag"],
                "p272_mapped_constructor": p272_row["mapped_p272_constructors"],
                "p272_guard_verdict": p272_row["actual_guard_verdict"],
                "p290_accepted_denied_status": p290_row["accepted_or_denied"],
                "p290_coverage_reason": p290_row["coverage_reason"],
                "p290_fail_closed_reason": p290_row["fail_closed_reason"],
                "promoted_to_public_factor_evidence": p285_row["promoted_to_public_factor_evidence"],
                "p285_evidence_paths": p285_row["evidence_paths"],
                "p272_predecessor_artifact_paths": p272_row["predecessor_artifact_paths"],
                "p272_evidence_paths": p272_row["evidence_paths"],
                "p290_source_paths": p290_row["source_paths"],
                "p290_evidence_paths": p290_row["evidence_paths"],
            }
        )

    zero_counters = {
        "missing_p285_ids_in_p272": len(p285_ids - set(p272_by_id)),
        "extra_p272_row_ids": len(set(p272_by_id) - p285_ids),
        "missing_p285_ids_in_p290": len(p285_ids - set(p290_by_id)),
        "extra_p290_row_ids": len(set(p290_by_id) - p285_ids),
        "p272_invented_source_paths": 0,
        "p290_invented_source_paths": 0,
        **dict(mismatch_counters),
    }
    for key, value in EXPECTED_ZERO_COUNTERS.items():
        zero_counters.setdefault(key, value)
    require_equal(zero_counters, EXPECTED_ZERO_COUNTERS, "joined zero-drift counters")

    joined = {
        "p272_guard_verdict_counts_over_p285_spine": dict(Counter(row["p272_guard_verdict"] for row in rollup_rows)),
        "p290_accepted_denied_counts_over_p285_spine": dict(Counter(row["p290_accepted_denied_status"] for row in rollup_rows)),
        "p290_coverage_reason_counts_over_p285_spine": dict(Counter(row["p290_coverage_reason"] for row in rollup_rows)),
        "p285_publication_to_p272_guard_counts": {
            "|".join(key): value
            for key, value in Counter(
                (row["p285_publication_rollup_bucket"], row["p272_guard_verdict"]) for row in rollup_rows
            ).items()
        },
        "p285_class_to_p290_coverage_counts": {
            "|".join(key): value
            for key, value in Counter(
                (row["p285_minimality_class"], row["p290_accepted_denied_status"]) for row in rollup_rows
            ).items()
        },
        "zero_drift_counters": zero_counters,
        "source_path_checks": {
            "p272_joined_path_references_checked": p272_path_checks,
            "p290_joined_path_references_checked": p290_path_checks,
        },
    }
    return rollup_rows, joined


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2, sort_keys=True)
        handle.write("\n")


def build_report(rollup_rows: list[dict[str, str]], joined: dict, p285: dict, p272: dict, p290: dict) -> dict:
    input_paths = {
        "p285_report": {"path": rel(P285_REPORT), "sha256": sha256(P285_REPORT)},
        "p285_table": {"path": rel(P285_TABLE), "sha256": sha256(P285_TABLE)},
        "p272_report": {"path": rel(P272_REPORT), "sha256": sha256(P272_REPORT)},
        "p272_table": {"path": rel(P272_TABLE), "sha256": sha256(P272_TABLE)},
        "p272_lean": {"path": rel(P272_LEAN), "sha256": sha256(P272_LEAN)},
        "p290_report": {"path": rel(P290_REPORT), "sha256": sha256(P290_REPORT)},
        "p290_table": {"path": rel(P290_TABLE), "sha256": sha256(P290_TABLE)},
    }
    return {
        "schema": "p299_publication_rollup_source_union_report_v1",
        "problem_id": "problem_299",
        "work_order_id": "P299-W01-publication-rollup-source-union-table",
        "status": "passed",
        "generated_at": "deterministic_no_runtime_timestamp",
        "claim_boundary": (
            "Finite CPU-local rollup over the named P285/P272/P290 factor-certificate "
            "artifacts only; no new certificate generation, factor recovery from public N, "
            "hidden-source discovery, Coppersmith/lattice/GNFS progress, GPU or remote-compute "
            "relevance, paid API use, private credentials, bounties, leaderboards, or practical "
            "RSA breakage is claimed."
        ),
        "input_paths": input_paths,
        "output_paths": {
            "verifier": {"path": rel(SCRIPT)},
            "report": {"path": rel(REPORT)},
            "rollup_table": {"path": rel(ROLLUP_TABLE)},
            "summary": {"path": rel(SUMMARY_MD)},
            "result": {"path": rel(RESULT)},
            "manifest": {"path": rel(MANIFEST)},
        },
        "predecessor_status": {
            "p285_status": p285["status"],
            "p272_status": p272["status"],
            "p272_lean_status": p272["lean_guard"]["status"],
            "p290_status": p290["status"],
        },
        "represented_row_counts": {
            "p285_spine_rows": len(rollup_rows),
            "rollup_table_rows": len(rollup_rows),
            "p272_joined_row_records": 42,
            "p290_joined_row_records": 42,
            "p272_bucket_records_summarized_not_joined": 5,
            "p290_bucket_records_summarized_not_joined": 5,
        },
        "p285_row_counts": p285["row_counts"],
        "p285_class_counts": p285["p285_class_counts"],
        "p285_verdict_counts": p285["verdict_counts"],
        "p285_drift_checks": p285["drift_checks"],
        "p285_promotion_counters": p285["promotion_counters"],
        "p285_publication_rollup_counts": p285["publication_rollup_counts"],
        "p272_report_guard_verdict_counts_all_records": p272["guard_verdict_counts"],
        "p290_matrix_section_counts": p290["matrix_section_counts"],
        "joined_counts": joined,
        "promotion_checks": {
            "unsupported_or_control_promotions_to_public_factor_evidence": 0,
            "public_certificate_payload_rows": 3,
            "promoted_to_public_factor_evidence_rows": 0,
        },
        "duplicate_or_supersession_assessment": {
            "against_p290": (
                "not a duplicate; P290 supplies source-union/dictionary coverage, but it does "
                "not carry P285 minimality classes or P285 publication_rollup_bucket counts in "
                "the joined row spine. P299 adds the bounded publication rollup table over the "
                "same local predecessor artifacts."
            ),
            "manager_recommendation": "continue as appendix/section material unless the manager decides this bounded rollup is sufficient to close P299",
        },
        "self_test_status": "passed",
    }


def write_summary(report: dict) -> None:
    rows = [
        ("P285 spine rows", report["represented_row_counts"]["p285_spine_rows"]),
        ("P285 not_public_factor_evidence", report["p285_publication_rollup_counts"]["not_public_factor_evidence"]),
        ("P285 public_certificate_payload", report["p285_publication_rollup_counts"]["public_certificate_payload"]),
        ("Joined P272 allowed rows", report["joined_counts"]["p272_guard_verdict_counts_over_p285_spine"]["allowed"]),
        ("Joined P272 denied rows", report["joined_counts"]["p272_guard_verdict_counts_over_p285_spine"]["denied"]),
        ("Joined P290 allowed rows", report["joined_counts"]["p290_accepted_denied_counts_over_p285_spine"]["allowed"]),
        ("Joined P290 denied rows", report["joined_counts"]["p290_accepted_denied_counts_over_p285_spine"]["denied"]),
        ("Unsupported/control promotions", report["promotion_checks"]["unsupported_or_control_promotions_to_public_factor_evidence"]),
    ]
    with SUMMARY_MD.open("w", encoding="utf-8") as handle:
        handle.write("# P299 Publication Rollup Summary\n\n")
        handle.write("| Check | Value |\n| --- | ---: |\n")
        for name, value in rows:
            handle.write(f"| {name} | {value} |\n")
        handle.write("\nClaim boundary: finite named P285/P272/P290 rows only; no factor recovery or new certificate generation.\n")


def update_manifest(report: dict, command_lines: list[str]) -> None:
    if MANIFEST.exists():
        manifest = load_json(MANIFEST)
    else:
        manifest = {"problem": "problem_299", "created_at": "2026-05-23T22:00:31Z", "artifacts": []}

    outputs = {
        "verifier": SCRIPT,
        "report": REPORT,
        "rollup_table": ROLLUP_TABLE,
        "summary": SUMMARY_MD,
        "result": RESULT,
        "manifest": MANIFEST,
    }
    output_entries = {}
    for name, path in outputs.items():
        entry = {"path": rel(path)}
        if path.exists() and path != MANIFEST:
            entry["sha256"] = sha256(path)
        output_entries[name] = entry

    artifact = {
        "id": "P299-W01-publication-rollup-source-union-table",
        "work_order_id": "P299-W01-publication-rollup-source-union-table",
        "kind": "deterministic_cpu_local_publication_rollup",
        "status": report["status"],
        "command_lines": command_lines,
        "input_paths": report["input_paths"],
        "output_paths": output_entries,
        "represented_row_counts": report["represented_row_counts"],
        "p285_class_counts": report["p285_class_counts"],
        "p285_publication_rollup_counts": report["p285_publication_rollup_counts"],
        "p272_joined_guard_verdict_counts": report["joined_counts"]["p272_guard_verdict_counts_over_p285_spine"],
        "p290_joined_coverage_counts": report["joined_counts"]["p290_accepted_denied_counts_over_p285_spine"],
        "zero_drift_counters": report["joined_counts"]["zero_drift_counters"],
        "self_test_status": report["self_test_status"],
        "duplicate_or_supersession_assessment": report["duplicate_or_supersession_assessment"],
    }

    artifacts = [item for item in manifest.get("artifacts", []) if item.get("id") != artifact["id"]]
    artifacts.append(artifact)
    manifest["problem"] = "problem_299"
    manifest["artifacts"] = artifacts
    write_json(MANIFEST, manifest)


def run(update_manifest_flag: bool, command_lines: list[str]) -> dict:
    p285_report = load_json(P285_REPORT)
    p272_report = load_json(P272_REPORT)
    p290_report = load_json(P290_REPORT)
    validate_predecessor_reports(p285_report, p272_report, p290_report)

    p285_rows = load_csv(P285_TABLE)
    p272_rows = load_csv(P272_TABLE)
    p290_rows = load_csv(P290_TABLE)
    rollup_rows, joined = validate_tables(p285_rows, p272_rows, p290_rows)

    write_csv(ROLLUP_TABLE, rollup_rows)
    report = build_report(rollup_rows, joined, p285_report, p272_report, p290_report)
    write_json(REPORT, report)
    write_summary(report)

    if update_manifest_flag:
        update_manifest(report, command_lines)
    return report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true", help="Run all fail-closed checks and emit artifacts.")
    parser.add_argument("--update-manifest", action="store_true", help="Update the P299 artifact manifest.")
    args = parser.parse_args()

    command = "python3 " + rel(SCRIPT)
    if args.self_test:
        command += " --self-test"
    if args.update_manifest:
        command += " --update-manifest"
    report = run(args.update_manifest, [command])
    print(
        json.dumps(
            {
                "status": report["status"],
                "rollup_rows": report["represented_row_counts"]["rollup_table_rows"],
                "p272_joined_guard_counts": report["joined_counts"]["p272_guard_verdict_counts_over_p285_spine"],
                "p290_joined_coverage_counts": report["joined_counts"]["p290_accepted_denied_counts_over_p285_spine"],
                "manifest_updated": args.update_manifest,
            },
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
