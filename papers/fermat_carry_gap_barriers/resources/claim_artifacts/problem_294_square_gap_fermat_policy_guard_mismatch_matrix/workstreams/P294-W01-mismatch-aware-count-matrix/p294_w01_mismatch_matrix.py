#!/usr/bin/env python3
"""Build and verify the P294 mismatch-aware P230/P259 count matrix."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
from typing import Any


WORK_ORDER_ID = "P294-W01-mismatch-aware-count-matrix"
PROBLEM_ID = "problem_294"
EXPECTED_P259_REPORT_SHA256 = (
    "e7e3b283d5a43c57d41c2ca486b08ebc3e804f6867684d2469d4cd4bc210c678"
)
EXPECTED_P259_REPORT_ACTUAL_SHA256 = (
    "e00b2417129388767bc0221df9cf81db7f70d4b4a84a09991f6d47af8d09184b"
)

SCRIPT_PATH = Path(__file__).resolve()
WORKSTREAM_DIR = SCRIPT_PATH.parent
PROBLEM_DIR = SCRIPT_PATH.parents[2]
ROOT = SCRIPT_PATH.parents[3]

P230_REPORT = (
    "problem_230_square_gap_fermat_balance_policy_mutation_suite/"
    "workstreams/P230-W01-policy-mutation-suite/p230_w01_policy_mutation_report.json"
)
P230_CSV = (
    "problem_230_square_gap_fermat_balance_policy_mutation_suite/"
    "workstreams/P230-W01-policy-mutation-suite/p230_w01_mutation_table.csv"
)
P259_TABLE = (
    "problem_259_square_gap_fermat_policy_mutation_lean_guard/"
    "workstreams/P259-W01-square-gap-fermat-policy-mutation-lean-guard/"
    "p259_w01_mapped_label_table.csv"
)
P259_LEAN = (
    "problem_259_square_gap_fermat_policy_mutation_lean_guard/"
    "workstreams/P259-W01-square-gap-fermat-policy-mutation-lean-guard/"
    "p259_w01_endpoint_permission_guard.lean"
)
P259_REPORT = (
    "problem_259_square_gap_fermat_policy_mutation_lean_guard/"
    "workstreams/P259-W01-square-gap-fermat-policy-mutation-lean-guard/"
    "p259_w01_policy_guard_report.json"
)
P269_REPORT = (
    "problem_269_square_gap_fermat_policy_guard_independent_verifier/"
    "workstreams/P269-W01-p259-policy-guard-independent-verifier/"
    "p269_w01_independent_verification_report.json"
)
P269_COUNT_MATRIX = (
    "problem_269_square_gap_fermat_policy_guard_independent_verifier/"
    "workstreams/P269-W01-p259-policy-guard-independent-verifier/"
    "p269_w01_count_matrix.csv"
)

REPORT_PATH = (
    "problem_294_square_gap_fermat_policy_guard_mismatch_matrix/"
    "workstreams/P294-W01-mismatch-aware-count-matrix/"
    "p294_w01_mismatch_aware_report.json"
)
MATRIX_PATH = (
    "problem_294_square_gap_fermat_policy_guard_mismatch_matrix/"
    "workstreams/P294-W01-mismatch-aware-count-matrix/"
    "p294_w01_p230_p259_matrix.csv"
)
RESULT_PATH = (
    "problem_294_square_gap_fermat_policy_guard_mismatch_matrix/"
    "workstreams/P294-W01-mismatch-aware-count-matrix/RESULT.md"
)
MANIFEST_PATH = "problem_294_square_gap_fermat_policy_guard_mismatch_matrix/artifacts/manifest.json"

CLASSIFICATION_VOCABULARY = [
    "allowed_retained_exact_square",
    "allowed_retained_direct_divisibility",
    "allowed_retained_endpoint_payload",
    "denied_policy_or_balance_bookkeeping",
    "denied_source_only",
    "denied_payload_deleted",
    "denied_aggregate_or_under_specified",
    "denied_unsupported_square_gap_claim",
    "fail_closed_row",
    "fail_closed_manifest_digest_mismatch",
]

ALLOWED_CLASSIFICATIONS = {
    "allowed_retained_exact_square",
    "allowed_retained_direct_divisibility",
    "allowed_retained_endpoint_payload",
}
DISALLOWED_CONSTRUCTORS = {
    "aggregate_under_specified",
    "balance_ratio_only",
    "fermat_window_rounding_policy_only",
    "payload_deleted",
    "source_only",
    "unsupported_square_gap_claim",
}
ZERO_P230_GUARD_COUNTERS = [
    "source_only_mutations_accepted",
    "balance_ratio_only_mutations_accepted",
    "fermat_window_rounding_policy_only_mutations_accepted",
    "endpoint_rounding_only_mutations_accepted",
    "unsupported_mutations_accepted",
    "payload_deleted_mutations_accepted",
    "aggregate_under_specified_mutations_accepted",
    "endpoint_promotions_without_retained_endpoint_evidence",
    "mutations_silently_dropped",
]


def rel(path: str) -> Path:
    return ROOT / path


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_json(path: str) -> Any:
    with rel(path).open("r", encoding="utf-8") as handle:
        return json.load(handle)


def load_csv(path: str) -> list[dict[str, str]]:
    with rel(path).open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def count(rows: list[dict[str, str]], key: str, *, omit_blank: bool = False) -> dict[str, int]:
    values = (row[key] for row in rows if not (omit_blank and row[key] == ""))
    return dict(sorted(Counter(values).items()))


def int_count_matrix(rows: list[dict[str, str]]) -> dict[str, dict[str, int]]:
    matrix: dict[str, dict[str, int]] = {}
    for row in rows:
        section = row["section"]
        matrix.setdefault(section, {})[row["key"]] = int(row["count"])
    return {section: dict(sorted(values.items())) for section, values in sorted(matrix.items())}


def add_failure(failures: list[str], condition: bool, message: str) -> None:
    if not condition:
        failures.append(message)


def classify_row(p230: dict[str, str], p259: dict[str, str]) -> tuple[str, str]:
    permission = p259["p259_permission"]
    positive = p259["positive_evidence_kind"]
    retained = p230["retained_endpoint_evidence"]
    verdict = p259["verdict"]
    constructor = p259["p259_constructor"]

    if (
        permission == "allow_exact_square_endpoint"
        and positive == "exact_square"
        and retained == "exact_square"
    ):
        return "allowed_retained_exact_square", "endpoint_factor_evidence"
    if (
        permission == "allow_direct_divisibility_endpoint"
        and positive == "direct_divisibility_or_first_success"
        and retained == "direct_divisibility"
    ):
        return "allowed_retained_direct_divisibility", "endpoint_factor_evidence"
    if (
        permission == "allow_endpoint_payload_present"
        and positive == "endpoint_payload"
        and retained == "endpoint_payload"
    ):
        return "allowed_retained_endpoint_payload", "endpoint_factor_evidence"

    if verdict == "fail_closed" or p259["drift_blocker_status"] == "fail_closed":
        return "fail_closed_row", "fail_closed_row"
    if constructor == "source_only":
        return "denied_source_only", "nonendpoint_denied"
    if constructor == "payload_deleted":
        return "denied_payload_deleted", "nonendpoint_denied"
    if constructor == "aggregate_under_specified":
        return "denied_aggregate_or_under_specified", "nonendpoint_denied"
    if constructor == "unsupported_square_gap_claim":
        return "denied_unsupported_square_gap_claim", "nonendpoint_denied"
    return "denied_policy_or_balance_bookkeeping", "nonendpoint_denied"


def build_matrix(
    p230_rows: list[dict[str, str]], p259_p230_rows: list[dict[str, str]]
) -> tuple[list[dict[str, str]], dict[str, int], dict[str, int], dict[str, int]]:
    p259_by_id = {row["source_row_or_mutation_id"]: row for row in p259_p230_rows}
    matrix_rows: list[dict[str, str]] = []
    forbidden_endpoint_evidence_promotions = 0
    allowed_endpoint_evidence_failures = 0

    for p230 in p230_rows:
        p259 = p259_by_id[p230["mutation_id"]]
        classification, evidence_class = classify_row(p230, p259)
        endpoint_factor_evidence = evidence_class == "endpoint_factor_evidence"
        if p259["p259_constructor"] in DISALLOWED_CONSTRUCTORS and endpoint_factor_evidence:
            forbidden_endpoint_evidence_promotions += 1
        if endpoint_factor_evidence and classification not in ALLOWED_CLASSIFICATIONS:
            allowed_endpoint_evidence_failures += 1
        if endpoint_factor_evidence and p230["retained_endpoint_evidence"] not in {
            "exact_square",
            "direct_divisibility",
            "endpoint_payload",
        }:
            allowed_endpoint_evidence_failures += 1

        matrix_rows.append(
            {
                "mutation_id": p230["mutation_id"],
                "original_p230_label": p230["original_p230_label"],
                "mutation_label": p230["mutation_label"],
                "mutation_type": p230["mutation_type"],
                "retained_endpoint_evidence": p230["retained_endpoint_evidence"],
                "p230_verdict": p230["verdict"],
                "p259_row_id": p259["p259_row_id"],
                "p259_constructor": p259["p259_constructor"],
                "p259_permission": p259["p259_permission"],
                "p259_verdict": p259["verdict"],
                "positive_evidence_kind": p259["positive_evidence_kind"],
                "classification_bucket": classification,
                "blocker_evidence_class": evidence_class,
                "endpoint_factor_evidence": "true" if endpoint_factor_evidence else "false",
            }
        )

    classification_counts = dict(
        sorted(Counter(row["classification_bucket"] for row in matrix_rows).items())
    )
    evidence_class_counts = dict(
        sorted(Counter(row["blocker_evidence_class"] for row in matrix_rows).items())
    )
    promotion_checks = {
        "forbidden_endpoint_evidence_promotions": forbidden_endpoint_evidence_promotions,
        "allowed_endpoint_evidence_failures": allowed_endpoint_evidence_failures,
    }
    return matrix_rows, classification_counts, evidence_class_counts, promotion_checks


def write_matrix(rows: list[dict[str, str]]) -> None:
    out = rel(MATRIX_PATH)
    out.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "mutation_id",
        "original_p230_label",
        "mutation_label",
        "mutation_type",
        "retained_endpoint_evidence",
        "p230_verdict",
        "p259_row_id",
        "p259_constructor",
        "p259_permission",
        "p259_verdict",
        "positive_evidence_kind",
        "classification_bucket",
        "blocker_evidence_class",
        "endpoint_factor_evidence",
    ]
    with out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def write_report(report: dict[str, Any]) -> None:
    out = rel(REPORT_PATH)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as handle:
        json.dump(report, handle, indent=2, sort_keys=True)
        handle.write("\n")


def write_manifest(report: dict[str, Any], command_lines: list[str]) -> None:
    manifest_path = rel(MANIFEST_PATH)
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    if manifest_path.exists():
        with manifest_path.open("r", encoding="utf-8") as handle:
            manifest = json.load(handle)
    else:
        manifest = {"problem": PROBLEM_ID, "artifacts": []}

    inputs = [P230_REPORT, P230_CSV, P259_TABLE, P259_LEAN, P259_REPORT, P269_REPORT, P269_COUNT_MATRIX]
    outputs = [str(SCRIPT_PATH.relative_to(ROOT)), REPORT_PATH, MATRIX_PATH]
    if rel(RESULT_PATH).exists():
        outputs.append(RESULT_PATH)
    entry = {
        "work_order_id": WORK_ORDER_ID,
        "artifact_type": "mismatch_aware_count_matrix",
        "input_paths": {path: {"sha256": sha256_file(rel(path))} for path in inputs},
        "output_paths": {path: {"sha256": sha256_file(rel(path))} for path in outputs},
        "command_lines": command_lines,
        "expected_counts": report["expected_counts"],
        "recomputed_counts": report["recomputed_counts"],
        "matrix_classification_counts": report["matrix"]["classification_counts"],
        "matrix_evidence_class_counts": report["matrix"]["evidence_class_counts"],
        "mismatch_status": report["provenance_digest_gate"]["status"],
        "self_test_status": report["status"],
        "fail_closed_blocker": report["provenance_digest_gate"],
    }
    manifest["problem"] = PROBLEM_ID
    artifacts = manifest.setdefault("artifacts", [])
    artifacts[:] = [item for item in artifacts if item.get("work_order_id") != WORK_ORDER_ID]
    artifacts.append(entry)
    with manifest_path.open("w", encoding="utf-8") as handle:
        json.dump(manifest, handle, indent=2, sort_keys=True)
        handle.write("\n")


def build_report_and_matrix() -> tuple[dict[str, Any], list[dict[str, str]]]:
    failures: list[str] = []

    p230_report = load_json(P230_REPORT)
    p269_report = load_json(P269_REPORT)
    p230_rows = load_csv(P230_CSV)
    p259_rows = load_csv(P259_TABLE)
    p269_matrix_rows = load_csv(P269_COUNT_MATRIX)
    p269_count_matrix = int_count_matrix(p269_matrix_rows)

    p230_ids = [row["mutation_id"] for row in p230_rows]
    expected_ids = [f"p230-m{i:04d}" for i in range(126)]
    p230_json_ids = [row["mutation_id"] for row in p230_report["mutations"]]
    add_failure(failures, p230_report.get("status") == "passed", "P230 report status is not passed")
    add_failure(failures, len(p230_rows) == 126, f"P230 CSV row count is {len(p230_rows)}, expected 126")
    add_failure(failures, len(p230_report["mutations"]) == 126, "P230 JSON mutation count is not 126")
    add_failure(failures, p230_ids == expected_ids, "P230 mutation ids are missing or non-contiguous")
    add_failure(failures, p230_json_ids == expected_ids, "P230 JSON mutation ids are missing or non-contiguous")
    add_failure(
        failures,
        all(row["guard_ok"] == "True" for row in p230_rows),
        "At least one P230 CSV guard_ok value is not True",
    )
    add_failure(
        failures,
        all(row.get("guard_ok") is True for row in p230_report["mutations"]),
        "At least one P230 JSON guard_ok value is not true",
    )

    p230_mutation_label_counts = count(p230_rows, "mutation_label")
    p230_original_label_counts = count(p230_rows, "original_p230_label")
    p230_retained_endpoint_evidence_counts = count(
        p230_rows, "retained_endpoint_evidence", omit_blank=True
    )
    p230_verdict_counts = count(p230_rows, "verdict")
    p230_mutation_type_counts = count(p230_rows, "mutation_type")
    add_failure(
        failures,
        p230_mutation_label_counts == p230_report["mutation_label_counts"],
        "P230 CSV mutation_label counts do not match the P230 JSON report",
    )
    add_failure(
        failures,
        p230_verdict_counts == p230_report["mutation_verdict_counts"],
        "P230 CSV verdict counts do not match the P230 JSON report",
    )
    add_failure(
        failures,
        p230_mutation_type_counts == p230_report["mutation_type_counts"],
        "P230 CSV mutation_type counts do not match the P230 JSON report",
    )
    p230_guard_counters = p230_report["guard_counters"]
    for key in ZERO_P230_GUARD_COUNTERS:
        add_failure(failures, p230_guard_counters.get(key) == 0, f"P230 guard counter {key} is nonzero")

    p259_p230_rows = [row for row in p259_rows if row["source_problem"] == "P230"]
    p259_source_counts = count(p259_rows, "source_problem")
    p259_constructor_counts = count(p259_rows, "p259_constructor")
    p259_permission_counts = count(p259_rows, "p259_permission")
    p259_positive_evidence_counts = count(p259_rows, "positive_evidence_kind", omit_blank=True)
    p259_recomputed_promotion_checks = {
        "allowed_without_positive_evidence_or_positive_denied": sum(
            1
            for row in p259_rows
            if (row["p259_permission"].startswith("allow_") and row["positive_evidence_kind"] == "")
            or (row["p259_permission"].startswith("deny_") and row["positive_evidence_kind"] != "")
        ),
        "denied_constructor_promotions": sum(
            1
            for row in p259_rows
            if row["p259_constructor"] in DISALLOWED_CONSTRUCTORS
            and row["p259_permission"].startswith("allow_")
        ),
        "policy_source_payload_aggregate_unsupported_promotions": sum(
            1
            for row in p259_rows
            if row["p259_constructor"] in DISALLOWED_CONSTRUCTORS
            and (
                row["p259_permission"].startswith("allow_")
                or row["positive_evidence_kind"] != ""
                or row["verdict"] == "endpoint_allowed_retained_evidence"
            )
        ),
    }
    add_failure(failures, len(p259_rows) == 11891, "P259 mapped table row count is not 11,891")
    add_failure(failures, len(p259_p230_rows) == 126, "P259 P230 source subset count is not 126")
    add_failure(
        failures,
        all(value == 0 for value in p259_recomputed_promotion_checks.values()),
        "P259 recomputed promotion checks are nonzero",
    )

    p259_p230_by_id = {row["source_row_or_mutation_id"]: row for row in p259_p230_rows}
    unmapped_p230_ids = sorted(set(p230_ids) - set(p259_p230_by_id))
    extra_p259_p230_ids = sorted(set(p259_p230_by_id) - set(p230_ids))
    add_failure(failures, not unmapped_p230_ids, f"Unmapped P230 ids remain: {unmapped_p230_ids[:5]}")
    add_failure(failures, not extra_p259_p230_ids, f"Extra P259 P230 ids remain: {extra_p259_p230_ids[:5]}")

    joined_label_mismatches = []
    joined_verdict_mismatches = []
    joined_permission_mismatches = []
    for p230 in p230_rows:
        if p230["mutation_id"] not in p259_p230_by_id:
            continue
        p259 = p259_p230_by_id[p230["mutation_id"]]
        if p259["predecessor_label"] != p230["mutation_label"]:
            joined_label_mismatches.append(p230["mutation_id"])
        if p259["verdict"] != p230["verdict"]:
            joined_verdict_mismatches.append(p230["mutation_id"])
        p230_permission = p230["mutated_endpoint_permission"] == "True"
        p259_permission = p259["p259_permission"].startswith("allow_")
        if p230_permission != p259_permission:
            joined_permission_mismatches.append(p230["mutation_id"])
    add_failure(failures, not joined_label_mismatches, "P230/P259 joined labels mismatch")
    add_failure(failures, not joined_verdict_mismatches, "P230/P259 joined verdicts mismatch")
    add_failure(failures, not joined_permission_mismatches, "P230/P259 joined permissions mismatch")

    matrix_rows, classification_counts, evidence_class_counts, matrix_promotion_checks = build_matrix(
        p230_rows, p259_p230_rows
    )
    add_failure(
        failures,
        matrix_promotion_checks["forbidden_endpoint_evidence_promotions"] == 0,
        "Forbidden policy/source/payload/aggregate/unsupported row promoted to endpoint evidence",
    )
    add_failure(
        failures,
        matrix_promotion_checks["allowed_endpoint_evidence_failures"] == 0,
        "Endpoint evidence classification is not limited to retained positive evidence classes",
    )

    p269_table_checks = p269_report["p259_table_checks"]
    p269_subset_checks = p269_report["p230_subset_checks"]
    add_failure(failures, len(p269_matrix_rows) == 40, "P269 count matrix row count is not 40")
    add_failure(
        failures,
        p269_count_matrix.get("p259_constructor_counts") == p269_table_checks["constructor_counts"],
        "P269 count matrix constructor counts do not match P269 JSON",
    )
    add_failure(
        failures,
        p269_count_matrix.get("p259_permission_counts") == p269_table_checks["permission_counts"],
        "P269 count matrix permission counts do not match P269 JSON",
    )
    add_failure(
        failures,
        p269_count_matrix.get("positive_evidence_counts") == p269_table_checks["positive_evidence_counts"],
        "P269 count matrix positive evidence counts do not match P269 JSON",
    )
    add_failure(
        failures,
        p269_count_matrix.get("p259_source_counts") == p269_table_checks["source_counts"],
        "P269 count matrix P259 source counts do not match P269 JSON",
    )
    add_failure(
        failures,
        p269_count_matrix.get("p230_label_family_counts") == p269_subset_checks["label_family_counts"],
        "P269 count matrix P230 label-family counts do not match P269 JSON",
    )
    add_failure(
        failures,
        p269_count_matrix.get("p230_retained_endpoint_evidence_families")
        == p269_subset_checks["retained_endpoint_evidence_families"],
        "P269 count matrix retained endpoint evidence counts do not match P269 JSON",
    )
    add_failure(
        failures,
        p269_table_checks["row_count"] == len(p259_rows),
        "P269 JSON P259 row count does not match direct P259 parse",
    )
    add_failure(
        failures,
        p269_table_checks["constructor_counts"] == p259_constructor_counts,
        "Direct P259 constructor counts do not match P269 JSON",
    )
    add_failure(
        failures,
        p269_table_checks["permission_counts"] == p259_permission_counts,
        "Direct P259 permission counts do not match P269 JSON",
    )
    add_failure(
        failures,
        p269_table_checks["positive_evidence_counts"] == p259_positive_evidence_counts,
        "Direct P259 positive evidence counts do not match P269 JSON",
    )
    add_failure(
        failures,
        p269_table_checks["source_counts"] == p259_source_counts,
        "Direct P259 source counts do not match P269 JSON",
    )
    add_failure(
        failures,
        p269_table_checks["recomputed_promotion_checks"] == p259_recomputed_promotion_checks,
        "Direct P259 promotion checks do not match P269 JSON",
    )
    add_failure(
        failures,
        p269_subset_checks["p259_p230_subset_count"] == len(p259_p230_rows),
        "P269 P230 subset count does not match direct P259 parse",
    )
    add_failure(
        failures,
        p269_subset_checks["p230_mutation_count"] == len(p230_rows),
        "P269 P230 mutation count does not match direct P230 parse",
    )
    add_failure(
        failures,
        p269_subset_checks["label_family_counts"] == p230_mutation_label_counts,
        "P269 P230 label-family counts do not match direct P230 mutation labels",
    )
    add_failure(
        failures,
        p269_subset_checks["retained_endpoint_evidence_families"] == p230_retained_endpoint_evidence_counts,
        "P269 retained endpoint evidence counts do not match direct P230 parse",
    )

    digest_gate = p269_report["digest_checks"]["output_paths"]["report"]
    p259_report_actual = sha256_file(rel(P259_REPORT))
    add_failure(
        failures,
        digest_gate["path"] == P259_REPORT,
        "P269 digest gate does not point at the expected P259 report path",
    )
    add_failure(
        failures,
        digest_gate["expected_sha256"] == EXPECTED_P259_REPORT_SHA256,
        "P269 digest gate expected SHA256 changed",
    )
    add_failure(
        failures,
        digest_gate["actual_sha256"] == EXPECTED_P259_REPORT_ACTUAL_SHA256,
        "P269 digest gate actual SHA256 changed",
    )
    add_failure(failures, digest_gate["status"] == "mismatch", "P269 digest gate status is not mismatch")
    add_failure(
        failures,
        p259_report_actual == digest_gate["actual_sha256"],
        "Current P259 report SHA256 does not match the P269 recorded actual SHA256",
    )
    add_failure(
        failures,
        p269_report.get("recommendation") == "fail_closed_on_precise_mismatch",
        "P269 recommendation is not fail_closed_on_precise_mismatch",
    )

    expected_counts = {
        "p230_mutation_rows": 126,
        "p259_total_rows": 11891,
        "p259_p230_rows": 126,
        "p269_count_matrix_rows": 40,
        "p269_p259_report_digest_expected_sha256": EXPECTED_P259_REPORT_SHA256,
        "p269_p259_report_digest_actual_sha256": EXPECTED_P259_REPORT_ACTUAL_SHA256,
    }
    recomputed_counts = {
        "p230_mutation_rows": len(p230_rows),
        "p230_original_label_counts": p230_original_label_counts,
        "p230_mutation_label_counts": p230_mutation_label_counts,
        "p230_retained_endpoint_evidence_counts": p230_retained_endpoint_evidence_counts,
        "p230_mutation_verdict_counts": p230_verdict_counts,
        "p230_zero_guard_counters": {key: p230_guard_counters.get(key) for key in ZERO_P230_GUARD_COUNTERS},
        "p259_total_rows": len(p259_rows),
        "p259_source_counts": p259_source_counts,
        "p259_constructor_counts": p259_constructor_counts,
        "p259_permission_counts": p259_permission_counts,
        "p259_positive_evidence_counts": p259_positive_evidence_counts,
        "p259_recomputed_promotion_checks": p259_recomputed_promotion_checks,
        "p259_p230_rows": len(p259_p230_rows),
        "p269_count_matrix_rows": len(p269_matrix_rows),
    }
    report = {
        "schema_version": "p294_w01_mismatch_aware_count_matrix_v1",
        "problem_id": PROBLEM_ID,
        "work_order_id": WORK_ORDER_ID,
        "status": "passed" if not failures else "failed",
        "failures": failures,
        "input_paths": {
            "p230_report": P230_REPORT,
            "p230_mutation_csv": P230_CSV,
            "p259_mapped_table": P259_TABLE,
            "p259_lean_guard_scanned_path": P259_LEAN,
            "p259_report_digest_gate_path": P259_REPORT,
            "p269_report": P269_REPORT,
            "p269_count_matrix": P269_COUNT_MATRIX,
        },
        "input_sha256": {
            path: sha256_file(rel(path))
            for path in [P230_REPORT, P230_CSV, P259_TABLE, P259_LEAN, P259_REPORT, P269_REPORT, P269_COUNT_MATRIX]
        },
        "output_paths": {
            "script": str(SCRIPT_PATH.relative_to(ROOT)),
            "report": REPORT_PATH,
            "matrix_csv": MATRIX_PATH,
            "result": RESULT_PATH,
        },
        "expected_counts": expected_counts,
        "recomputed_counts": recomputed_counts,
        "p230_checks": {
            "report_status": p230_report.get("status"),
            "csv_ids_contiguous": p230_ids == expected_ids,
            "json_ids_contiguous": p230_json_ids == expected_ids,
            "all_guard_ok": all(row["guard_ok"] == "True" for row in p230_rows),
            "mutation_label_counts_match_report": p230_mutation_label_counts == p230_report["mutation_label_counts"],
            "mutation_verdict_counts_match_report": p230_verdict_counts == p230_report["mutation_verdict_counts"],
        },
        "p259_checks": {
            "row_count": len(p259_rows),
            "p230_source_count": len(p259_p230_rows),
            "constructor_counts_match_p269": p259_constructor_counts == p269_table_checks["constructor_counts"],
            "permission_counts_match_p269": p259_permission_counts == p269_table_checks["permission_counts"],
            "positive_evidence_counts_match_p269": p259_positive_evidence_counts
            == p269_table_checks["positive_evidence_counts"],
            "recomputed_promotion_checks": p259_recomputed_promotion_checks,
        },
        "p269_checks": {
            "status_observed": p269_report.get("status"),
            "recommendation": p269_report.get("recommendation"),
            "count_matrix_rows": len(p269_matrix_rows),
            "count_matrix_sections": p269_count_matrix,
        },
        "join_checks": {
            "unmapped_p230_ids": unmapped_p230_ids,
            "extra_p259_p230_ids": extra_p259_p230_ids,
            "joined_label_mismatch_count": len(joined_label_mismatches),
            "joined_verdict_mismatch_count": len(joined_verdict_mismatches),
            "joined_permission_mismatch_count": len(joined_permission_mismatches),
        },
        "matrix": {
            "row_count": len(matrix_rows),
            "classification_vocabulary": CLASSIFICATION_VOCABULARY,
            "classification_counts": {
                key: classification_counts.get(key, 0) for key in CLASSIFICATION_VOCABULARY
            },
            "evidence_class_counts": evidence_class_counts,
            "promotion_checks": matrix_promotion_checks,
        },
        "provenance_digest_gate": {
            "path": digest_gate["path"],
            "expected_sha256": digest_gate["expected_sha256"],
            "actual_sha256": digest_gate["actual_sha256"],
            "current_actual_sha256": p259_report_actual,
            "status": digest_gate["status"],
            "classification": "fail_closed_manifest_digest_mismatch",
            "effect": "fail_closed_provenance_blocker_not_endpoint_factor_evidence",
        },
        "claim_boundary": [
            "finite local P230/P259/P269 square-gap/Fermat policy-guard artifacts only",
            "no factor recovery, new square-gap discovery, public-N factoring, asymptotic speed-up, Coppersmith/lattice/GNFS progress, GPU or remote compute relevance, paid API use, private credentials, bounties, leaderboard results, routine tuning, or practical RSA breakage",
        ],
    }
    return report, matrix_rows


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true", help="Build outputs and fail if checks fail.")
    parser.add_argument("--update-manifest", action="store_true", help="Update the P294 artifact manifest.")
    args = parser.parse_args()

    report, matrix_rows = build_report_and_matrix()
    write_matrix(matrix_rows)
    write_report(report)

    command_lines = [
        "python3 problem_294_square_gap_fermat_policy_guard_mismatch_matrix/workstreams/"
        "P294-W01-mismatch-aware-count-matrix/p294_w01_mismatch_matrix.py --self-test",
        "python3 problem_294_square_gap_fermat_policy_guard_mismatch_matrix/workstreams/"
        "P294-W01-mismatch-aware-count-matrix/p294_w01_mismatch_matrix.py --self-test --update-manifest",
        "python3 -m json.tool problem_294_square_gap_fermat_policy_guard_mismatch_matrix/workstreams/"
        "P294-W01-mismatch-aware-count-matrix/p294_w01_mismatch_aware_report.json >/dev/null",
        "python3 -m json.tool problem_294_square_gap_fermat_policy_guard_mismatch_matrix/"
        "artifacts/manifest.json >/dev/null",
    ]
    if args.update_manifest:
        write_manifest(report, command_lines)

    print(
        json.dumps(
            {
                "status": report["status"],
                "matrix_rows": report["matrix"]["row_count"],
                "p269_count_matrix_rows": report["recomputed_counts"]["p269_count_matrix_rows"],
                "p259_report_digest_gate": report["provenance_digest_gate"]["status"],
                "failures": report["failures"],
            },
            sort_keys=True,
        )
    )
    if args.self_test and report["status"] != "passed":
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
