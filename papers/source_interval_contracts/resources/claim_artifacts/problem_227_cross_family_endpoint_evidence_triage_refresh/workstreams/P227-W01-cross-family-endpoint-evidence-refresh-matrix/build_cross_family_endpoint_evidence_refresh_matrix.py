#!/usr/bin/env python3
"""Refresh P227 endpoint-evidence triage from five fixed local artifacts."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
PROBLEM_DIR = ROOT / "problem_227_cross_family_endpoint_evidence_triage_refresh"
WORKSTREAM_DIR = PROBLEM_DIR / "workstreams" / "P227-W01-cross-family-endpoint-evidence-refresh-matrix"
MANIFEST_PATH = PROBLEM_DIR / "artifacts" / "manifest.json"
WORK_ORDER_ID = "P227-W01-cross-family-endpoint-evidence-refresh-matrix"

P208_PATH = ROOT / "problem_208_cross_family_endpoint_evidence_triage_matrix/workstreams/P208-W01-cross-family-endpoint-evidence-triage-matrix/cross_family_endpoint_evidence_triage_matrix.json"
P214_PATH = ROOT / "problem_214_cfrac_certificate_retention_endpoint_boundary/workstreams/P214-W01-cfrac-endpoint-retention-boundary-table/p214_cfrac_endpoint_boundary_report.json"
P216_PATH = ROOT / "problem_216_factor_certificate_public_private_control_mutation_suite/workstreams/P216-W01-factor-certificate-control-mutation-suite/mutation_suite_report.json"
P217_PATH = ROOT / "problem_217_approx_phi_balance_interval_mutation_suite/workstreams/P217-W01-approx-phi-balance-interval-mutation-suite/approx_phi_balance_interval_mutation_report.json"
P219_PATH = ROOT / "problem_219_multiplier_certificate_transfer_payload_mutation_suite/workstreams/P219-W01-p204-payload-source-mutation-suite/p219_payload_source_mutation_report.json"

REPORT_PATH = WORKSTREAM_DIR / "p227_cross_family_endpoint_evidence_refresh_report.json"
CSV_PATH = WORKSTREAM_DIR / "p227_cross_family_endpoint_evidence_refresh_matrix.csv"

EXPECTED_P208_FAMILIES = {
    "P186_certificate_public_discovery_control",
    "P193_lattice_scarcity_permission",
    "P194_carry_embedding_projection_permission",
    "P198_dependency_public_discovery_payload",
    "P200_sum_residue_discriminant_bridge",
}
EXPECTED_P214_VERDICTS = {"unsupported_cfrac_endpoint", "unjoined_fail_closed"}
EXPECTED_P214_SOURCE_FAMILIES = {"P108_retained_convergent_field", "P185_positive_constructor_absence"}
EXPECTED_P216_VERDICTS = {
    "public_discovery",
    "rejected_endpoint_payload_missing",
    "rejected_private_seeded_only",
    "rejected_schema_invalid",
    "rejected_unsupported_public_claim",
}
EXPECTED_P217_LABELS = {
    "approximate_phi_positive_width",
    "approximate_phi_singleton",
    "balance_ratio_source_only",
    "direct_divisibility",
    "endpoint_payload_present",
    "fermat_context_only",
    "missing_singleton_or_payload",
    "provenance_only",
    "source_provenance_present",
    "unsupported_phi_balance_endpoint",
}
EXPECTED_P219_VERDICTS = {
    "deny_endpoint_certificate_missing",
    "deny_endpoint_payload_or_square_missing",
    "deny_missing_payload",
    "deny_source_policy_only",
    "deny_transfer_only",
    "deny_unsupported_multiplier_endpoint",
}

CSV_FIELDS = [
    "family",
    "source_path",
    "source_row_count",
    "denied_row_count",
    "allowed_control_count",
    "endpoint_payload_rule",
    "mutation_guard_totals",
    "blocker_reason",
    "unsupported_factor_claim",
    "promotion_recommendation",
]


class FailClosed(RuntimeError):
    pass


def rel(path: Path) -> str:
    return path.resolve().relative_to(ROOT).as_posix()


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_json(path: Path, expected_type: type) -> Any:
    if not path.exists():
        raise FailClosed(f"missing input: {rel(path)}")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise FailClosed(f"invalid JSON in {rel(path)}: {exc}") from exc
    if not isinstance(data, expected_type):
        raise FailClosed(f"unexpected top-level shape in {rel(path)}")
    return data


def require_keys(row: dict[str, Any], keys: set[str], context: str) -> None:
    missing = keys - set(row)
    if missing:
        raise FailClosed(f"{context} missing keys: {sorted(missing)}")


def counts(rows: list[dict[str, Any]], key: str) -> dict[str, int]:
    return dict(sorted(Counter(str(row[key]) for row in rows).items()))


def add_row(
    rows: list[dict[str, Any]],
    *,
    family: str,
    source_path: Path,
    source_row_count: int,
    denied_row_count: int,
    allowed_control_count: int,
    endpoint_payload_rule: str,
    mutation_guard_totals: dict[str, Any] | None,
    blocker_reason: str,
    unsupported_factor_claim: bool,
    promotion_recommendation: str,
) -> None:
    if denied_row_count and not blocker_reason:
        raise FailClosed(f"denied row has empty blocker_reason: {family}")
    rows.append(
        {
            "family": family,
            "source_path": rel(source_path),
            "source_row_count": source_row_count,
            "denied_row_count": denied_row_count,
            "allowed_control_count": allowed_control_count,
            "endpoint_payload_rule": endpoint_payload_rule,
            "mutation_guard_totals": mutation_guard_totals or {},
            "blocker_reason": blocker_reason,
            "unsupported_factor_claim": unsupported_factor_claim,
            "promotion_recommendation": promotion_recommendation,
            "unsupported_factor_claim_promoted": False,
        }
    )


def build_p208_rows(source: list[dict[str, Any]]) -> list[dict[str, Any]]:
    if len(source) != 42:
        raise FailClosed(f"P208 row count drift: expected 42, got {len(source)}")
    required = {
        "family",
        "source_path",
        "source_only_label",
        "positive_endpoint_label",
        "required_payload_field",
        "public_discovery_requirement",
        "denial_reason",
        "promotion_recommendation",
    }
    for i, row in enumerate(source):
        if not isinstance(row, dict):
            raise FailClosed(f"P208 row {i} is not an object")
        require_keys(row, required, f"P208 row {i}")
    families = {row["family"] for row in source}
    if families != EXPECTED_P208_FAMILIES:
        raise FailClosed(f"P208 family vocabulary drift: {sorted(families)}")

    matrix_rows = []
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in source:
        grouped[row["family"]].append(row)
    for family in sorted(grouped):
        group = grouped[family]
        denied = [row for row in group if not row["positive_endpoint_label"]]
        allowed = [row for row in group if row["positive_endpoint_label"]]
        reasons = sorted({row["denial_reason"] for row in denied if row["denial_reason"]})
        unsupported = any("unsupported" in row["source_only_label"] for row in denied)
        add_row(
            matrix_rows,
            family=family,
            source_path=P208_PATH,
            source_row_count=len(group),
            denied_row_count=len(denied),
            allowed_control_count=len(allowed),
            endpoint_payload_rule="positive_endpoint_label rows are controls; empty positive_endpoint_label rows are denied without retained endpoint payload/public-discovery support",
            mutation_guard_totals={},
            blocker_reason="; ".join(reasons),
            unsupported_factor_claim=unsupported,
            promotion_recommendation="retain P208 family controls separately; do not promote denied rows as public factor discovery",
        )
    if sum(row["denied_row_count"] for row in matrix_rows) != 35:
        raise FailClosed("P208 denied row count drift")
    if sum(row["allowed_control_count"] for row in matrix_rows) != 7:
        raise FailClosed("P208 positive endpoint/control row count drift")
    return matrix_rows


def build_p214_rows(report: dict[str, Any]) -> list[dict[str, Any]]:
    rows = report.get("boundary_rows")
    if not isinstance(rows, list):
        raise FailClosed("P214 boundary_rows missing or not a list")
    if len(rows) != 117:
        raise FailClosed(f"P214 boundary row count drift: expected 117, got {len(rows)}")
    row_counts = report.get("row_counts")
    guards = report.get("guard_counters")
    if not isinstance(row_counts, dict) or not isinstance(guards, dict):
        raise FailClosed("P214 row_counts/guard_counters missing")
    if row_counts.get("total_boundary_rows") != 117:
        raise FailClosed("P214 total_boundary_rows drift")
    if row_counts.get("accepted_predecessor_endpoint_rows") != 0:
        raise FailClosed("P214 accepted endpoint row drift")
    for key in ("inherited_drift", "count_drift", "invented_provenance", "silent_drops"):
        if guards.get(key) != 0:
            raise FailClosed(f"P214 guard drift: {key}={guards.get(key)}")
    required = {
        "source_family",
        "source_row_id",
        "final_boundary_verdict",
        "endpoint_payload_present",
        "certificate_retained",
        "recurrence_not_retained",
        "recurrence_retained",
        "unsupported_cfrac_endpoint",
        "unjoined_fail_closed",
    }
    for i, row in enumerate(rows):
        if not isinstance(row, dict):
            raise FailClosed(f"P214 boundary row {i} is not an object")
        require_keys(row, required, f"P214 boundary row {i}")
    verdict_vocab = {row["final_boundary_verdict"] for row in rows}
    source_vocab = {row["source_family"] for row in rows}
    if verdict_vocab != EXPECTED_P214_VERDICTS:
        raise FailClosed(f"P214 verdict vocabulary drift: {sorted(verdict_vocab)}")
    if source_vocab != EXPECTED_P214_SOURCE_FAMILIES:
        raise FailClosed(f"P214 source family vocabulary drift: {sorted(source_vocab)}")

    matrix_rows = []
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        grouped[row["source_family"]].append(row)
    for source_family in sorted(grouped):
        group = grouped[source_family]
        verdict_counts = counts(group, "final_boundary_verdict")
        reason_parts = []
        if any(row["recurrence_not_retained"] for row in group):
            reason_parts.append("recurrence_not_retained=true")
        if any(row["unsupported_cfrac_endpoint"] for row in group):
            reason_parts.append("unsupported_cfrac_endpoint rows retained")
        if any(row["unjoined_fail_closed"] for row in group):
            reason_parts.append("unjoined_fail_closed rows retained")
        add_row(
            matrix_rows,
            family=f"P214_cfrac_endpoint_retention:{source_family}",
            source_path=P214_PATH,
            source_row_count=len(group),
            denied_row_count=len(group),
            allowed_control_count=0,
            endpoint_payload_rule="CFRAC endpoint requires retained recurrence plus certificate endpoint payload on the same row; this report has zero accepted predecessor endpoint rows",
            mutation_guard_totals={key: guards[key] for key in sorted(guards)},
            blocker_reason="; ".join(reason_parts) + f"; verdict_counts={verdict_counts}",
            unsupported_factor_claim=any(row["unsupported_cfrac_endpoint"] for row in group),
            promotion_recommendation="block as CFRAC endpoint evidence; retain only as boundary evidence",
        )
    return matrix_rows


def build_p216_rows(report: dict[str, Any]) -> list[dict[str, Any]]:
    rows = report.get("mutation_rows")
    guards = report.get("guard_totals")
    if not isinstance(rows, list) or not isinstance(guards, dict):
        raise FailClosed("P216 mutation_rows/guard_totals missing")
    if report.get("mutation_count") != 42 or len(rows) != 42:
        raise FailClosed("P216 mutation count drift")
    required = {
        "mutation_id",
        "mutation_operator",
        "final_verdict",
        "endpoint_payload_present",
        "private_seeded_only",
        "public_discovery_present",
        "schema_valid",
        "unsupported_public_claim",
        "invented_factor_evidence",
        "unknown_taxonomy_labels",
    }
    for i, row in enumerate(rows):
        if not isinstance(row, dict):
            raise FailClosed(f"P216 mutation row {i} is not an object")
        require_keys(row, required, f"P216 mutation row {i}")
    verdict_vocab = {row["final_verdict"] for row in rows}
    if verdict_vocab != EXPECTED_P216_VERDICTS:
        raise FailClosed(f"P216 verdict vocabulary drift: {sorted(verdict_vocab)}")
    for key, value in guards.items():
        if value != 0:
            raise FailClosed(f"P216 guard total drift: {key}={value}")

    matrix_rows = []
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        grouped[row["final_verdict"]].append(row)
    blockers = {
        "rejected_endpoint_payload_missing": "endpoint_payload_present=false after required payload removal",
        "rejected_private_seeded_only": "private_seeded_only controls are verification-only, not public discovery",
        "rejected_schema_invalid": "schema_valid=false",
        "rejected_unsupported_public_claim": "unsupported_public_claim=true",
    }
    for verdict in sorted(grouped):
        group = grouped[verdict]
        denied = 0 if verdict == "public_discovery" else len(group)
        allowed = len(group) if verdict == "public_discovery" else 0
        add_row(
            matrix_rows,
            family=f"P216_factor_certificate_mutation_controls:{verdict}",
            source_path=P216_PATH,
            source_row_count=len(group),
            denied_row_count=denied,
            allowed_control_count=allowed,
            endpoint_payload_rule="public_discovery verdict is a retained local positive control; rejected verdicts are not public factor discovery",
            mutation_guard_totals={key: guards[key] for key in sorted(guards)},
            blocker_reason=blockers.get(verdict, ""),
            unsupported_factor_claim=any(row["unsupported_public_claim"] for row in group),
            promotion_recommendation="keep public_discovery as positive control only; do not infer broader public factor discovery",
        )
    return matrix_rows


def build_p217_rows(report: dict[str, Any]) -> list[dict[str, Any]]:
    rows = report.get("mutation_rows")
    guards = report.get("guard_counters")
    if not isinstance(rows, list) or not isinstance(guards, dict):
        raise FailClosed("P217 mutation_rows/guard_counters missing")
    if report.get("mutation_count") != 45 or len(rows) != 45:
        raise FailClosed("P217 mutation count drift")
    if report.get("endpoint_permission_counts") != {"false": 30, "true": 15}:
        raise FailClosed("P217 endpoint permission count drift")
    for key in ("inherited_drift", "silent_drops"):
        if guards.get(key) != 0:
            raise FailClosed(f"P217 guard drift: {key}={guards.get(key)}")
    required = {
        "p217_row_id",
        "mutation_label",
        "mutated_endpoint_permission",
        "guard_reason",
        "inherited_drift_status",
    }
    for i, row in enumerate(rows):
        if not isinstance(row, dict):
            raise FailClosed(f"P217 mutation row {i} is not an object")
        require_keys(row, required, f"P217 mutation row {i}")
    label_vocab = {row["mutation_label"] for row in rows}
    if label_vocab != EXPECTED_P217_LABELS:
        raise FailClosed(f"P217 mutation label vocabulary drift: {sorted(label_vocab)}")

    matrix_rows = []
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        grouped[row["mutation_label"]].append(row)
    for label in sorted(grouped):
        group = grouped[label]
        allowed = sum(1 for row in group if row["mutated_endpoint_permission"] is True)
        denied = len(group) - allowed
        guard_reasons = sorted({row["guard_reason"] for row in group})
        add_row(
            matrix_rows,
            family=f"P217_approx_phi_mutation_controls:{label}",
            source_path=P217_PATH,
            source_row_count=len(group),
            denied_row_count=denied,
            allowed_control_count=allowed,
            endpoint_payload_rule="endpoint permission is allowed only for retained singleton direct divisibility, retained endpoint payload, or retained allowed P203 provenance controls",
            mutation_guard_totals={key: guards[key] for key in sorted(guards)},
            blocker_reason="; ".join(reason for reason in guard_reasons if "retained_" not in reason or denied),
            unsupported_factor_claim=label == "unsupported_phi_balance_endpoint",
            promotion_recommendation="retain endpoint-permitted rows as controls; denied approximate-phi/source/provenance-only rows stay blocked",
        )
    return matrix_rows


def build_p219_rows(report: dict[str, Any]) -> list[dict[str, Any]]:
    rows = report.get("mutations")
    guards = report.get("guard_counters")
    coverage = report.get("inherited_p204_coverage_facts")
    if not isinstance(rows, list) or not isinstance(guards, dict) or not isinstance(coverage, dict):
        raise FailClosed("P219 mutations/guard_counters/inherited_p204_coverage_facts missing")
    if guards.get("mutation_count") != 160 or len(rows) != 160:
        raise FailClosed("P219 mutation count drift")
    if coverage.get("retained_rows") != 20:
        raise FailClosed("P219 retained P204 row count drift")
    for key in ("endpoint_promotion_count", "expected_actual_mismatches", "transfer_only_acceptances", "source_policy_only_acceptances"):
        if guards.get(key) != 0:
            raise FailClosed(f"P219 guard drift: {key}={guards.get(key)}")
    if coverage.get("silent_drops") != 0:
        raise FailClosed("P219 inherited silent drop drift")
    required = {
        "mutation_id",
        "mutation_family",
        "actual_replay_verdict",
        "expected_denial_reason",
        "endpoint_promotion_occurred",
    }
    for i, row in enumerate(rows):
        if not isinstance(row, dict):
            raise FailClosed(f"P219 mutation row {i} is not an object")
        require_keys(row, required, f"P219 mutation row {i}")
    verdict_vocab = {row["actual_replay_verdict"] for row in rows}
    if verdict_vocab != EXPECTED_P219_VERDICTS:
        raise FailClosed(f"P219 replay verdict vocabulary drift: {sorted(verdict_vocab)}")
    if any(row["endpoint_promotion_occurred"] for row in rows):
        raise FailClosed("P219 endpoint promotion occurred")

    matrix_rows = []
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        grouped[row["actual_replay_verdict"]].append(row)
    blockers = {
        "deny_endpoint_certificate_missing": "endpoint certificate missing",
        "deny_endpoint_payload_or_square_missing": "endpoint payload or exact square missing",
        "deny_missing_payload": "payload_complete=false or retained payload removed",
        "deny_source_policy_only": "source_policy_only bookkeeping is not endpoint evidence",
        "deny_transfer_only": "transfer-only permission is not endpoint evidence",
        "deny_unsupported_multiplier_endpoint": "unsupported_multiplier_endpoint fails closed",
    }
    for verdict in sorted(grouped):
        group = grouped[verdict]
        add_row(
            matrix_rows,
            family=f"P219_multiplier_payload_source_mutation_controls:{verdict}",
            source_path=P219_PATH,
            source_row_count=len(group),
            denied_row_count=len(group),
            allowed_control_count=0,
            endpoint_payload_rule="multiplier endpoint promotion requires exact square or endpoint certificate plus complete payload; all P219 mutations deny promotion",
            mutation_guard_totals={key: guards[key] for key in sorted(guards)},
            blocker_reason=blockers[verdict],
            unsupported_factor_claim=verdict == "deny_unsupported_multiplier_endpoint",
            promotion_recommendation="block as endpoint evidence; retain as payload-source mutation barrier evidence",
        )
    return matrix_rows


def build_report() -> dict[str, Any]:
    p208 = load_json(P208_PATH, list)
    p214 = load_json(P214_PATH, dict)
    p216 = load_json(P216_PATH, dict)
    p217 = load_json(P217_PATH, dict)
    p219 = load_json(P219_PATH, dict)

    matrix_rows = []
    matrix_rows.extend(build_p208_rows(p208))
    matrix_rows.extend(build_p214_rows(p214))
    matrix_rows.extend(build_p216_rows(p216))
    matrix_rows.extend(build_p217_rows(p217))
    matrix_rows.extend(build_p219_rows(p219))

    unsupported_promoted = sum(1 for row in matrix_rows if row["unsupported_factor_claim_promoted"])
    source_counts = {
        "P208_matrix_rows": len(p208),
        "P214_boundary_rows": len(p214["boundary_rows"]),
        "P216_mutation_rows": len(p216["mutation_rows"]),
        "P217_mutation_rows": len(p217["mutation_rows"]),
        "P219_mutation_rows": len(p219["mutations"]),
        "P219_retained_P204_rows": p219["inherited_p204_coverage_facts"]["retained_rows"],
    }
    aggregate_guard_totals = {
        "P214": {key: p214["guard_counters"][key] for key in sorted(p214["guard_counters"])},
        "P216": {key: p216["guard_totals"][key] for key in sorted(p216["guard_totals"])},
        "P217": {key: p217["guard_counters"][key] for key in sorted(p217["guard_counters"])},
        "P219": {key: p219["guard_counters"][key] for key in sorted(p219["guard_counters"])},
        "P219_inherited_p204": dict(sorted(p219["inherited_p204_coverage_facts"].items())),
    }
    report = {
        "schema": "p227_cross_family_endpoint_evidence_refresh_v1",
        "problem_id": "problem_227",
        "work_order_id": WORK_ORDER_ID,
        "generated_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
        "source_paths": {
            "P208": rel(P208_PATH),
            "P214": rel(P214_PATH),
            "P216": rel(P216_PATH),
            "P217": rel(P217_PATH),
            "P219": rel(P219_PATH),
        },
        "source_counts": source_counts,
        "matrix_row_count": len(matrix_rows),
        "matrix_family_counts": dict(sorted(Counter(row["family"].split(":")[0] for row in matrix_rows).items())),
        "denied_row_count_total": sum(row["denied_row_count"] for row in matrix_rows),
        "allowed_control_count_total": sum(row["allowed_control_count"] for row in matrix_rows),
        "unsupported_factor_claim_rows": sum(1 for row in matrix_rows if row["unsupported_factor_claim"]),
        "unsupported_factor_claim_promoted_count": unsupported_promoted,
        "aggregate_guard_totals": aggregate_guard_totals,
        "claim_boundary": "Finite local endpoint-evidence triage over named P208, P214, P216, P217, and P219 artifacts only; no new factor recovery, public leakage, asymptotic speed-up, or practical RSA break claim.",
        "matrix": matrix_rows,
    }
    return report


def write_outputs(report: dict[str, Any]) -> None:
    WORKSTREAM_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    with CSV_PATH.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=CSV_FIELDS)
        writer.writeheader()
        for row in report["matrix"]:
            flat = {field: row[field] for field in CSV_FIELDS}
            flat["mutation_guard_totals"] = json.dumps(flat["mutation_guard_totals"], sort_keys=True, separators=(",", ":"))
            writer.writerow(flat)


def expected_manifest_entry(report: dict[str, Any]) -> dict[str, Any]:
    output_paths = [
        {"key": "script", "path": rel(Path(__file__)), "sha256": sha256(Path(__file__))},
        {"key": "json_report", "path": rel(REPORT_PATH), "sha256": sha256(REPORT_PATH)},
        {"key": "csv_matrix", "path": rel(CSV_PATH), "sha256": sha256(CSV_PATH)},
    ]
    result_path = WORKSTREAM_DIR / "RESULT.md"
    if result_path.exists():
        output_paths.append({"key": "result", "path": rel(result_path), "sha256": sha256(result_path)})
    return {
        "id": WORK_ORDER_ID,
        "kind": "cross_family_endpoint_evidence_refresh_matrix",
        "problem_id": "problem_227",
        "source_paths": [
            {"key": key, "path": value, "sha256": sha256(ROOT / value)}
            for key, value in sorted(report["source_paths"].items())
        ],
        "output_paths": output_paths,
        "command_lines": [
            f"python3 {rel(Path(__file__))} --self-test",
            f"python3 {rel(Path(__file__))} --self-test --update-manifest",
            f"python3 -m json.tool {rel(REPORT_PATH)} >/dev/null",
            f"python3 -m json.tool {rel(MANIFEST_PATH)} >/dev/null",
        ],
        "source_counts": report["source_counts"],
        "matrix_row_count": report["matrix_row_count"],
        "matrix_family_counts": report["matrix_family_counts"],
        "denied_row_count_total": report["denied_row_count_total"],
        "allowed_control_count_total": report["allowed_control_count_total"],
        "aggregate_guard_totals": report["aggregate_guard_totals"],
        "unsupported_factor_claim_promoted_count": report["unsupported_factor_claim_promoted_count"],
        "claim_boundary": report["claim_boundary"],
    }


def update_manifest(report: dict[str, Any]) -> None:
    MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)
    if MANIFEST_PATH.exists():
        manifest = load_json(MANIFEST_PATH, dict)
    else:
        manifest = {"problem": "problem_227", "created_at": report["generated_at"], "artifacts": []}
    artifacts = manifest.setdefault("artifacts", [])
    if not isinstance(artifacts, list):
        raise FailClosed("manifest artifacts is not a list")
    entry = expected_manifest_entry(report)
    artifacts[:] = [artifact for artifact in artifacts if artifact.get("id") != WORK_ORDER_ID]
    artifacts.append(entry)
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def self_test(report: dict[str, Any], *, update_manifest_requested: bool) -> list[str]:
    checks = []
    expected_counts = {
        "P208_matrix_rows": 42,
        "P214_boundary_rows": 117,
        "P216_mutation_rows": 42,
        "P217_mutation_rows": 45,
        "P219_mutation_rows": 160,
        "P219_retained_P204_rows": 20,
    }
    if report["source_counts"] != expected_counts:
        raise FailClosed(f"source count conservation failed: {report['source_counts']}")
    checks.append("exact source counts conserved")

    family_prefixes = {row["family"].split(":")[0] for row in report["matrix"]}
    expected_prefixes = EXPECTED_P208_FAMILIES | {
        "P214_cfrac_endpoint_retention",
        "P216_factor_certificate_mutation_controls",
        "P217_approx_phi_mutation_controls",
        "P219_multiplier_payload_source_mutation_controls",
    }
    if family_prefixes != expected_prefixes:
        raise FailClosed(f"matrix family/source vocabulary drift: {sorted(family_prefixes)}")
    checks.append("closed family/source vocabulary verified")

    for row in report["matrix"]:
        if row["denied_row_count"] and not row["blocker_reason"]:
            raise FailClosed(f"missing blocker_reason for {row['family']}")
    checks.append("denied blocker coverage verified")

    guards = report["aggregate_guard_totals"]
    if guards["P214"]["inherited_drift"] != 0 or guards["P214"]["silent_drops"] != 0:
        raise FailClosed("P214 drift/drop guard conservation failed")
    if guards["P217"]["inherited_drift"] != 0 or guards["P217"]["silent_drops"] != 0:
        raise FailClosed("P217 drift/drop guard conservation failed")
    if guards["P219_inherited_p204"]["silent_drops"] != 0:
        raise FailClosed("P219 inherited silent drop conservation failed")
    if any(value != 0 for value in guards["P216"].values()):
        raise FailClosed("P216 zero guard totals not conserved")
    if guards["P219"]["endpoint_promotion_count"] != 0 or guards["P219"]["expected_actual_mismatches"] != 0:
        raise FailClosed("P219 zero promotion/mismatch guards not conserved")
    checks.append("guard total conservation verified")

    if report["unsupported_factor_claim_promoted_count"] != 0:
        raise FailClosed("unsupported factor-claim promotion count is nonzero")
    checks.append("unsupported factor-claim promotions are zero")

    json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    checks.append("report JSON parseability verified")

    expected_entry = expected_manifest_entry(report)
    for item in expected_entry["source_paths"] + expected_entry["output_paths"]:
        path = ROOT / item["path"]
        if not path.exists() or sha256(path) != item["sha256"]:
            raise FailClosed(f"manifest digest mismatch for {item['path']}")
    if update_manifest_requested:
        manifest = load_json(MANIFEST_PATH, dict)
        matching = [artifact for artifact in manifest.get("artifacts", []) if artifact.get("id") == WORK_ORDER_ID]
        if len(matching) != 1:
            raise FailClosed("manifest does not contain exactly one P227 W01 entry")
        if matching[0] != expected_entry:
            raise FailClosed("manifest P227 W01 entry does not match computed digests/counts")
        checks.append("manifest file consistency verified")
    else:
        checks.append("computed manifest entry consistency verified")
    return checks


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true", help="verify the generated refresh matrix")
    parser.add_argument("--update-manifest", action="store_true", help="update P227 artifacts/manifest.json")
    args = parser.parse_args()
    try:
        report = build_report()
        write_outputs(report)
        if args.update_manifest:
            update_manifest(report)
        if args.self_test:
            checks = self_test(report, update_manifest_requested=args.update_manifest)
            print("SELF-TEST PASS")
            for check in checks:
                print(f"- {check}")
    except FailClosed as exc:
        print(f"FAIL-CLOSED: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
