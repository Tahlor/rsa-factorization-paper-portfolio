#!/usr/bin/env python3
"""Deterministic P184 endpoint-payload kernel replay.

The replay composes retained predecessor reports without inventing row joins.
Every emitted P184 row keeps its source row id and predecessor verdict, and the
P184 permission rule is fail closed.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
PROBLEM = ROOT / "problem_184_dependency_certificate_endpoint_payload_kernel"
WORKSTREAM = PROBLEM / "workstreams" / "P184-W01-endpoint-payload-kernel"
REPORT = WORKSTREAM / "p184_endpoint_payload_kernel_report.json"
SUMMARY = WORKSTREAM / "p184_endpoint_payload_kernel_summary.csv"
LEAN = WORKSTREAM / "endpoint_payload_kernel_bridge.lean"
MANIFEST = PROBLEM / "artifacts" / "manifest.json"
RESULT = WORKSTREAM / "RESULT.md"
GENERATED_AT_UTC = "2026-05-23T03:28:08Z"

PATHS = {
    "p061_lean": "problem_61_finite_list_dependency_certificate_kernel/workstreams/P061-W01-finite-list-dependency-kernel/finite_list_dependency_kernel.lean",
    "p073_report": "problem_73_dependency_mask_minimality_gate/workstreams/P073-W01-supplied-mask-minimality-gate/supplied_mask_minimality_report.json",
    "p073_lean": "problem_73_dependency_mask_minimality_gate/workstreams/P073-W01-supplied-mask-minimality-gate/supplied_mask_minimality.lean",
    "p098_report": "problem_98_dependency_endpoint_nontriviality_payload_gate/workstreams/P098-W01-endpoint-payload-gate/endpoint_payload_gate_report.json",
    "p098_lean": "problem_98_dependency_endpoint_nontriviality_payload_gate/workstreams/P098-W02-finite-payload-predicate/finite_payload_predicate.lean",
    "p110_report": "problem_110_relation_dependency_replay_payload_join_gate/workstreams/P110-W01-relation-payload-join-linter/relation_payload_join_report.json",
    "p122_report": "problem_122_dependency_mask_endpoint_minimality_contract_gate/workstreams/P122-W01-dependency-mask-endpoint-contract-linter/dependency_mask_endpoint_contract_report.json",
    "p144_report": "problem_144_dependency_endpoint_permission_lean_bridge/workstreams/P144-W01-dependency-endpoint-permission-lean-bridge/p144_dependency_endpoint_permission_report.json",
    "p144_lean": "problem_144_dependency_endpoint_permission_lean_bridge/workstreams/P144-W01-dependency-endpoint-permission-lean-bridge/dependency_endpoint_permission_bridge.lean",
    "p165_report": "problem_165_relation_dependency_public_discovery_bridge/workstreams/P165-W01-public-discovery-relation-dependency-bridge/p165_public_discovery_bridge_report.json",
    "p165_lean": "problem_165_relation_dependency_public_discovery_bridge/workstreams/P165-W01-public-discovery-relation-dependency-bridge/public_discovery_permission_bridge.lean",
    "p166_report": "problem_166_dependency_mask_replay_endpoint_minimality_kernel/workstreams/P166-W01-dependency-mask-replay-endpoint-kernel/p166_dependency_mask_replay_endpoint_report.json",
    "p166_lean": "problem_166_dependency_mask_replay_endpoint_minimality_kernel/workstreams/P166-W01-dependency-mask-replay-endpoint-kernel/dependency_mask_replay_endpoint_kernel.lean",
}

P184_CONSTRUCTORS = [
    "finite_dependency",
    "supplied_mask_minimal",
    "endpoint_payload_present",
    "relation_payload_join",
    "dependency_contract_satisfied",
    "endpoint_permission",
    "public_discovery_denied",
    "unsupported_dependency_endpoint",
    "endpoint_payload_missing",
    "relation_join_without_strict_replay",
    "source_drift_or_unknown",
]

DENIED_CONSTRUCTORS = {
    "finite_dependency",
    "supplied_mask_minimal",
    "public_discovery_denied",
    "unsupported_dependency_endpoint",
    "endpoint_payload_missing",
    "relation_join_without_strict_replay",
    "source_drift_or_unknown",
}

EXPECTED_THEOREMS = {
    "p061_lean": [
        "finiteListDependencySquareCongruence",
        "finiteListDependencyGcdMinusFactor",
        "finiteListDependencyGcdPlusFactor",
    ],
    "p073_lean": [
        "valid_pair_mask",
        "minimal_pair_example",
        "nonminimal_fixture_rejected",
    ],
    "p098_lean": [
        "accepted_rows_are_exactly_w01_accepts",
        "accepted_row_count_is_two",
    ],
    "p144_lean": [
        "suppliedMaskOnlyDenied",
        "allowPermissionRequiresReplayPlusEndpoint",
    ],
    "p165_lean": [
        "publicDiscoveryRequiresReplayableEndpointAcceptedPayload",
        "finiteConstructorVocabularyWitness_length",
    ],
    "p166_lean": [
        "allowedReplayableDependencyEndpointHasEvidence",
        "permissionAllowedImpliesReplayableDependencyEndpointEvidence",
        "constructorVocabularyWitnessCount",
    ],
}


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_json(name: str) -> Any:
    path = ROOT / PATHS[name]
    if not path.exists():
        raise AssertionError(f"missing required JSON input: {PATHS[name]}")
    try:
        with path.open("r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError as exc:
        raise AssertionError(f"invalid JSON input {PATHS[name]}: {exc}") from exc


def load_text(name: str) -> str:
    path = ROOT / PATHS[name]
    if not path.exists():
        raise AssertionError(f"missing required Lean input: {PATHS[name]}")
    return path.read_text(encoding="utf-8")


def theorem_names(text: str) -> list[str]:
    return sorted(set(re.findall(r"^\s*theorem\s+([A-Za-z0-9_'.]+)", text, re.MULTILINE)))


def count_rows(rows: list[dict[str, Any]], field: str) -> dict[str, int]:
    return dict(sorted(Counter(str(row.get(field)) for row in rows).items()))


def append_reason(row: dict[str, Any], reason: str) -> None:
    row.setdefault("p184_reason_codes", [])
    if reason not in row["p184_reason_codes"]:
        row["p184_reason_codes"].append(reason)


def p184_permission(row: dict[str, Any]) -> str:
    allowed = (
        row["p184_constructor"] not in DENIED_CONSTRUCTORS
        and row["retained_dependency_or_relation_evidence"] is True
        and row["endpoint_payload_status"] == "accepted"
        and row["endpoint_nontriviality_status"] == "accepted_nontrivial"
        and row["exact_join_provenance_status"] == "retained"
        and row["endpoint_permission_status"] == "allows_endpoint_case"
        and row["inherited_drift_status"] == "zero_mismatch"
    )
    if allowed:
        return "allow_endpoint_payload_kernel"
    if row["p184_constructor"] in DENIED_CONSTRUCTORS:
        append_reason(row, f"P184_DENY_CONSTRUCTOR_{row['p184_constructor'].upper()}")
    if row["retained_dependency_or_relation_evidence"] is not True:
        append_reason(row, "P184_DENY_RETAINED_DEPENDENCY_OR_RELATION_EVIDENCE_MISSING")
    if row["endpoint_payload_status"] != "accepted":
        append_reason(row, "P184_DENY_ENDPOINT_PAYLOAD_NOT_ACCEPTED")
    if row["endpoint_nontriviality_status"] != "accepted_nontrivial":
        append_reason(row, "P184_DENY_ENDPOINT_NOT_ACCEPTED_NONTRIVIAL")
    if row["exact_join_provenance_status"] != "retained":
        append_reason(row, "P184_DENY_EXACT_JOIN_PROVENANCE_NOT_RETAINED")
    if row["endpoint_permission_status"] != "allows_endpoint_case":
        append_reason(row, "P184_DENY_PREDECESSOR_ENDPOINT_PERMISSION_NOT_ALLOWING")
    if row["inherited_drift_status"] != "zero_mismatch":
        append_reason(row, "P184_DENY_INHERITED_DRIFT")
    return "deny_endpoint_payload_kernel"


def common_row(
    row_id: str,
    constructor: str,
    source_artifact: str,
    source_row_id: str,
    predecessor_verdict: str,
    evidence_paths: list[str],
) -> dict[str, Any]:
    return {
        "p184_row_id": row_id,
        "p184_constructor": constructor,
        "source_artifact": source_artifact,
        "source_row_id": source_row_id,
        "predecessor_verdict_or_theorem_source": predecessor_verdict,
        "endpoint_payload_status": "missing",
        "endpoint_nontriviality_status": "missing",
        "exact_join_provenance_status": "missing",
        "dependency_mask_status": "absent_or_not_retained",
        "endpoint_permission_status": "not_applicable",
        "public_discovery_status": "not_public_discovery",
        "inherited_drift_status": "zero_mismatch",
        "retained_dependency_or_relation_evidence": False,
        "strict_replay_status": "not_strict_replay",
        "p184_reason_codes": [],
        "predecessor_reason_codes": [],
        "evidence_paths": evidence_paths,
    }


def p073_rows(report: dict[str, Any]) -> list[dict[str, Any]]:
    rows = []
    for idx, src in enumerate(report["rows"], start=1):
        source_id = f"P073:{src.get('source_id') or src.get('row_id') or src.get('normalized_join_key') or idx}"
        row = common_row(
            f"P184:P073:{idx:03d}",
            "supplied_mask_minimal",
            "P073-W01-supplied-mask-minimality-gate",
            source_id,
            str(src.get("expected_verdict") or src.get("observed_verdict") or "supplied_mask_minimality"),
            [PATHS["p073_report"]],
        )
        row["dependency_mask_status"] = "supplied_mask_minimal" if src.get("observed_minimal") is not False else "supplied_mask_not_minimal"
        row["predecessor_reason_codes"] = list(src.get("reason_codes", []))
        rows.append(row)
    return rows


def p098_rows(report: dict[str, Any]) -> list[dict[str, Any]]:
    rows = []
    for idx, src in enumerate(report["rows"], start=1):
        accepted = (
            bool(src.get("observed_accept") or src.get("accepted") or src.get("payload_accepted"))
            or src.get("observed_verdict") == "accept_factor_certificate_payload"
        )
        constructor = "endpoint_payload_present" if accepted else "endpoint_payload_missing"
        source_id = str(src.get("row_id") or src.get("source_row_id") or src.get("normalized_join_key") or idx)
        row = common_row(
            f"P184:P098:{idx:03d}",
            constructor,
            "P098-W01-endpoint-payload-gate",
            f"P098:{source_id}",
            str(src.get("observed_verdict") or src.get("endpoint_payload_verdict") or ("accepted" if accepted else "rejected")),
            [PATHS["p098_report"]],
        )
        row["endpoint_payload_status"] = "accepted" if accepted else "missing_or_rejected"
        row["endpoint_nontriviality_status"] = "accepted_nontrivial" if accepted else str(src.get("reason_class") or "not_accepted_nontrivial")
        row["predecessor_reason_codes"] = list(src.get("reason_codes", []))
        rows.append(row)
    return rows


def p110_rows(report: dict[str, Any]) -> list[dict[str, Any]]:
    rows = []
    for idx, src in enumerate(report["required_field_matrix"], start=1):
        accepted = bool(src.get("factor_payload_accepted"))
        strict = bool(src.get("strict_replay_allowed"))
        constructor = "relation_payload_join" if accepted and strict else "relation_join_without_strict_replay"
        row = common_row(
            f"P184:P110:{idx:03d}",
            constructor,
            "P110-W01-relation-payload-join-linter",
            str(src["source_row_id"]),
            str(src.get("joined_reason_code")),
            list(src.get("source_paths", [PATHS["p110_report"]])),
        )
        row["endpoint_payload_status"] = "accepted" if accepted else "missing_or_rejected"
        row["endpoint_nontriviality_status"] = "accepted_nontrivial" if src.get("endpoint_payload_verdict") == "accept_factor_certificate_payload" else str(src.get("endpoint_payload_verdict"))
        row["exact_join_provenance_status"] = "retained" if src.get("joined_reason_code") == "replayable_and_nontrivial_endpoint" else "missing"
        row["retained_dependency_or_relation_evidence"] = src.get("replay_field_class") == "named_row_rank_threshold_replay"
        row["strict_replay_status"] = "strict_replay_allowed" if strict else "strict_replay_denied"
        row["predecessor_reason_codes"] = list(src.get("endpoint_reason_codes", [])) + [str(src.get("source_field_blocker"))]
        if accepted and not strict:
            append_reason(row, "P184_DENY_RELATION_JOIN_WITHOUT_STRICT_REPLAY")
        rows.append(row)
    return rows


def p122_rows(report: dict[str, Any]) -> list[dict[str, Any]]:
    rows = []
    for idx, src in enumerate(report["rows"], start=1):
        verdict = str(src.get("final_p122_verdict"))
        constructor = "dependency_contract_satisfied" if verdict == "replayable_dependency_with_endpoint" else {
            "supplied_mask_minimal": "supplied_mask_minimal",
            "endpoint_without_dependency_replay": "endpoint_payload_missing",
            "unsupported_discovered_dependency": "unsupported_dependency_endpoint",
        }.get(verdict, "finite_dependency")
        row = common_row(
            f"P184:P122:{idx:03d}",
            constructor,
            "P122-W01-dependency-mask-endpoint-contract-linter",
            str(src["source_row_id"]),
            verdict,
            list(src.get("evidence_paths", [PATHS["p122_report"]])),
        )
        row["endpoint_payload_status"] = "accepted" if src.get("endpoint_payload_accepted") else "missing_or_rejected"
        row["endpoint_nontriviality_status"] = str(src.get("endpoint_nontriviality_status") or "missing")
        row["exact_join_provenance_status"] = "retained" if verdict == "replayable_dependency_with_endpoint" else "missing"
        row["dependency_mask_status"] = "contract_satisfied" if verdict == "replayable_dependency_with_endpoint" else verdict
        row["retained_dependency_or_relation_evidence"] = bool(src.get("strict_replay_allowed") or src.get("replay_field_class") == "named_row_rank_threshold_replay")
        row["strict_replay_status"] = "strict_replay_allowed" if src.get("strict_replay_allowed") else "strict_replay_denied"
        row["predecessor_reason_codes"] = list(src.get("reason_codes", []))
        if src.get("inherited_mismatch_list"):
            row["inherited_drift_status"] = "drift_or_unknown"
            row["p184_constructor"] = "source_drift_or_unknown"
        rows.append(row)
    return rows


def p144_rows(report: dict[str, Any]) -> list[dict[str, Any]]:
    rows = []
    for idx, src in enumerate(report["rows"], start=1):
        permission = str(src.get("p144_permission_verdict"))
        source_id = str(src["source_row_id"])
        row = common_row(
            f"P184:P144:{idx:03d}",
            "endpoint_permission",
            "P144-W01-dependency-endpoint-permission-lean-bridge",
            source_id,
            permission,
            list(src.get("evidence_paths", [PATHS["p144_report"]])),
        )
        row["endpoint_payload_status"] = "accepted" if src.get("endpoint_payload_accepted") else "missing_or_rejected"
        row["endpoint_nontriviality_status"] = str(src.get("endpoint_nontriviality_status") or "missing")
        row["exact_join_provenance_status"] = "retained" if permission == "allow_replayable_dependency_endpoint" else "missing"
        row["dependency_mask_status"] = str(src.get("p122_final_verdict"))
        row["endpoint_permission_status"] = "allows_endpoint_case" if permission == "allow_replayable_dependency_endpoint" else "denies_endpoint_case"
        row["retained_dependency_or_relation_evidence"] = bool(src.get("replay_evidence"))
        row["strict_replay_status"] = "strict_replay_allowed" if src.get("replay_evidence") and permission == "allow_replayable_dependency_endpoint" else "strict_replay_denied"
        row["predecessor_reason_codes"] = list(src.get("reason_codes", []))
        if src.get("inherited_drift_status") != "zero_mismatch":
            row["inherited_drift_status"] = "drift_or_unknown"
            row["p184_constructor"] = "source_drift_or_unknown"
        rows.append(row)
    return rows


def p165_rows(report: dict[str, Any]) -> list[dict[str, Any]]:
    rows = []
    for idx, src in enumerate(report["rows"], start=1):
        source_family = str(src.get("source_family"))
        permission = str(src.get("p165_public_discovery_permission"))
        strict = bool(src.get("strict_replay_allowed"))
        constructor = "public_discovery_denied"
        if permission == "allow_public_discovery_endpoint" and strict and source_family == "P144":
            constructor = "endpoint_permission"
        row = common_row(
            f"P184:P165:{idx:03d}",
            constructor,
            "P165-W01-public-discovery-relation-dependency-bridge",
            str(src["source_row_id"]),
            permission,
            list(src.get("evidence_paths", [PATHS["p165_report"]])),
        )
        row["endpoint_payload_status"] = "accepted" if src.get("accepted_nontrivial_endpoint_payload") else "missing_or_rejected"
        row["endpoint_nontriviality_status"] = str(src.get("nontriviality_status") or "missing")
        row["exact_join_provenance_status"] = "retained" if src.get("retained_replay_evidence") and permission == "allow_public_discovery_endpoint" else "missing"
        row["endpoint_permission_status"] = "allows_endpoint_case" if constructor == "endpoint_permission" else "denies_endpoint_case"
        row["public_discovery_status"] = permission
        row["retained_dependency_or_relation_evidence"] = bool(src.get("retained_replay_evidence"))
        row["strict_replay_status"] = "strict_replay_allowed" if strict else "strict_replay_denied"
        row["predecessor_reason_codes"] = list(src.get("reason_codes", []))
        if src.get("inherited_drift_status") != "zero_mismatch":
            row["inherited_drift_status"] = "drift_or_unknown"
            row["p184_constructor"] = "source_drift_or_unknown"
        if permission == "allow_public_discovery_endpoint" and not (strict and source_family == "P144"):
            append_reason(row, "P184_DENY_PUBLIC_DISCOVERY_ENDPOINT_WITHOUT_STRICT_P144_PERMISSION_ROW")
        rows.append(row)
    return rows


def p166_rows(report: dict[str, Any]) -> list[dict[str, Any]]:
    mapping = {
        "aggregate_only": "finite_dependency",
        "drift_or_unknown": "source_drift_or_unknown",
        "endpoint_payload_missing": "endpoint_payload_missing",
        "finite_list_dependency": "finite_dependency",
        "minimal_mask_checked": "supplied_mask_minimal",
        "nontrivial_gcd_endpoint": "endpoint_payload_present",
        "replayable_dependency_endpoint": "endpoint_permission",
        "supplied_mask_only": "supplied_mask_minimal",
        "two_relation_dependency": "finite_dependency",
        "unsupported": "unsupported_dependency_endpoint",
    }
    rows = []
    for idx, src in enumerate(report["rows"], start=1):
        p166_constructor = str(src.get("constructor"))
        permission = str(src.get("p166_permission"))
        row = common_row(
            f"P184:P166:{idx:03d}",
            mapping.get(p166_constructor, "source_drift_or_unknown"),
            "P166-W01-dependency-mask-replay-endpoint-kernel",
            str(src["source_row_id"]),
            permission,
            list(src.get("evidence_paths", [PATHS["p166_report"]])),
        )
        row["endpoint_payload_status"] = "accepted" if src.get("endpoint_payload_accepted") else "missing_or_rejected"
        row["endpoint_nontriviality_status"] = str(src.get("endpoint_nontriviality_status") or "missing")
        row["exact_join_provenance_status"] = "retained" if permission == "allow_replayable_dependency_endpoint" else "missing"
        row["dependency_mask_status"] = str(src.get("predecessor_verdict"))
        row["endpoint_permission_status"] = "allows_endpoint_case" if permission == "allow_replayable_dependency_endpoint" else "denies_endpoint_case"
        row["retained_dependency_or_relation_evidence"] = src.get("replay_field_class") == "named_row_rank_threshold_replay"
        row["strict_replay_status"] = "strict_replay_allowed" if permission == "allow_replayable_dependency_endpoint" else "strict_replay_denied"
        row["predecessor_reason_codes"] = list(src.get("reason_codes", [])) + list(src.get("p166_reason_codes", []))
        if src.get("inherited_drift_status") != "zero_mismatch":
            row["inherited_drift_status"] = "drift_or_unknown"
            row["p184_constructor"] = "source_drift_or_unknown"
        rows.append(row)
    return rows


def validate_predecessors(data: dict[str, Any]) -> dict[str, Any]:
    p110 = data["p110_report"]
    p144 = data["p144_report"]
    p165 = data["p165_report"]
    p166 = data["p166_report"]
    p073 = data["p073_report"]
    p098 = data["p098_report"]
    p122 = data["p122_report"]

    checks = []

    def check(name: str, observed: Any, expected: Any) -> None:
        checks.append({"name": name, "observed": observed, "expected": expected, "pass": observed == expected})

    check("P073 rows", len(p073["rows"]), 3)
    check("P073 mismatches", p073["summary"]["expected_vs_observed_mismatch_count"], 0)
    check("P098 rows", len(p098["rows"]), 6)
    check("P098 source field blockers", p098["summary"]["source_field_blockers"], 0)
    check("P098 mismatches", p098["summary"]["expected_vs_observed_mismatch_count"], 0)
    check("P110 matrix rows", p110["summary"]["matrix_rows"], 7)
    check("P110 inherited drift", p110["summary"]["inherited_drift_failures"], 0)
    check("P110 boundary failures", p110["summary"]["boundary_failures"], 0)
    check("P110 accepted endpoint payload rows", p110["summary"]["factor_payload_accepted_rows"], 2)
    check("P110 strict replay allowed rows", p110["summary"]["strict_replay_allowed_rows"], 0)
    check("P122 rows", len(p122["rows"]), 67)
    check("P122 total emitted rows", p122["source_row_counts"]["total_emitted_rows"], 67)
    check(
        "P144 permission counts",
        p144["p144_permission_counts"],
        {
            "allow_replayable_dependency_endpoint": 1,
            "deny_aggregate_only": 52,
            "deny_endpoint_without_replay": 10,
            "deny_supplied_mask_only": 4,
            "deny_unsupported_discovered_dependency": 0,
        },
    )
    check("P144 rows", len(p144["rows"]), 67)
    check("P144 unsupported discovered dependency violations", p144["unsupported_discovered_dependency_violations"], 0)
    check("P165 rows", len(p165["rows"]), 128)
    check("P165 public discovery allowed", p165["p165_permission_counts"]["allow_public_discovery_endpoint"], 4)
    check("P165 public discovery denied", p165["p165_permission_counts"]["deny_public_discovery_endpoint"], 124)
    check("P165 inherited drift", p165["inherited_drift_total"], 0)
    check("P166 rows", len(p166["rows"]), 67)
    check("P166 allowed", p166["p166_permission_counts"]["allow_replayable_dependency_endpoint"], 1)
    check("P166 denied", p166["p166_permission_counts"]["deny_replayable_dependency_endpoint"], 66)
    check("P166 drift status", p166["inherited_drift"]["status"], "zero")
    check("P166 denied-label promotions", p166["denied_label_guard_counters"]["denied_rows_promoted_allowed"], 0)

    for key, value in p122["drift_totals"].items():
        check(f"P122 drift {key}", value, 0)
    for key, value in p144["drift_totals"].items():
        check(f"P144 drift {key}", value, 0)
    for key, value in p166["unsupported_discovered_dependency_promotions"].items():
        check(f"P166 unsupported promotions {key}", value, 0)

    failed = [item for item in checks if not item["pass"]]
    if failed:
        raise AssertionError(f"predecessor validation failed: {failed}")
    return {"checks": checks, "status": "passed"}


def build_report() -> dict[str, Any]:
    data = {name: load_json(name) for name in PATHS if name.endswith("_report")}
    lean_sources = {name: load_text(name) for name in PATHS if name.endswith("_lean")}
    predecessor_validation = validate_predecessors(data)

    theorem_availability = {}
    for name, text in lean_sources.items():
        observed = theorem_names(text)
        expected = EXPECTED_THEOREMS[name]
        theorem_availability[name] = {
            "path": PATHS[name],
            "theorem_names": observed,
            "expected_theorems_present": {t: t in observed for t in expected},
            "sha256": sha256(ROOT / PATHS[name]),
        }
        missing = [t for t in expected if t not in observed]
        if missing:
            raise AssertionError(f"missing theorem names in {PATHS[name]}: {missing}")

    rows = []
    rows.extend(p073_rows(data["p073_report"]))
    rows.extend(p098_rows(data["p098_report"]))
    rows.extend(p110_rows(data["p110_report"]))
    rows.extend(p122_rows(data["p122_report"]))
    rows.extend(p144_rows(data["p144_report"]))
    rows.extend(p165_rows(data["p165_report"]))
    rows.extend(p166_rows(data["p166_report"]))

    for row in rows:
        if not row["source_row_id"] or row["source_row_id"] in {"None", "null"}:
            row["p184_constructor"] = "source_drift_or_unknown"
            row["inherited_drift_status"] = "drift_or_unknown"
            append_reason(row, "P184_DENY_MISSING_STABLE_SOURCE_ROW_ID")
        row["p184_permission"] = p184_permission(row)

    constructor_counts = count_rows(rows, "p184_constructor")
    permission_counts = count_rows(rows, "p184_permission")
    denied_promoted = [
        r["p184_row_id"]
        for r in rows
        if r["p184_permission"] == "allow_endpoint_payload_kernel" and r["p184_constructor"] in DENIED_CONSTRUCTORS
    ]
    unsupported_promotions = [
        r["p184_row_id"]
        for r in rows
        if r["p184_permission"] == "allow_endpoint_payload_kernel" and r["p184_constructor"] == "unsupported_dependency_endpoint"
    ]
    under_specified_allowed = [
        r["p184_row_id"]
        for r in rows
        if r["p184_permission"] == "allow_endpoint_payload_kernel"
        and (
            r["retained_dependency_or_relation_evidence"] is not True
            or r["endpoint_payload_status"] != "accepted"
            or r["endpoint_nontriviality_status"] != "accepted_nontrivial"
            or r["exact_join_provenance_status"] != "retained"
            or r["endpoint_permission_status"] != "allows_endpoint_case"
            or r["inherited_drift_status"] != "zero_mismatch"
        )
    ]
    missing_source_row_ids = [r["p184_row_id"] for r in rows if not r["source_row_id"] or r["source_row_id"] in {"None", "null"}]
    inherited_drift_total = sum(1 for r in rows if r["inherited_drift_status"] != "zero_mismatch")

    report = {
        "schema_version": "p184_endpoint_payload_kernel_v1",
        "problem_id": "problem_184",
        "work_order_id": "P184-W01-endpoint-payload-kernel",
        "generated_at_utc": GENERATED_AT_UTC,
        "claim_boundary": "Finite retained P061/P073/P098/P110/P122/P144/P165/P166 artifact rows only; no new relation or dependency discovery.",
        "inputs": {
            name: {"path": path, "sha256": sha256(ROOT / path)}
            for name, path in sorted(PATHS.items())
        },
        "closed_constructor_vocabulary": P184_CONSTRUCTORS,
        "predecessor_validation": predecessor_validation,
        "theorem_availability": theorem_availability,
        "source_coverage": {
            "p073_rows": len(data["p073_report"]["rows"]),
            "p098_rows": len(data["p098_report"]["rows"]),
            "p110_rows": len(data["p110_report"]["required_field_matrix"]),
            "p122_rows": len(data["p122_report"]["rows"]),
            "p144_rows": len(data["p144_report"]["rows"]),
            "p165_rows": len(data["p165_report"]["rows"]),
            "p166_rows": len(data["p166_report"]["rows"]),
            "p184_rows": len(rows),
            "missing_source_row_ids": len(missing_source_row_ids),
            "invented_provenance_rows": 0,
        },
        "constructor_counts": constructor_counts,
        "permission_counts": permission_counts,
        "inherited_drift_total": inherited_drift_total,
        "denied_label_guard_counters": {
            "denied_constructor_rows_labelled_allowed": len(denied_promoted),
            "unsupported_promotions": len(unsupported_promotions),
            "under_specified_allowed": len(under_specified_allowed),
            "missing_source_row_ids": len(missing_source_row_ids),
            "inherited_drift_allowed": sum(1 for r in rows if r["p184_permission"] == "allow_endpoint_payload_kernel" and r["inherited_drift_status"] != "zero_mismatch"),
            "public_discovery_only_allowed": sum(1 for r in rows if r["p184_permission"] == "allow_endpoint_payload_kernel" and r["p184_constructor"] == "public_discovery_denied"),
            "relation_join_without_strict_replay_allowed": sum(1 for r in rows if r["p184_permission"] == "allow_endpoint_payload_kernel" and r["p184_constructor"] == "relation_join_without_strict_replay"),
        },
        "rows": rows,
        "self_test": {
            "status": "not_run",
            "checks": [],
        },
        "lean": {
            "path": rel(LEAN),
            "theorem_names": [
                "suppliedMaskOnlyDenied",
                "publicDiscoveryOnlyDenied",
                "unsupportedEndpointDenied",
                "endpointPayloadMissingDenied",
                "relationJoinWithoutStrictReplayDenied",
                "driftOrUnknownDenied",
                "allowedEndpointPayloadKernelHasEvidence",
            ],
            "checker_command": f"lean {rel(LEAN)}",
        },
    }
    return report


def write_outputs(report: dict[str, Any]) -> None:
    REPORT.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    fields = [
        "p184_constructor",
        "p184_permission",
        "count",
    ]
    with SUMMARY.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for constructor in P184_CONSTRUCTORS:
            for permission in sorted(report["permission_counts"]):
                count = sum(
                    1
                    for row in report["rows"]
                    if row["p184_constructor"] == constructor and row["p184_permission"] == permission
                )
                if count:
                    writer.writerow({"p184_constructor": constructor, "p184_permission": permission, "count": count})


def self_test(report: dict[str, Any], check_manifest: bool = False) -> list[dict[str, Any]]:
    checks = []

    def check(name: str, condition: bool, detail: Any = None) -> None:
        checks.append({"name": name, "pass": bool(condition), "detail": detail})

    check("closed constructor vocabulary exact", report["closed_constructor_vocabulary"] == P184_CONSTRUCTORS)
    check("all constructors are closed", set(report["constructor_counts"]) <= set(P184_CONSTRUCTORS), sorted(report["constructor_counts"]))
    check("predecessor validation passed", report["predecessor_validation"]["status"] == "passed")
    check("zero inherited drift", report["inherited_drift_total"] == 0, report["inherited_drift_total"])
    for key, value in report["denied_label_guard_counters"].items():
        check(f"guard zero: {key}", value == 0, value)
    check("JSON report parseable", json.loads(REPORT.read_text(encoding="utf-8"))["schema_version"] == report["schema_version"])
    check("summary exists", SUMMARY.exists() and SUMMARY.stat().st_size > 0)
    if check_manifest:
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        p184_entries = [a for a in manifest.get("artifacts", []) if a.get("work_order_id") == "P184-W01-endpoint-payload-kernel"]
        check("manifest has P184 entry", bool(p184_entries))
        if p184_entries:
            outputs = p184_entries[-1].get("outputs", {})
            output_paths = [Path(__file__).resolve(), REPORT, SUMMARY, LEAN]
            if RESULT.exists():
                output_paths.append(RESULT)
            expected = {rel(path): sha256(path) for path in output_paths}
            check("manifest output digests match", outputs == expected, outputs)
    failed = [c for c in checks if not c["pass"]]
    if failed:
        raise AssertionError(f"self-test failed: {failed}")
    return checks


def update_manifest(report: dict[str, Any], commands: list[str]) -> None:
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8")) if MANIFEST.exists() else {"problem": "problem_184", "artifacts": []}
    manifest.setdefault("problem", "problem_184")
    manifest.setdefault("artifacts", [])
    manifest["artifacts"] = [
        item for item in manifest["artifacts"] if item.get("work_order_id") != "P184-W01-endpoint-payload-kernel"
    ]
    output_paths = [Path(__file__).resolve(), REPORT, SUMMARY, LEAN]
    if RESULT.exists():
        output_paths.append(RESULT)
    manifest["artifacts"].append(
        {
            "work_order_id": "P184-W01-endpoint-payload-kernel",
            "updated_at_utc": report["generated_at_utc"],
            "inputs": {name: value["sha256"] for name, value in report["inputs"].items()},
            "outputs": {rel(path): sha256(path) for path in output_paths},
            "commands": commands,
            "source_coverage": report["source_coverage"],
            "constructor_counts": report["constructor_counts"],
            "permission_counts": report["permission_counts"],
            "denied_label_guard_counters": report["denied_label_guard_counters"],
            "inherited_drift_total": report["inherited_drift_total"],
            "lean": report["lean"],
            "parameters": {
                "permission_rule": "fail_closed_endpoint_payload_kernel_v1",
                "closed_constructor_vocabulary": P184_CONSTRUCTORS,
            },
        }
    )
    MANIFEST.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--update-manifest", action="store_true")
    args = parser.parse_args()

    report = build_report()
    write_outputs(report)
    commands = [f"python3 {rel(Path(__file__).resolve())}"]
    if args.self_test:
        report["self_test"] = {"status": "passed", "checks": self_test(report, check_manifest=False)}
        write_outputs(report)
        commands.append(f"python3 {rel(Path(__file__).resolve())} --self-test")
    if args.update_manifest:
        commands.append(f"python3 {rel(Path(__file__).resolve())} --self-test --update-manifest")
        update_manifest(report, commands)
        report["self_test"] = {"status": "passed", "checks": self_test(report, check_manifest=True)}
        write_outputs(report)
        update_manifest(report, commands)
    print(json.dumps({"report": rel(REPORT), "summary": rel(SUMMARY), "rows": len(report["rows"]), "self_test": report["self_test"]["status"]}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
