#!/usr/bin/env python3
"""Deterministic P165 public-discovery bridge replay.

This script is intentionally standard-library only.  It replays the finite
P142/P144 predecessor reports and emits a fail-closed P165 permission table.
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


ROOT = Path(__file__).resolve().parents[3]
PROBLEM_DIR = ROOT / "problem_165_relation_dependency_public_discovery_bridge"
WORKSTREAM = PROBLEM_DIR / "workstreams" / "P165-W01-public-discovery-relation-dependency-bridge"
REPORT_PATH = WORKSTREAM / "p165_public_discovery_bridge_report.json"
SUMMARY_PATH = WORKSTREAM / "p165_public_discovery_bridge_summary.csv"
LEAN_PATH = WORKSTREAM / "public_discovery_permission_bridge.lean"
MANIFEST_PATH = PROBLEM_DIR / "artifacts" / "manifest.json"

P142_REPORT = ROOT / "problem_142_prime_lattice_replay_field_formal_obligation_gate" / "workstreams" / "P142-W01-replay-field-obligation-lean-gate" / "replay_field_obligation_report.json"
P142_LEAN = ROOT / "problem_142_prime_lattice_replay_field_formal_obligation_gate" / "workstreams" / "P142-W01-replay-field-obligation-lean-gate" / "replay_field_obligation_gate.lean"
P144_REPORT = ROOT / "problem_144_dependency_endpoint_permission_lean_bridge" / "workstreams" / "P144-W01-dependency-endpoint-permission-lean-bridge" / "p144_dependency_endpoint_permission_report.json"
P144_LEAN = ROOT / "problem_144_dependency_endpoint_permission_lean_bridge" / "workstreams" / "P144-W01-dependency-endpoint-permission-lean-bridge" / "dependency_endpoint_permission_bridge.lean"
P094_REPORT = ROOT / "problem_94_relation_source_field_completeness_gate" / "workstreams" / "P094-W01-source-field-completeness-linter" / "source_field_completeness_report.json"
P110_REPORT = ROOT / "problem_110_relation_dependency_replay_payload_join_gate" / "workstreams" / "P110-W01-relation-payload-join-linter" / "relation_payload_join_report.json"
P035_ROWS = ROOT / "problem_35_prime_lattice_relation_scarcity_formal_gate" / "workstreams" / "P035-W01-p003-finite-gate-adapter" / "adapted_p003_rows.json"

EXPECTED_P142_VERDICT_COUNTS = {
    "aggregate_only_no_endpoint": 41,
    "endpoint_payload_without_lattice_replay": 8,
    "replayable_dependency_endpoint": 3,
    "retained_rank_threshold_replay": 6,
    "unsupported_lattice_factor_claim": 3,
}
EXPECTED_P142_PERMISSION_COUNTS = {
    "endpoint_without_replay_denied": 8,
    "factor_certificate_denied": 41,
    "replay_only_denied": 6,
    "replayable_endpoint_allowed": 3,
    "unsupported_claim_denied": 3,
}
EXPECTED_P144_VERDICT_COUNTS = {
    "aggregate_only_no_mask_replay": 52,
    "endpoint_without_dependency_replay": 10,
    "replayable_dependency_with_endpoint": 1,
    "supplied_mask_minimal": 4,
    "unsupported_discovered_dependency": 0,
}
EXPECTED_P144_PERMISSION_COUNTS = {
    "allow_replayable_dependency_endpoint": 1,
    "deny_aggregate_only": 52,
    "deny_endpoint_without_replay": 10,
    "deny_supplied_mask_only": 4,
    "deny_unsupported_discovered_dependency": 0,
}
P165_CONSTRUCTORS = [
    "aggregate_relation_only",
    "replay_fields_missing",
    "dependency_mask_supplied_only",
    "endpoint_without_dependency_replay",
    "replayable_dependency_endpoint",
    "factor_payload_present",
    "unsupported_discovered_relation_endpoint",
    "source_drift_or_unknown",
]


class GateFailure(RuntimeError):
    pass


def rel(path: Path) -> str:
    return path.resolve().relative_to(ROOT).as_posix()


def sha256_path(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_json(path: Path) -> Any:
    if not path.exists():
        raise GateFailure(f"missing input: {rel(path)}")
    try:
        with path.open("r", encoding="utf-8") as handle:
            return json.load(handle)
    except json.JSONDecodeError as exc:
        raise GateFailure(f"invalid JSON in {rel(path)}: {exc}") from exc


def require(condition: bool, message: str) -> None:
    if not condition:
        raise GateFailure(message)


def count(rows: list[dict[str, Any]], key: str) -> dict[str, int]:
    return dict(sorted(Counter(row.get(key) for row in rows).items()))


def validate_p142(report: dict[str, Any]) -> None:
    rows = report.get("rows")
    require(isinstance(rows, list), "P142 rows missing or not a list")
    require(len(rows) == 61, f"P142 row-count drift: observed {len(rows)} expected 61")
    require(report.get("parameters", {}).get("expected_row_count") == 61, "P142 expected row count changed")
    require(count(rows, "p124_final_verdict") == EXPECTED_P142_VERDICT_COUNTS, "P142 verdict-count drift")
    require(count(rows, "p142_endpoint_permission_verdict") == EXPECTED_P142_PERMISSION_COUNTS, "P142 permission-count drift")
    coverage = report.get("coverage", {})
    require(coverage.get("inherited_drift_total") == 0, "P142 inherited drift is nonzero")
    require(coverage.get("boundary_guard_failures") == 0, "P142 boundary guard failures are nonzero")
    require(coverage.get("unsupported_lattice_factor_claim_promotions") == 0, "P142 unsupported claim promotion is nonzero")
    for row in rows:
        row_label = f"P142 row {row.get('p142_row_index')}"
        require(row.get("source_row_id"), f"{row_label} missing source_row_id")
        require(row.get("source_problem_workstream"), f"{row_label} missing source_problem_workstream")
        require(row.get("normalized_join_key"), f"{row_label} missing normalized_join_key")
        require(row.get("inherited_mismatch_status") == "zero_mismatch", f"{row_label} inherited drift is nonzero")
        if row.get("p124_final_verdict") == "unsupported_lattice_factor_claim":
            require(row.get("factor_certificate_allowed_by_p142") is False, f"{row_label} promotes unsupported P142 claim")


def validate_p144(report: dict[str, Any]) -> None:
    rows = report.get("rows")
    require(isinstance(rows, list), "P144 rows missing or not a list")
    require(len(rows) == 67, f"P144 row-count drift: observed {len(rows)} expected 67")
    require(report.get("p122_final_verdict_counts") == EXPECTED_P144_VERDICT_COUNTS, "P144 verdict-count drift")
    require(report.get("p144_permission_counts") == EXPECTED_P144_PERMISSION_COUNTS, "P144 permission-count drift")
    drift_totals = report.get("drift_totals", {})
    require(all(value == 0 for value in drift_totals.values()), "P144 inherited drift totals are nonzero")
    require(report.get("unsupported_discovered_dependency_violations") == 0, "P144 unsupported dependency promotion is nonzero")
    for row in rows:
        row_label = f"P144 row {row.get('p144_row_id')}"
        require(row.get("p144_row_id"), "P144 row missing p144_row_id")
        require(row.get("source_row_id"), f"{row_label} missing source_row_id")
        require(row.get("source_problem_workstream"), f"{row_label} missing source_problem_workstream")
        require(row.get("inherited_drift_status") == "zero_mismatch", f"{row_label} inherited drift is nonzero")
        require(row.get("inherited_mismatch_list") == [], f"{row_label} inherited mismatch list is nonempty")
        if row.get("p122_final_verdict") == "unsupported_discovered_dependency":
            require(row.get("p144_permission_verdict") == "deny_unsupported_discovered_dependency", f"{row_label} promotes unsupported P144 claim")


def validate_provenance_guards(p094: dict[str, Any], p110: dict[str, Any], p035: dict[str, Any]) -> dict[str, Any]:
    require(p094.get("status") == "pass", "P094 retained-field guard did not pass")
    require(p094.get("expected_vs_observed_mismatch_count") == 0, "P094 retained-field drift is nonzero")
    require(p094.get("source_artifact_count") == len(p094.get("classifications", [])) == 5, "P094 source artifact count drift")
    require(p110.get("summary", {}).get("zero_inherited_drift") is True, "P110 zero inherited drift guard is false")
    require(p110.get("summary", {}).get("inherited_drift_failures") == 0, "P110 inherited drift failures are nonzero")
    require(p110.get("summary", {}).get("boundary_failures") == 0, "P110 boundary failures are nonzero")
    require(all(item.get("pass") is True for item in p110.get("drift_checks", [])), "P110 drift check failed")
    require(all(item.get("pass") is True for item in p110.get("boundary_checks", [])), "P110 boundary check failed")
    require(p035.get("row_count") == len(p035.get("rows", [])) == 40, "P035 aggregate baseline row-count drift")
    require(p035.get("limitations", {}).get("strict_dependency_replay_available") is False, "P035 strict replay limitation changed")
    return {
        "p094_status": p094.get("status"),
        "p094_expected_vs_observed_mismatch_count": p094.get("expected_vs_observed_mismatch_count"),
        "p110_zero_inherited_drift": p110.get("summary", {}).get("zero_inherited_drift"),
        "p110_inherited_drift_failures": p110.get("summary", {}).get("inherited_drift_failures"),
        "p110_boundary_failures": p110.get("summary", {}).get("boundary_failures"),
        "p035_row_count": p035.get("row_count"),
        "p035_strict_dependency_replay_available": p035.get("limitations", {}).get("strict_dependency_replay_available"),
    }


def p142_constructor(row: dict[str, Any]) -> str:
    verdict = row.get("p124_final_verdict")
    if row.get("inherited_mismatch_status") != "zero_mismatch":
        return "source_drift_or_unknown"
    if verdict == "aggregate_only_no_endpoint":
        return "aggregate_relation_only"
    if verdict == "retained_rank_threshold_replay":
        return "replay_fields_missing"
    if verdict == "endpoint_payload_without_lattice_replay":
        if row.get("accepted_endpoint_payload") is True:
            return "factor_payload_present"
        return "endpoint_without_dependency_replay"
    if verdict == "replayable_dependency_endpoint":
        return "replayable_dependency_endpoint"
    if verdict == "unsupported_lattice_factor_claim":
        return "unsupported_discovered_relation_endpoint"
    return "source_drift_or_unknown"


def p144_constructor(row: dict[str, Any]) -> str:
    verdict = row.get("p122_final_verdict")
    if row.get("inherited_drift_status") != "zero_mismatch" or row.get("inherited_mismatch_list") != []:
        return "source_drift_or_unknown"
    if verdict == "aggregate_only_no_mask_replay":
        return "aggregate_relation_only"
    if verdict == "supplied_mask_minimal":
        return "dependency_mask_supplied_only"
    if verdict == "endpoint_without_dependency_replay":
        if row.get("endpoint_payload_accepted") is True:
            return "factor_payload_present"
        return "endpoint_without_dependency_replay"
    if verdict == "replayable_dependency_with_endpoint":
        return "replayable_dependency_endpoint"
    if verdict == "unsupported_discovered_dependency":
        return "unsupported_discovered_relation_endpoint"
    return "source_drift_or_unknown"


def p142_retained_replay(row: dict[str, Any]) -> bool:
    return row.get("replayable_dependency_endpoint_status") == "same_row_replay_and_accepted_endpoint_payload"


def p144_retained_replay(row: dict[str, Any]) -> bool:
    return row.get("replay_evidence") is True and row.get("replay_field_class") == "named_row_rank_threshold_replay"


def map_p142(report: dict[str, Any]) -> list[dict[str, Any]]:
    mapped = []
    for row in report["rows"]:
        constructor = p142_constructor(row)
        retained_replay = p142_retained_replay(row)
        accepted_endpoint = row.get("accepted_endpoint_payload") is True and row.get("endpoint_nontriviality_status") == "accepted_nontrivial"
        predecessor_allows = row.get("p142_endpoint_permission_verdict") == "replayable_endpoint_allowed"
        drift_free = row.get("inherited_mismatch_status") == "zero_mismatch"
        allowed = (
            constructor == "replayable_dependency_endpoint"
            and retained_replay
            and accepted_endpoint
            and predecessor_allows
            and drift_free
        )
        mapped.append(
            {
                "p165_row_id": f"P165:P142:{row['p142_row_index']:02d}",
                "source_artifact": rel(P142_REPORT),
                "source_family": "P142",
                "source_row_id": row["source_row_id"],
                "source_problem_workstream": row["source_problem_workstream"],
                "predecessor_row_id": row["p142_row_index"],
                "predecessor_verdict": row["p124_final_verdict"],
                "predecessor_permission": row["p142_endpoint_permission_verdict"],
                "p165_constructor": constructor,
                "p165_public_discovery_permission": "allow_public_discovery_endpoint" if allowed else "deny_public_discovery_endpoint",
                "retained_replay_evidence": retained_replay,
                "replay_field_status": row.get("replayable_dependency_endpoint_status"),
                "strict_replay_allowed": row.get("strict_replay_allowed"),
                "endpoint_payload_status": "accepted" if row.get("accepted_endpoint_payload") is True else "missing_or_rejected",
                "accepted_nontrivial_endpoint_payload": accepted_endpoint,
                "nontriviality_status": row.get("endpoint_nontriviality_status"),
                "inherited_drift_status": row.get("inherited_mismatch_status"),
                "reason_codes": row.get("reason_codes", []),
                "evidence_paths": row.get("evidence_paths", []),
                "normalized_join_key": row.get("normalized_join_key"),
            }
        )
    return mapped


def map_p144(report: dict[str, Any]) -> list[dict[str, Any]]:
    mapped = []
    for row in report["rows"]:
        constructor = p144_constructor(row)
        retained_replay = p144_retained_replay(row)
        accepted_endpoint = row.get("endpoint_payload_accepted") is True and row.get("endpoint_nontriviality_status") == "accepted_nontrivial"
        predecessor_allows = row.get("p144_permission_verdict") == "allow_replayable_dependency_endpoint"
        drift_free = row.get("inherited_drift_status") == "zero_mismatch" and row.get("inherited_mismatch_list") == []
        allowed = (
            constructor == "replayable_dependency_endpoint"
            and retained_replay
            and accepted_endpoint
            and predecessor_allows
            and drift_free
        )
        mapped.append(
            {
                "p165_row_id": f"P165:P144:{row['p144_row_id'].split(':')[-1]}",
                "source_artifact": rel(P144_REPORT),
                "source_family": "P144",
                "source_row_id": row["source_row_id"],
                "source_problem_workstream": row["source_problem_workstream"],
                "predecessor_row_id": row["p144_row_id"],
                "predecessor_verdict": row["p122_final_verdict"],
                "predecessor_permission": row["p144_permission_verdict"],
                "p165_constructor": constructor,
                "p165_public_discovery_permission": "allow_public_discovery_endpoint" if allowed else "deny_public_discovery_endpoint",
                "retained_replay_evidence": retained_replay,
                "replay_field_status": row.get("replay_field_class"),
                "strict_replay_allowed": row.get("replay_evidence"),
                "endpoint_payload_status": row.get("endpoint_payload_verdict"),
                "accepted_nontrivial_endpoint_payload": accepted_endpoint,
                "nontriviality_status": row.get("endpoint_nontriviality_status"),
                "inherited_drift_status": row.get("inherited_drift_status"),
                "reason_codes": row.get("reason_codes", []),
                "evidence_paths": row.get("evidence_paths", []),
                "normalized_join_key": row.get("source_row_id"),
            }
        )
    return mapped


def guard_counters(rows: list[dict[str, Any]]) -> dict[str, int]:
    denied_constructors = set(P165_CONSTRUCTORS) - {"replayable_dependency_endpoint"}
    return {
        "denied_constructor_rows_labelled_allowed": sum(
            row["p165_constructor"] in denied_constructors
            and row["p165_public_discovery_permission"] == "allow_public_discovery_endpoint"
            for row in rows
        ),
        "aggregate_only_allowed": sum(row["p165_constructor"] == "aggregate_relation_only" and row["p165_public_discovery_permission"].startswith("allow") for row in rows),
        "replay_fields_missing_allowed": sum(row["p165_constructor"] == "replay_fields_missing" and row["p165_public_discovery_permission"].startswith("allow") for row in rows),
        "supplied_mask_only_allowed": sum(row["p165_constructor"] == "dependency_mask_supplied_only" and row["p165_public_discovery_permission"].startswith("allow") for row in rows),
        "endpoint_without_replay_allowed": sum(row["p165_constructor"] == "endpoint_without_dependency_replay" and row["p165_public_discovery_permission"].startswith("allow") for row in rows),
        "factor_payload_without_replay_allowed": sum(row["p165_constructor"] == "factor_payload_present" and row["p165_public_discovery_permission"].startswith("allow") for row in rows),
        "unsupported_allowed": sum(row["p165_constructor"] == "unsupported_discovered_relation_endpoint" and row["p165_public_discovery_permission"].startswith("allow") for row in rows),
        "drift_or_unknown_allowed": sum(row["p165_constructor"] == "source_drift_or_unknown" and row["p165_public_discovery_permission"].startswith("allow") for row in rows),
    }


def build_report() -> dict[str, Any]:
    p142 = load_json(P142_REPORT)
    p144 = load_json(P144_REPORT)
    p094 = load_json(P094_REPORT)
    p110 = load_json(P110_REPORT)
    p035 = load_json(P035_ROWS)
    validate_p142(p142)
    validate_p144(p144)
    provenance = validate_provenance_guards(p094, p110, p035)
    rows = map_p142(p142) + map_p144(p144)
    constructor_counts = {name: count for name, count in sorted(Counter(row["p165_constructor"] for row in rows).items())}
    for constructor in P165_CONSTRUCTORS:
        constructor_counts.setdefault(constructor, 0)
    constructor_counts = dict(sorted(constructor_counts.items()))
    permission_counts = dict(sorted(Counter(row["p165_public_discovery_permission"] for row in rows).items()))
    guards = guard_counters(rows)
    report = {
        "schema_version": "p165.public_discovery_relation_dependency_bridge.v1",
        "problem_id": "problem_165",
        "work_order_id": "P165-W01-public-discovery-relation-dependency-bridge",
        "claim_boundary": (
            "Finite P142/P144 retained RSA-style relation/dependency rows only; "
            "the P165 permission rule is not relation discovery, factor recovery, "
            "lattice/CVP/Coppersmith/GNFS progress, an asymptotic speed-up, or a practical RSA break."
        ),
        "inputs": {
            rel(P142_REPORT): sha256_path(P142_REPORT),
            rel(P142_LEAN): sha256_path(P142_LEAN),
            rel(P144_REPORT): sha256_path(P144_REPORT),
            rel(P144_LEAN): sha256_path(P144_LEAN),
            rel(P094_REPORT): sha256_path(P094_REPORT),
            rel(P110_REPORT): sha256_path(P110_REPORT),
            rel(P035_ROWS): sha256_path(P035_ROWS),
        },
        "source_coverage": {
            "p142_rows": len(p142["rows"]),
            "p144_rows": len(p144["rows"]),
            "p165_rows": len(rows),
            "p142_rows_mapped": sum(row["source_family"] == "P142" for row in rows),
            "p144_rows_mapped": sum(row["source_family"] == "P144" for row in rows),
            "missing_source_row_ids": 0,
            "invented_provenance_rows": 0,
        },
        "predecessor_counts": {
            "p142_verdict_counts": EXPECTED_P142_VERDICT_COUNTS,
            "p142_permission_counts": EXPECTED_P142_PERMISSION_COUNTS,
            "p144_verdict_counts": EXPECTED_P144_VERDICT_COUNTS,
            "p144_permission_counts": EXPECTED_P144_PERMISSION_COUNTS,
        },
        "p165_constructor_vocabulary": P165_CONSTRUCTORS,
        "p165_constructor_counts": constructor_counts,
        "p165_permission_counts": permission_counts,
        "provenance_drift_guards": provenance,
        "inherited_drift_total": sum(row["p165_constructor"] == "source_drift_or_unknown" for row in rows),
        "denied_label_guard_counters": guards,
        "self_test": {
            "exact_p142_source_coverage": len(p142["rows"]) == 61 and sum(row["source_family"] == "P142" for row in rows) == 61,
            "exact_p144_source_coverage": len(p144["rows"]) == 67 and sum(row["source_family"] == "P144" for row in rows) == 67,
            "closed_constructor_vocabulary": sorted(constructor_counts) == sorted(P165_CONSTRUCTORS),
            "zero_denied_rows_promoted": all(value == 0 for value in guards.values()),
            "zero_inherited_drift": sum(row["p165_constructor"] == "source_drift_or_unknown" for row in rows) == 0,
        },
        "lean": {
            "path": rel(LEAN_PATH),
            "import_policy": "Std only",
            "theorem_names": [
                "P165PublicDiscovery.aggregateRelationOnly_denied",
                "P165PublicDiscovery.replayFieldsMissing_denied",
                "P165PublicDiscovery.dependencyMaskSuppliedOnly_denied",
                "P165PublicDiscovery.endpointWithoutDependencyReplay_denied",
                "P165PublicDiscovery.factorPayloadPresent_denied",
                "P165PublicDiscovery.unsupportedDiscoveredRelationEndpoint_denied",
                "P165PublicDiscovery.sourceDriftOrUnknown_denied",
                "P165PublicDiscovery.publicDiscoveryRequiresReplayableEndpointAcceptedPayload",
            ],
        },
        "rows": rows,
    }
    require(all(report["self_test"].values()), "P165 self-test condition failed")
    return report


def write_outputs(report: dict[str, Any]) -> None:
    REPORT_PATH.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    fields = [
        "p165_row_id",
        "source_family",
        "source_row_id",
        "predecessor_verdict",
        "predecessor_permission",
        "p165_constructor",
        "p165_public_discovery_permission",
        "retained_replay_evidence",
        "accepted_nontrivial_endpoint_payload",
        "inherited_drift_status",
    ]
    with SUMMARY_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for row in report["rows"]:
            writer.writerow({field: row.get(field) for field in fields})


def build_manifest_entry(report: dict[str, Any]) -> dict[str, Any]:
    output_paths = [Path(__file__).resolve(), REPORT_PATH, SUMMARY_PATH, LEAN_PATH, WORKSTREAM / "RESULT.md"]
    return {
        "id": "P165-W01-public-discovery-relation-dependency-bridge",
        "work_order_id": "P165-W01-public-discovery-relation-dependency-bridge",
        "status": "complete",
        "input_paths": list(report["inputs"].keys()),
        "output_paths": [rel(path) for path in output_paths],
        "commands": [
            "python3 problem_165_relation_dependency_public_discovery_bridge/workstreams/P165-W01-public-discovery-relation-dependency-bridge/p165_public_discovery_bridge.py --self-test",
            "python3 problem_165_relation_dependency_public_discovery_bridge/workstreams/P165-W01-public-discovery-relation-dependency-bridge/p165_public_discovery_bridge.py --self-test --update-manifest",
            "lean problem_165_relation_dependency_public_discovery_bridge/workstreams/P165-W01-public-discovery-relation-dependency-bridge/public_discovery_permission_bridge.lean",
        ],
        "source_coverage": report["source_coverage"],
        "constructor_counts": report["p165_constructor_counts"],
        "permission_counts": report["p165_permission_counts"],
        "denied_label_guard_counters": report["denied_label_guard_counters"],
        "inherited_drift_total": report["inherited_drift_total"],
        "lean_theorem_names": report["lean"]["theorem_names"],
        "parameters": {
            "p165_constructor_vocabulary": report["p165_constructor_vocabulary"],
            "expected_p142_verdict_counts": EXPECTED_P142_VERDICT_COUNTS,
            "expected_p144_verdict_counts": EXPECTED_P144_VERDICT_COUNTS,
            "permission_rule": "allow only replayable_dependency_endpoint with retained replay evidence, accepted nontrivial endpoint payload, predecessor replayable endpoint permission, and zero inherited drift",
        },
        "sha256": {rel(path): sha256_path(path) for path in output_paths if path.exists()},
    }


def update_manifest(report: dict[str, Any]) -> None:
    manifest = load_json(MANIFEST_PATH)
    require(isinstance(manifest, dict), "manifest is not a JSON object")
    artifacts = manifest.setdefault("artifacts", [])
    require(isinstance(artifacts, list), "manifest artifacts is not a list")
    entry = build_manifest_entry(report)
    manifest["artifacts"] = [item for item in artifacts if item.get("id") != entry["id"]]
    manifest["artifacts"].append(entry)
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    verify_manifest(entry)


def verify_manifest(entry: dict[str, Any]) -> None:
    manifest = load_json(MANIFEST_PATH)
    matches = [item for item in manifest.get("artifacts", []) if item.get("id") == entry["id"]]
    require(len(matches) == 1, "manifest does not contain exactly one P165 W01 entry")
    recorded = matches[0]
    for output_path in recorded.get("output_paths", []):
        path = ROOT / output_path
        require(path.exists(), f"manifest output missing: {output_path}")
        require(recorded.get("sha256", {}).get(output_path) == sha256_path(path), f"manifest digest mismatch: {output_path}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true", help="run closed-vocabulary and guard checks")
    parser.add_argument("--update-manifest", action="store_true", help="update problem_165 artifact manifest")
    args = parser.parse_args(argv)
    try:
        report = build_report()
        write_outputs(report)
        if args.update_manifest:
            update_manifest(report)
        elif MANIFEST_PATH.exists():
            manifest = load_json(MANIFEST_PATH)
            for item in manifest.get("artifacts", []):
                if item.get("id") == "P165-W01-public-discovery-relation-dependency-bridge":
                    verify_manifest(item)
        if args.self_test:
            require(REPORT_PATH.exists(), "report was not written")
            require(SUMMARY_PATH.exists(), "summary was not written")
            json.loads(REPORT_PATH.read_text(encoding="utf-8"))
            require(sorted(report["p165_constructor_vocabulary"]) == sorted(P165_CONSTRUCTORS), "constructor vocabulary is not closed")
            require(all(value == 0 for value in report["denied_label_guard_counters"].values()), "a denied constructor was promoted")
            require(report["inherited_drift_total"] == 0, "inherited drift is nonzero")
        print(
            "P165 replay complete: "
            f"{report['source_coverage']['p165_rows']} rows, "
            f"{report['p165_permission_counts'].get('allow_public_discovery_endpoint', 0)} allowed, "
            f"{report['p165_permission_counts'].get('deny_public_discovery_endpoint', 0)} denied"
        )
        return 0
    except GateFailure as exc:
        print(f"FAIL-CLOSED: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
