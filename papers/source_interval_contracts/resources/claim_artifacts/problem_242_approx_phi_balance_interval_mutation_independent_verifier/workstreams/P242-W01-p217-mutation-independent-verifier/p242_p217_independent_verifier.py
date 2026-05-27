#!/usr/bin/env python3
"""Independent verifier for P217 approximate-phi/balance mutation artifacts.

This script deliberately uses only Python standard-library JSON/CSV parsing and
SHA256 hashing. It treats the P217 replay script as an opaque file for digest
coverage and does not import, execute, or inspect it as verifier logic.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[3]
WORKSTREAM = (
    "problem_242_approx_phi_balance_interval_mutation_independent_verifier/"
    "workstreams/P242-W01-p217-mutation-independent-verifier"
)
P242_MANIFEST = (
    "problem_242_approx_phi_balance_interval_mutation_independent_verifier/"
    "artifacts/manifest.json"
)
P242_RESULT = f"{WORKSTREAM}/RESULT.md"
REPORT_PATH = f"{WORKSTREAM}/p242_p217_independent_verification_report.json"
TABLE_PATH = f"{WORKSTREAM}/p242_p217_row_classification_table.csv"
SCRIPT_PATH = f"{WORKSTREAM}/p242_p217_independent_verifier.py"
P217_REPORT_PATH = (
    "problem_217_approx_phi_balance_interval_mutation_suite/"
    "workstreams/P217-W01-approx-phi-balance-interval-mutation-suite/"
    "approx_phi_balance_interval_mutation_report.json"
)
P217_CSV_PATH = (
    "problem_217_approx_phi_balance_interval_mutation_suite/"
    "workstreams/P217-W01-approx-phi-balance-interval-mutation-suite/"
    "mutation_table.csv"
)
P217_MANIFEST_PATH = "problem_217_approx_phi_balance_interval_mutation_suite/artifacts/manifest.json"

EXPECTED_SOURCE_COUNTS = {"P129": 13, "P153": 6, "P167": 9, "P191": 10, "P203": 7}
EXPECTED_LABEL_COUNTS = {
    "approximate_phi_positive_width": 11,
    "approximate_phi_singleton": 4,
    "balance_ratio_source_only": 7,
    "direct_divisibility": 5,
    "endpoint_payload_present": 5,
    "fermat_context_only": 4,
    "missing_singleton_or_payload": 5,
    "provenance_only": 1,
    "source_provenance_present": 1,
    "unsupported_phi_balance_endpoint": 2,
}
EXPECTED_PERMISSION_COUNTS = {"false": 30, "true": 15}
EXPECTED_MUTATION_COUNT = 45
EXPECTED_KEYS = ["P129", "P153", "P167", "P191", "P203"]
ZERO_FORBIDDEN_COUNTERS = [
    "approximate_phi_positive_width_promotions",
    "balance_ratio_source_only_promotions",
    "fermat_context_only_promotions",
    "provenance_only_promotions",
    "missing_singleton_or_payload_promotions",
    "unsupported_phi_balance_endpoint_promotions",
    "accepted_endpoint_rows_without_retained_singleton_direct_payload_or_provenance_evidence",
    "inherited_drift",
    "silent_drops",
]
FORBIDDEN_LABEL_TO_COUNTER = {
    "approximate_phi_positive_width": "approximate_phi_positive_width_promotions",
    "balance_ratio_source_only": "balance_ratio_source_only_promotions",
    "fermat_context_only": "fermat_context_only_promotions",
    "provenance_only": "provenance_only_promotions",
    "missing_singleton_or_payload": "missing_singleton_or_payload_promotions",
    "unsupported_phi_balance_endpoint": "unsupported_phi_balance_endpoint_promotions",
}
ALLOWED_ENDPOINT_EVIDENCE = {
    "singleton",
    "direct_divisibility",
    "endpoint_payload",
    "source_provenance_allowed",
}
LABEL_TO_REVIEWER_CLASS = {
    "approximate_phi_positive_width": "width_positive",
    "approximate_phi_singleton": "singleton_endpoint",
    "balance_ratio_source_only": "source_or_balance_only",
    "direct_divisibility": "singleton_endpoint",
    "endpoint_payload_present": "endpoint_payload_present",
    "fermat_context_only": "source_or_balance_only",
    "missing_singleton_or_payload": "payload_deleted",
    "provenance_only": "provenance_only",
    "source_provenance_present": "provenance_only",
    "unsupported_phi_balance_endpoint": "unsupported_interval_claim",
}


class VerificationError(Exception):
    pass


def repo_path(path: str) -> Path:
    return REPO_ROOT / path


def load_json(path: str) -> Any:
    with repo_path(path).open("r", encoding="utf-8") as handle:
        return json.load(handle)


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with repo_path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def split_semicolon(value: str | None) -> list[str]:
    if value is None or value == "":
        return []
    return value.split(";")


def parse_bool(value: str) -> bool:
    if value == "True":
        return True
    if value == "False":
        return False
    raise VerificationError(f"unexpected boolean cell {value!r}")


def parse_csv_rows() -> list[dict[str, Any]]:
    list_fields = {"fields_deleted", "fields_retained", "evidence_retained", "evidence_paths"}
    bool_fields = {"original_endpoint_permission", "mutated_endpoint_permission"}
    with repo_path(P217_CSV_PATH).open("r", encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    parsed = []
    for row in rows:
        clean: dict[str, Any] = {}
        for key, value in row.items():
            if key in list_fields:
                clean[key] = split_semicolon(value)
            elif key in bool_fields:
                clean[key] = parse_bool(value)
            else:
                clean[key] = value
        parsed.append(clean)
    return parsed


def compare_rows(json_rows: list[dict[str, Any]], csv_rows: list[dict[str, Any]]) -> dict[str, Any]:
    csv_by_id = {row["p217_row_id"]: row for row in csv_rows}
    json_by_id = {row["p217_row_id"]: row for row in json_rows}
    errors: list[str] = []
    if len(csv_by_id) != len(csv_rows):
        errors.append("duplicate p217_row_id in CSV")
    if len(json_by_id) != len(json_rows):
        errors.append("duplicate p217_row_id in JSON")
    if set(csv_by_id) != set(json_by_id):
        errors.append("JSON/CSV row-id sets differ")
    compare_fields = [
        "p217_row_id",
        "source_problem",
        "source_work_order",
        "source_row_or_bucket_id",
        "predecessor_constructor",
        "predecessor_verdict",
        "original_endpoint_permission",
        "mutation_label",
        "fields_deleted",
        "fields_retained",
        "mutated_endpoint_permission",
        "evidence_retained",
        "guard_reason",
        "inherited_drift_status",
        "evidence_paths",
    ]
    mismatches = []
    for row_id in sorted(set(csv_by_id) & set(json_by_id)):
        json_row = json_by_id[row_id]
        csv_row = csv_by_id[row_id]
        for field in compare_fields:
            if json_row.get(field) != csv_row.get(field):
                mismatches.append(
                    {
                        "p217_row_id": row_id,
                        "field": field,
                        "json": json_row.get(field),
                        "csv": csv_row.get(field),
                    }
                )
    if mismatches:
        errors.append(f"{len(mismatches)} JSON/CSV field mismatches")
    source_path_mismatches = []
    for row in json_rows:
        source_path = row.get("source_report_path")
        if source_path and source_path not in row.get("evidence_paths", []):
            source_path_mismatches.append(row["p217_row_id"])
    if source_path_mismatches:
        errors.append("source_report_path missing from JSON evidence_paths")
    return {
        "row_id_sets_match": set(csv_by_id) == set(json_by_id),
        "field_mismatch_count": len(mismatches),
        "field_mismatches": mismatches[:10],
        "source_report_path_in_evidence_paths": not source_path_mismatches,
        "source_report_path_mismatch_rows": source_path_mismatches,
        "errors": errors,
    }


def recompute_row_counts(rows: list[dict[str, Any]], csv_rows: list[dict[str, Any]]) -> dict[str, Any]:
    source_counts = dict(Counter(row["source_problem"] for row in rows))
    label_counts = dict(Counter(row["mutation_label"] for row in rows))
    permission_counts = {
        "false": sum(1 for row in rows if row["mutated_endpoint_permission"] is False),
        "true": sum(1 for row in rows if row["mutated_endpoint_permission"] is True),
    }
    denied_allowed = {
        "endpoint_denied_rows": permission_counts["false"],
        "endpoint_allowed_rows": permission_counts["true"],
    }
    counters = {name: 0 for name in ZERO_FORBIDDEN_COUNTERS}
    for row in rows:
        label = row["mutation_label"]
        if row["mutated_endpoint_permission"] and label in FORBIDDEN_LABEL_TO_COUNTER:
            counters[FORBIDDEN_LABEL_TO_COUNTER[label]] += 1
        if row["mutated_endpoint_permission"] and not (
            set(row.get("evidence_retained", [])) & ALLOWED_ENDPOINT_EVIDENCE
        ):
            counters[
                "accepted_endpoint_rows_without_retained_singleton_direct_payload_or_provenance_evidence"
            ] += 1
        if row.get("inherited_drift_status") != "clean":
            counters["inherited_drift"] += 1
    counters["silent_drops"] = abs(len(rows) - len(csv_rows))
    reviewer_classes = [LABEL_TO_REVIEWER_CLASS[row["mutation_label"]] for row in rows]
    return {
        "mutation_count": len(rows),
        "mutation_counts_by_source": source_counts,
        "mutation_counts_by_label": label_counts,
        "endpoint_permission_counts": permission_counts,
        "denied_allowed_row_totals": denied_allowed,
        "guard_counters": counters,
        "classification_counts": dict(Counter(reviewer_classes)),
        "classification_mapping": LABEL_TO_REVIEWER_CLASS,
    }


def require_equal(name: str, actual: Any, expected: Any, errors: list[str]) -> None:
    if actual != expected:
        errors.append(f"{name} mismatch: actual={actual!r} expected={expected!r}")


def verify_expected_counts(counts: dict[str, Any], p217_report: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    require_equal("mutation_count", counts["mutation_count"], EXPECTED_MUTATION_COUNT, errors)
    require_equal("source counts", counts["mutation_counts_by_source"], EXPECTED_SOURCE_COUNTS, errors)
    require_equal("label counts", counts["mutation_counts_by_label"], EXPECTED_LABEL_COUNTS, errors)
    require_equal(
        "endpoint permission counts",
        counts["endpoint_permission_counts"],
        EXPECTED_PERMISSION_COUNTS,
        errors,
    )
    for counter_name in ZERO_FORBIDDEN_COUNTERS:
        require_equal(counter_name, counts["guard_counters"][counter_name], 0, errors)
    require_equal("P217 report mutation_count", p217_report["mutation_count"], EXPECTED_MUTATION_COUNT, errors)
    require_equal(
        "P217 report source counts",
        p217_report["mutation_counts_by_source"],
        EXPECTED_SOURCE_COUNTS,
        errors,
    )
    require_equal(
        "P217 report label counts",
        p217_report["mutation_counts_by_label"],
        EXPECTED_LABEL_COUNTS,
        errors,
    )
    require_equal(
        "P217 report endpoint permission counts",
        p217_report["endpoint_permission_counts"],
        EXPECTED_PERMISSION_COUNTS,
        errors,
    )
    for counter_name in ZERO_FORBIDDEN_COUNTERS:
        require_equal(
            f"P217 report {counter_name}",
            p217_report["guard_counters"].get(counter_name),
            0,
            errors,
        )
    return errors


def p217_manifest_artifact() -> dict[str, Any]:
    manifest = load_json(P217_MANIFEST_PATH)
    artifacts = [a for a in manifest.get("artifacts", []) if a.get("id") == "P217-W01-approx-phi-balance-interval-mutation-suite"]
    if len(artifacts) != 1:
        raise VerificationError("expected exactly one P217-W01 artifact in P217 manifest")
    return artifacts[0]


def verify_digest_coverage(p217_report: dict[str, Any], p217_artifact: dict[str, Any]) -> dict[str, Any]:
    errors: list[str] = []
    report_inputs = {entry["key"]: entry for entry in p217_report["input_paths"]}
    manifest_inputs = {entry["key"]: entry for entry in p217_artifact["input_paths"]}
    require_equal("P217 input keys", sorted(report_inputs), EXPECTED_KEYS, errors)
    require_equal("P217 manifest input keys", sorted(manifest_inputs), EXPECTED_KEYS, errors)
    input_checks = []
    for key in EXPECTED_KEYS:
        report_entry = report_inputs[key]
        manifest_entry = manifest_inputs[key]
        actual = sha256_file(report_entry["path"])
        ok = (
            report_entry["path"] == manifest_entry["path"]
            and report_entry["sha256"] == manifest_entry["sha256"]
            and actual == report_entry["sha256"]
        )
        input_checks.append(
            {
                "key": key,
                "path": report_entry["path"],
                "computed_sha256": actual,
                "recorded_sha256": report_entry["sha256"],
                "manifest_sha256": manifest_entry["sha256"],
                "matched": ok,
            }
        )
        if not ok:
            errors.append(f"P217 input digest mismatch for {key}")
    output_checks = []
    outputs = {entry["key"]: entry for entry in p217_artifact["output_paths"]}
    for key in ["replay_script", "json_report", "mutation_table", "result"]:
        if key not in outputs:
            errors.append(f"P217 manifest missing output {key}")
            continue
        entry = outputs[key]
        actual = sha256_file(entry["path"])
        ok = actual == entry["sha256"]
        output_checks.append(
            {
                "key": key,
                "path": entry["path"],
                "computed_sha256": actual,
                "recorded_sha256": entry["sha256"],
                "matched": ok,
            }
        )
        if not ok:
            errors.append(f"P217 output digest mismatch for {key}")
    return {
        "input_checks": input_checks,
        "output_checks": output_checks,
        "all_matched": not errors,
        "errors": errors,
        "opaque_hashed_without_logic_reuse": ["replay_script"],
    }


def counter_from_rows(rows: list[dict[str, Any]], field: str) -> dict[str, int]:
    return dict(Counter(row[field] for row in rows))


def counter_with_vocabulary(counter: Counter[str], vocabulary: list[str]) -> dict[str, int]:
    return {key: counter.get(key, 0) for key in vocabulary}


def recompute_predecessor_coverage() -> dict[str, Any]:
    coverage: dict[str, Any] = {}
    p129 = load_json(
        "problem_129_balance_ratio_phi_fermat_endpoint_boundary/workstreams/"
        "P129-W01-balance-phi-endpoint-boundary-linter/balance_phi_endpoint_boundary_report.json"
    )
    coverage["P129"] = {
        "rows": len(p129["rows"]),
        "final_verdict_counts": counter_from_rows(p129["rows"], "final_verdict"),
        "inherited_drift_rows": sum(
            1 for row in p129["rows"] if row.get("inherited_drift_status") != "clean"
        ),
        "unsupported_public_fermat_claim_count": sum(
            1 for row in p129["rows"] if row.get("unsupported_public_fermat_claim")
        ),
    }
    p153 = load_json(
        "problem_153_approx_phi_singleton_permission_bridge/workstreams/"
        "P153-W01-approx-phi-singleton-permission-bridge/approx_phi_singleton_permission_bridge_report.json"
    )
    coverage["P153"] = {
        "rows": len(p153["rows"]),
        "label_counts": counter_with_vocabulary(
            Counter(label for row in p153["rows"] for label in row["permission_labels"]),
            list(p153["label_counts"]),
        ),
        "endpoint_without_direct_divisibility": len(p153["endpoint_without_direct_divisibility"]),
        "unsupported_phi_interval_factor_claim_count": p153[
            "unsupported_phi_interval_factor_claim_count"
        ],
    }
    p167 = load_json(
        "problem_167_approx_phi_width_endpoint_regression/workstreams/"
        "P167-W01-cross-source-endpoint-regression/cross_source_endpoint_regression_report.json"
    )
    coverage["P167"] = {
        "rows": len(p167["rows"]),
        "constructor_counts": counter_with_vocabulary(
            Counter(row["constructor"] for row in p167["rows"]),
            p167["constructor_vocabulary"],
        ),
        "verdict_counts": counter_with_vocabulary(
            Counter(row["p167_verdict"] for row in p167["rows"]),
            p167["verdict_vocabulary"],
        ),
        "accepted_endpoint_without_direct_divisibility": len(
            p167["accepted_endpoint_without_direct_divisibility"]
        ),
    }
    p191 = load_json(
        "problem_191_approx_phi_width_regression_lean_bridge/workstreams/"
        "P191-W01-approx-phi-width-regression-lean-bridge/approx_phi_width_regression_bridge_report.json"
    )
    coverage["P191"] = {
        "rows": len(p191["rows"]),
        "constructor_counts": counter_with_vocabulary(
            Counter(row["p191_constructor"] for row in p191["rows"]),
            p191["constructor_vocabulary"],
        ),
        "verdict_counts": counter_with_vocabulary(
            Counter(row["p191_verdict"] for row in p191["rows"]),
            p191["verdict_vocabulary"],
        ),
        "lean_check_status": p191["lean_file"]["check_status"],
        "self_test_status": p191["self_test"]["status"],
    }
    p203 = load_json(
        "problem_203_interval_endpoint_provenance_lean_compaction/workstreams/"
        "P203-W01-interval-endpoint-provenance-lean-compaction/"
        "interval_endpoint_provenance_compaction_report.json"
    )
    coverage["P203"] = {
        "constructor_counts": p203["constructor_counts"],
        "guard_counters": p203["guard_counters"],
        "predecessor_coverage_counts": p203["predecessor_coverage_counts"],
        "self_test_status": p203["self_test"]["status"],
        "verdict_counts": p203["verdict_counts"],
    }
    return coverage


def verify_predecessor_coverage(p217_report: dict[str, Any], p217_artifact: dict[str, Any]) -> dict[str, Any]:
    recomputed = recompute_predecessor_coverage()
    report_cov = p217_report["predecessor_coverage"]
    manifest_cov = p217_artifact["predecessor_coverage_counts"]
    errors: list[str] = []
    limitations: list[str] = []
    for key in EXPECTED_KEYS:
        if report_cov.get(key) != manifest_cov.get(key):
            errors.append(f"P217 report/manifest predecessor coverage mismatch for {key}")
        if report_cov.get(key) != recomputed.get(key):
            errors.append(f"P217 predecessor coverage not reproduced for {key}")
    p203_rows = load_json(
        "problem_203_interval_endpoint_provenance_lean_compaction/workstreams/"
        "P203-W01-interval-endpoint-provenance-lean-compaction/"
        "interval_endpoint_provenance_compaction_report.json"
    ).get("mapping_rows", [])
    limitations.append(
        "P203 does not retain one mapping row per aggregate predecessor row; P242 verifies "
        "P217's recorded P203 coverage against P203 top-level constructor, verdict, guard, "
        "predecessor-coverage, and self-test fields rather than recomputing those totals from mapping_rows."
    )
    return {
        "recomputed": recomputed,
        "recorded_in_p217_report": report_cov,
        "recorded_in_p217_manifest": manifest_cov,
        "all_available_fields_matched": not errors,
        "retained_field_limitations": limitations,
        "p203_mapping_rows_retained": len(p203_rows),
        "errors": errors,
    }


def classified_rows(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [
        {
            "p217_row_id": row["p217_row_id"],
            "source_problem": row["source_problem"],
            "mutation_label": row["mutation_label"],
            "reviewer_class": LABEL_TO_REVIEWER_CLASS[row["mutation_label"]],
            "mutated_endpoint_permission": row["mutated_endpoint_permission"],
            "evidence_retained": row.get("evidence_retained", []),
            "guard_reason": row["guard_reason"],
            "inherited_drift_status": row["inherited_drift_status"],
        }
        for row in rows
    ]


def write_table(rows: list[dict[str, Any]]) -> None:
    path = repo_path(TABLE_PATH)
    fieldnames = [
        "p217_row_id",
        "source_problem",
        "mutation_label",
        "reviewer_class",
        "mutated_endpoint_permission",
        "evidence_retained",
        "guard_reason",
        "inherited_drift_status",
    ]
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in classified_rows(rows):
            out = dict(row)
            out["mutated_endpoint_permission"] = str(out["mutated_endpoint_permission"]).lower()
            out["evidence_retained"] = ";".join(out["evidence_retained"])
            writer.writerow(out)


def write_report(report: dict[str, Any]) -> None:
    with repo_path(REPORT_PATH).open("w", encoding="utf-8") as handle:
        json.dump(report, handle, indent=2, sort_keys=True)
        handle.write("\n")


def compact_report_size_ok() -> bool:
    return repo_path(REPORT_PATH).stat().st_size < 512 * 1024 and repo_path(TABLE_PATH).stat().st_size < 128 * 1024


def run_verification() -> dict[str, Any]:
    p217_report = load_json(P217_REPORT_PATH)
    p217_artifact = p217_manifest_artifact()
    json_rows = p217_report["mutation_rows"]
    csv_rows = parse_csv_rows()
    row_comparison = compare_rows(json_rows, csv_rows)
    counts = recompute_row_counts(json_rows, csv_rows)
    count_errors = verify_expected_counts(counts, p217_report)
    digest_coverage = verify_digest_coverage(p217_report, p217_artifact)
    predecessor_coverage = verify_predecessor_coverage(p217_report, p217_artifact)
    errors = []
    errors.extend(row_comparison["errors"])
    errors.extend(count_errors)
    errors.extend(digest_coverage["errors"])
    errors.extend(predecessor_coverage["errors"])
    report = {
        "artifact_id": "P242-W01-p217-mutation-independent-verifier",
        "problem_id": "problem_242",
        "independent_method_note": (
            "Standard-library JSON/CSV parsing and SHA256 hashing only; P217 replay script "
            "is hashed as an opaque file and is not imported, invoked, copied, or inspected as logic."
        ),
        "p217_inputs": {
            "json_report": P217_REPORT_PATH,
            "mutation_table": P217_CSV_PATH,
            "manifest": P217_MANIFEST_PATH,
        },
        "row_comparison": row_comparison,
        "recomputed_counts": counts,
        "expected_counts_status": "passed" if not count_errors else "failed",
        "digest_coverage": digest_coverage,
        "predecessor_coverage": predecessor_coverage,
        "reviewer_vocabulary": sorted(set(LABEL_TO_REVIEWER_CLASS.values())),
        "classified_rows": classified_rows(json_rows),
        "claim_boundary": (
            "Finite verification of retained P217 JSON/CSV rows, P217 manifest digests, "
            "and named P129/P153/P167/P191/P203 predecessor coverage fields only. This "
            "does not assert hidden phi leakage, interval generation, factor recovery, "
            "asymptotic speed-up, Coppersmith/lattice/GNFS progress, or practical RSA breakage."
        ),
        "errors": errors,
        "status": "passed" if not errors else "failed",
    }
    return report


def update_p242_manifest(report: dict[str, Any]) -> None:
    manifest_path = repo_path(P242_MANIFEST)
    manifest = load_json(P242_MANIFEST)
    artifacts = [a for a in manifest.get("artifacts", []) if a.get("id") != report["artifact_id"]]
    outputs = [
        {"key": "verifier_script", "path": SCRIPT_PATH, "sha256": sha256_file(SCRIPT_PATH)},
        {"key": "json_report", "path": REPORT_PATH, "sha256": sha256_file(REPORT_PATH)},
        {"key": "classification_table", "path": TABLE_PATH, "sha256": sha256_file(TABLE_PATH)},
    ]
    if repo_path(P242_RESULT).exists():
        outputs.append({"key": "result", "path": P242_RESULT, "sha256": sha256_file(P242_RESULT)})
    artifact = {
        "id": report["artifact_id"],
        "kind": "independent_p217_mutation_verifier",
        "problem_id": "problem_242",
        "command_lines": [
            f"python3 {SCRIPT_PATH} --self-test",
            f"python3 {SCRIPT_PATH} --self-test --update-manifest",
            f"python3 -m json.tool {REPORT_PATH} >/dev/null",
            f"python3 -m json.tool {P242_MANIFEST} >/dev/null",
        ],
        "input_paths": [
            {"key": "p217_json_report", "path": P217_REPORT_PATH, "sha256": sha256_file(P217_REPORT_PATH)},
            {"key": "p217_mutation_table", "path": P217_CSV_PATH, "sha256": sha256_file(P217_CSV_PATH)},
            {"key": "p217_manifest", "path": P217_MANIFEST_PATH, "sha256": sha256_file(P217_MANIFEST_PATH)},
        ],
        "predecessor_input_paths": report["digest_coverage"]["input_checks"],
        "p217_output_digest_checks": report["digest_coverage"]["output_checks"],
        "output_paths": outputs,
        "mutation_count": report["recomputed_counts"]["mutation_count"],
        "mutation_counts_by_source": report["recomputed_counts"]["mutation_counts_by_source"],
        "mutation_counts_by_label": report["recomputed_counts"]["mutation_counts_by_label"],
        "endpoint_permission_counts": report["recomputed_counts"]["endpoint_permission_counts"],
        "denied_allowed_row_totals": report["recomputed_counts"]["denied_allowed_row_totals"],
        "guard_counters": report["recomputed_counts"]["guard_counters"],
        "classification_counts": report["recomputed_counts"]["classification_counts"],
        "classification_mapping": report["recomputed_counts"]["classification_mapping"],
        "digest_status": "passed" if report["digest_coverage"]["all_matched"] else "failed",
        "predecessor_coverage_status": (
            "passed" if report["predecessor_coverage"]["all_available_fields_matched"] else "failed"
        ),
        "self_test_status": "passed" if report["status"] == "passed" and compact_report_size_ok() else "failed",
        "blocker": None if report["status"] == "passed" else "; ".join(report["errors"]),
        "claim_boundary": report["claim_boundary"],
    }
    manifest["artifacts"] = artifacts + [artifact]
    with manifest_path.open("w", encoding="utf-8") as handle:
        json.dump(manifest, handle, indent=2, sort_keys=True)
        handle.write("\n")


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true", help="run deterministic verification checks")
    parser.add_argument("--update-manifest", action="store_true", help="update P242 artifacts manifest")
    args = parser.parse_args(argv)
    report = run_verification()
    write_table(load_json(P217_REPORT_PATH)["mutation_rows"])
    write_report(report)
    if args.self_test:
        errors = list(report["errors"])
        if report["status"] != "passed":
            errors.append("report status is not passed")
        expected_report_text = json.dumps(report, indent=2, sort_keys=True) + "\n"
        if repo_path(REPORT_PATH).read_text(encoding="utf-8") != expected_report_text:
            errors.append("report serialization is not deterministic")
        try:
            json.loads(repo_path(REPORT_PATH).read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"report JSON parse failed: {exc}")
        with repo_path(TABLE_PATH).open("r", encoding="utf-8", newline="") as handle:
            parsed_table_rows = list(csv.DictReader(handle))
        if len(parsed_table_rows) != EXPECTED_MUTATION_COUNT:
            errors.append("classification table row count mismatch")
        expected_row_ids = [row["p217_row_id"] for row in classified_rows(load_json(P217_REPORT_PATH)["mutation_rows"])]
        if [row["p217_row_id"] for row in parsed_table_rows] != expected_row_ids:
            errors.append("classification table row order is not deterministic")
        if not compact_report_size_ok():
            errors.append("report or table exceeds compact size threshold")
        if args.update_manifest and not errors:
            update_p242_manifest(report)
        if errors:
            for error in errors:
                print(f"ERROR: {error}", file=sys.stderr)
            return 1
        print("P242 independent verifier self-test passed")
        return 0
    if report["status"] != "passed":
        for error in report["errors"]:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"Wrote {REPORT_PATH}")
    print(f"Wrote {TABLE_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
