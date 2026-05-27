#!/usr/bin/env python3
"""P132-W01 CPU-local retained-row join and self-test."""

from __future__ import annotations

import argparse
import csv
import hashlib
import importlib.util
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Any


WORK_ORDER_ID = "P132-W01-public-discovery-permission-lean-gate"
PROBLEM_ID = "problem_132"
SCHEMA = "p132_public_discovery_permission_join_report_v1"


def repo_root() -> Path:
    return Path(__file__).resolve().parents[3]


ROOT = repo_root()
PROBLEM_DIR = ROOT / "problem_132_factor_certificate_public_discovery_permission_lean_gate"
WORKSTREAM_DIR = PROBLEM_DIR / "workstreams" / WORK_ORDER_ID
REPORT_PATH = WORKSTREAM_DIR / "public_discovery_permission_report.json"
SUMMARY_PATH = WORKSTREAM_DIR / "public_discovery_permission_summary.csv"
LEAN_PATH = WORKSTREAM_DIR / "PublicDiscoveryPermissionGate.lean"
RESULT_PATH = WORKSTREAM_DIR / "RESULT.md"
MANIFEST_PATH = PROBLEM_DIR / "artifacts" / "manifest.json"

INPUT_PATHS = {
    "p011_kernel": "problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W01-factor-certificate-kernel/factor_certificate_kernel.lean",
    "p011_valid": "problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W02-certificate-format-spec/valid_certificates.json",
    "p011_invalid": "problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W02-certificate-format-spec/invalid_certificates.json",
    "p011_validator": "problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W02-certificate-format-spec/validate_certificates.py",
    "p091_report": "problem_91_factor_certificate_payload_normal_form_gate/workstreams/P091-W01-payload-normal-form-validator/validation_report.json",
    "p091_fixtures": "problem_91_factor_certificate_payload_normal_form_gate/workstreams/P091-W01-payload-normal-form-validator/fixtures.json",
    "p091_lean": "problem_91_factor_certificate_payload_normal_form_gate/workstreams/P091-W01-payload-normal-form-validator/SharedFactorPayload.lean",
    "p102_report": "problem_102_factor_seeded_certificate_provenance_gate/workstreams/P102-W01-factor-seeded-provenance-linter/provenance_linter_report.json",
    "p115_report": "problem_115_certificate_source_family_public_discovery_contract_gate/workstreams/P115-W01-certificate-source-family-public-discovery-linter/certificate_source_family_public_discovery_report.json",
    "p115_summary": "problem_115_certificate_source_family_public_discovery_contract_gate/workstreams/P115-W01-certificate-source-family-public-discovery-linter/certificate_source_family_public_discovery_summary.csv",
    "p115_labels": "problem_115_certificate_source_family_public_discovery_contract_gate/workstreams/P115-W01-certificate-source-family-public-discovery-linter/source_family_public_discovery_labels.md",
}

P132_LABELS = {
    "verification_only_accepted_certificate",
    "factor_seeded_verification_only",
    "malformed_or_rejected_certificate",
    "explicit_side_information_endpoint",
    "transfer_only",
    "retained_public_discovery_endpoint",
}

PROMOTED_LEAN_THEOREMS = [
    "publicDiscoveryPermission_requires_payload_and_provenance",
    "factor_seeded_verification_only_rejected",
    "verification_only_accepted_certificate_rejected",
    "malformed_or_rejected_certificate_rejected",
    "explicit_side_information_endpoint_rejected",
    "transfer_only_rejected",
    "p011_direct_product_verification_only_rejected",
    "p011_square_certificate_verification_only_rejected",
    "p102_factor_seeded_direct_payload_rejected",
    "p091_malformed_direct_product_rejected",
    "retained_square_endpoint_public_discovery_permitted",
]


def rel(path: Path) -> str:
    return path.resolve().relative_to(ROOT).as_posix()


def sha256_path(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def source_digest_entry(path: str, key: str | None = None) -> dict[str, str]:
    full = ROOT / path
    entry = {"path": path, "sha256": sha256_path(full)}
    if key is not None:
        entry["key"] = key
    return entry


def load_json(path: str) -> Any:
    with (ROOT / path).open("r", encoding="utf-8") as handle:
        return json.load(handle)


def load_p011_validator():
    validator_path = ROOT / INPUT_PATHS["p011_validator"]
    spec = importlib.util.spec_from_file_location("p011_validate_certificates", validator_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load P011 validator from {validator_path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def payload_shape_from_p011_variant(variant: str) -> str:
    if variant == "direct_product":
        return "direct_divisor_product"
    if variant in {"square_congruence_gcd_minus", "square_congruence_gcd_plus"}:
        return "square_congruence_endpoint"
    return "other_or_malformed"


def payload_shape_from_p091_fixture(row: dict[str, Any] | None) -> str:
    if not row:
        return "other_or_malformed"
    kind = row.get("source_preconditions", {}).get("kind")
    if kind == "direct_product":
        return "direct_divisor_product"
    if kind in {"square_endpoint", "cfrac_denominator_free_endpoint", "finite_list_dependency"}:
        return "square_congruence_endpoint"
    return "other_or_malformed"


def payload_shape_from_p102_row(row: dict[str, Any]) -> str:
    reasons = set(row.get("reason_codes", []))
    if "direct_product_witness" in reasons:
        return "direct_divisor_product"
    if "square_congruence_gcd_endpoint" in reasons:
        return "square_congruence_endpoint"
    return "other_or_malformed"


def payload_shape_from_p115_row(row: dict[str, Any]) -> str:
    if row.get("p115_label") == "independent_endpoint_with_required_fields":
        return "square_congruence_endpoint"
    fields = row.get("retained_source_family_fields", {})
    if "endpoint_gcd_payload" in fields:
        return "square_congruence_endpoint"
    if "factor" in json.dumps(fields, sort_keys=True) or "cofactor" in json.dumps(fields, sort_keys=True):
        return "direct_divisor_product"
    return "other_or_malformed"


def p132_label_for_p011(expected: str) -> str:
    if expected == "accept":
        return "verification_only_accepted_certificate"
    return "malformed_or_rejected_certificate"


def p132_label_for_p091(row: dict[str, Any]) -> str:
    if row.get("observed_outcome") == "accept":
        return "verification_only_accepted_certificate"
    return "malformed_or_rejected_certificate"


def p132_label_for_p102(row: dict[str, Any]) -> str:
    reasons = set(row.get("reason_codes", []))
    if "factor_seeded_window_policy_inputs" in reasons:
        return "factor_seeded_verification_only"
    label = row.get("p102_provenance_label")
    status = row.get("p102_provenance_status")
    if status != "accepted_provenance_row":
        return "malformed_or_rejected_certificate"
    if label == "verification_only_supplied_factor":
        return "verification_only_accepted_certificate"
    if label in {"explicit_side_information_certificate", "independent_relation_endpoint"}:
        return "explicit_side_information_endpoint"
    return "malformed_or_rejected_certificate"


def p132_label_for_p115(row: dict[str, Any]) -> str:
    label = row.get("p115_label")
    if label == "accepted_verification_only":
        return "verification_only_accepted_certificate"
    if label == "explicit_side_information_endpoint":
        return "explicit_side_information_endpoint"
    if label == "transfer_only_not_discovery":
        return "transfer_only"
    if label == "independent_endpoint_with_required_fields" and row.get("public_discovery_allowed") is True:
        return "retained_public_discovery_endpoint"
    return "malformed_or_rejected_certificate"


def public_discovery_permission(payload_shape: str, p132_label: str, observed_outcome: str | None) -> bool:
    accepted = observed_outcome == "accept"
    payload_ok = payload_shape in {"direct_divisor_product", "square_congruence_endpoint"}
    provenance_ok = p132_label == "retained_public_discovery_endpoint"
    return accepted and payload_ok and provenance_ok


def mismatch(expected: str | None, observed: str | None) -> bool:
    return expected in {"accept", "reject"} and observed in {"accept", "reject"} and expected != observed


def source_paths_with_digests(paths: list[Any]) -> list[dict[str, str]]:
    entries = []
    for item in paths:
        if isinstance(item, dict) and "path" in item:
            entry = {"path": item["path"], "sha256": item.get("sha256") or sha256_path(ROOT / item["path"])}
        elif isinstance(item, str):
            entry = source_digest_entry(item)
        else:
            continue
        entries.append(entry)
    return entries


def retained_fields_source_family(row: dict[str, Any]) -> str | None:
    fields = row.get("retained_source_family_fields", {})
    return fields.get("source_family") or fields.get("upstream_source_family")


def build_p011_rows() -> list[dict[str, Any]]:
    validator = load_p011_validator()
    rows = []
    for key in ["p011_valid", "p011_invalid"]:
        path = INPUT_PATHS[key]
        document = load_json(path)
        fixture_set = document["fixture_set"]
        for case in document["cases"]:
            ok, outcome, detail = validator.run_case(
                case["name"],
                case["expected"],
                case.get("expected_error_contains"),
                case["certificate"],
            )
            observed = "accept" if outcome == "ACCEPT" else "reject"
            variant = case["certificate"].get("variant", "unknown")
            p132_label = p132_label_for_p011(case["expected"])
            payload_shape = payload_shape_from_p011_variant(variant)
            row_mismatches = []
            if not ok or mismatch(case["expected"], observed):
                row_mismatches.append("p011_expected_outcome_drift")
            rows.append(
                {
                    "p132_row_id": f"P011::{fixture_set}::{case['name']}",
                    "source_problem": "P011",
                    "source_table": fixture_set,
                    "source_row_id": case["name"],
                    "source_family": "P011",
                    "source_path_digests": [source_digest_entry(path)],
                    "upstream_expected_outcome": case["expected"],
                    "upstream_observed_outcome": observed,
                    "upstream_reason_code": case.get("expected_error_contains", "accepted")
                    if observed == "reject"
                    else "accepted",
                    "upstream_label": variant,
                    "p132_payload_shape": payload_shape,
                    "p132_permission_label": p132_label,
                    "public_discovery_permission": public_discovery_permission(
                        payload_shape, p132_label, observed
                    ),
                    "mismatch_list": row_mismatches,
                    "validator_detail": detail,
                }
            )
    return rows


def build_report() -> dict[str, Any]:
    p091_report = load_json(INPUT_PATHS["p091_report"])
    p091_fixtures = load_json(INPUT_PATHS["p091_fixtures"])
    p102_report = load_json(INPUT_PATHS["p102_report"])
    p115_report = load_json(INPUT_PATHS["p115_report"])

    p091_fixture_by_id = {row["row_id"]: row for row in p091_fixtures["rows"]}
    p102_by_key = {
        (row["source_family"], row["row_id"]): row for row in p102_report["rows"]
    }
    p115_by_p091_id = {
        row["source_row_id"]: row
        for row in p115_report["rows"]
        if row["source_problem"] == "P091" and row["source_table"] == "validation_rows"
    }
    p115_by_p102_key = {}
    for row in p115_report["rows"]:
        if row["source_problem"] == "P102" and row["source_table"] == "provenance_rows":
            key = (retained_fields_source_family(row), row["source_row_id"])
            p115_by_p102_key[key] = row

    p011_rows = build_p011_rows()

    p091_rows = []
    for row in p091_report["rows"]:
        fixture = p091_fixture_by_id.get(row["row_id"])
        p115_row = p115_by_p091_id.get(row["row_id"])
        p132_label = p132_label_for_p091(row)
        payload_shape = payload_shape_from_p091_fixture(fixture)
        observed = row.get("observed_outcome")
        row_mismatches = list(row.get("mismatch_list", []))
        if mismatch(row.get("expected_outcome"), observed):
            row_mismatches.append("p091_expected_outcome_drift")
        if not p115_row:
            row_mismatches.append("missing_p115_p091_join")
        p091_rows.append(
            {
                "p132_row_id": f"P091::validation_rows::{row['row_id']}",
                "source_problem": "P091",
                "source_table": "validation_rows",
                "source_row_id": row["row_id"],
                "source_family": row.get("source_family"),
                "source_path_digests": source_paths_with_digests(row.get("source_paths", [])),
                "upstream_expected_outcome": row.get("expected_outcome"),
                "upstream_observed_outcome": observed,
                "upstream_reason_code": row.get("reason_code"),
                "upstream_label": row.get("source_family"),
                "p132_payload_shape": payload_shape,
                "p132_permission_label": p132_label,
                "public_discovery_permission": public_discovery_permission(
                    payload_shape, p132_label, observed
                ),
                "mismatch_list": row_mismatches,
                "p115_join": None
                if not p115_row
                else {
                    "p115_label": p115_row["p115_label"],
                    "public_discovery_allowed": p115_row["public_discovery_allowed"],
                    "unsupported_public_discovery": p115_row["unsupported_public_discovery"],
                    "mismatch_list": p115_row["mismatch_list"],
                },
            }
        )

    p102_rows = []
    for row in p102_report["rows"]:
        p115_row = p115_by_p102_key.get((row["source_family"], row["row_id"]))
        p132_label = p132_label_for_p102(row)
        payload_shape = payload_shape_from_p102_row(row)
        observed = row.get("upstream_observed_outcome")
        row_mismatches = list(row.get("mismatches", []))
        if mismatch(row.get("upstream_expected_outcome"), observed):
            row_mismatches.append("p102_expected_outcome_drift")
        if not p115_row:
            row_mismatches.append("missing_p115_p102_join")
        p102_rows.append(
            {
                "p132_row_id": f"P102::provenance_rows::{row['source_family']}::{row['row_id']}",
                "source_problem": "P102",
                "source_table": "provenance_rows",
                "source_row_id": row["row_id"],
                "source_family": row.get("source_family"),
                "source_path_digests": source_paths_with_digests(row.get("source_paths", [])),
                "upstream_expected_outcome": row.get("upstream_expected_outcome"),
                "upstream_observed_outcome": observed,
                "upstream_reason_code": row.get("upstream_reason_code") or row.get("reason_code"),
                "upstream_label": row.get("p102_provenance_label"),
                "p102_provenance_status": row.get("p102_provenance_status"),
                "p132_payload_shape": payload_shape,
                "p132_permission_label": p132_label,
                "public_discovery_permission": public_discovery_permission(
                    payload_shape, p132_label, observed
                ),
                "mismatch_list": row_mismatches,
                "p115_join": None
                if not p115_row
                else {
                    "p115_label": p115_row["p115_label"],
                    "public_discovery_allowed": p115_row["public_discovery_allowed"],
                    "unsupported_public_discovery": p115_row["unsupported_public_discovery"],
                    "mismatch_list": p115_row["mismatch_list"],
                },
            }
        )

    p115_rows = []
    for index, row in enumerate(p115_report["rows"]):
        p132_label = p132_label_for_p115(row)
        payload_shape = payload_shape_from_p115_row(row)
        observed = row.get("upstream_observed_outcome")
        row_mismatches = list(row.get("mismatch_list", []))
        if mismatch(row.get("upstream_expected_outcome"), observed):
            row_mismatches.append("p115_inherited_expected_outcome_drift")
        if row.get("unsupported_public_discovery"):
            row_mismatches.append("p115_unsupported_public_discovery")
        p115_rows.append(
            {
                "p132_row_id": f"P115::{row['source_problem']}::{row['source_table']}::{index}::{row['source_row_id']}",
                "source_problem": "P115",
                "source_table": row["source_table"],
                "source_row_id": row["source_row_id"],
                "source_family": retained_fields_source_family(row),
                "source_path_digests": source_paths_with_digests(
                    row.get("retained_source_family_fields", {}).get("source_paths", [])
                ),
                "p115_source_problem": row["source_problem"],
                "upstream_expected_outcome": row.get("upstream_expected_outcome"),
                "upstream_observed_outcome": observed,
                "upstream_reason_code": row.get("upstream_reason_code"),
                "upstream_label": row.get("upstream_label"),
                "p115_label": row.get("p115_label"),
                "p115_reason_code": row.get("p115_reason_code"),
                "p132_payload_shape": payload_shape,
                "p132_permission_label": p132_label,
                "public_discovery_permission": public_discovery_permission(
                    payload_shape, p132_label, observed
                ),
                "p115_public_discovery_allowed": row.get("public_discovery_allowed"),
                "p115_unsupported_public_discovery": row.get("unsupported_public_discovery"),
                "mismatch_list": row_mismatches,
            }
        )

    all_rows = p011_rows + p091_rows + p102_rows + p115_rows
    permission_counts = Counter(row["p132_permission_label"] for row in all_rows)
    payload_counts = Counter(row["p132_payload_shape"] for row in all_rows)
    public_permission_total = sum(1 for row in all_rows if row["public_discovery_permission"])
    mismatch_total = sum(len(row["mismatch_list"]) for row in all_rows)
    p115_unsupported_total = sum(
        1 for row in p115_rows if row["p115_unsupported_public_discovery"]
    )
    drift_total = sum(
        1
        for row in all_rows
        if mismatch(row.get("upstream_expected_outcome"), row.get("upstream_observed_outcome"))
    )

    lean_gate = run_lean_gate()

    return {
        "schema": SCHEMA,
        "problem_id": PROBLEM_ID,
        "work_order_id": WORK_ORDER_ID,
        "claim_boundary": (
            "Finite retained P011/P091/P102/P115 RSA-style certificate and "
            "payload rows only; verifies permission labels and does not claim "
            "public-N factor recovery, hidden leakage, relation generation, "
            "asymptotic speed-up, or practical RSA breakage."
        ),
        "input_paths": [
            source_digest_entry(path, key=key) for key, path in INPUT_PATHS.items()
        ],
        "permission_vocabulary": sorted(P132_LABELS),
        "predicate_summary": {
            "payload_shapes_that_can_be_public_discovery": [
                "direct_divisor_product",
                "square_congruence_endpoint",
            ],
            "provenance_labels_that_permit_public_discovery": [
                "retained_public_discovery_endpoint"
            ],
            "rule": (
                "public_discovery_permission is true only when the upstream "
                "row is accepted, the payload shape is direct divisor-product "
                "or square-congruence endpoint, and the retained provenance "
                "label is retained_public_discovery_endpoint."
            ),
        },
        "summary": {
            "source_row_counts": {
                "P011.fixture_rows": len(p011_rows),
                "P091.validation_rows": len(p091_rows),
                "P102.provenance_rows": len(p102_rows),
                "P115.source_family_rows": len(p115_rows),
            },
            "p115_source_row_counts": p115_report["summary"]["source_row_counts"],
            "permission_label_counts": dict(sorted(permission_counts.items())),
            "payload_shape_counts": dict(sorted(payload_counts.items())),
            "public_discovery_permission_total": public_permission_total,
            "drift_totals": {
                "expected_outcome_drift_total": drift_total,
                "p091_total_mismatches": p091_report["summary"]["total_mismatches"],
                "p102_expected_outcome_drift_total": p102_report["summary"][
                    "expected_outcome_drift_total"
                ],
                "p102_mismatch_total": p102_report["summary"]["mismatch_total"],
                "p115_inherited_outcome_drift_total": p115_report["summary"][
                    "inherited_outcome_drift_total"
                ],
                "p115_unsupported_public_discovery_total": p115_unsupported_total,
            },
            "mismatch_total": mismatch_total,
            "coverage": {
                "p011_fixture_rows": len(p011_rows) == 4,
                "p091_all_rows": len(p091_rows) == p091_report["summary"]["row_count"] == 10,
                "p102_all_rows": len(p102_rows) == p102_report["summary"]["row_count"] == 23,
                "p115_all_rows": len(p115_rows) == p115_report["summary"]["row_count"] == 176,
                "p115_coverage_exact": p115_report["summary"]["coverage_exact"],
            },
        },
        "lean_gate": lean_gate,
        "rows": {
            "p011_fixture_rows": p011_rows,
            "p091_payload_normal_form_rows": p091_rows,
            "p102_provenance_rows": p102_rows,
            "p115_source_family_rows": p115_rows,
        },
    }


def run_lean_gate() -> dict[str, Any]:
    if not LEAN_PATH.exists():
        return {
            "path": rel(LEAN_PATH),
            "status": "blocked",
            "blocker": "missing_import",
            "command": f"lean {rel(LEAN_PATH)}",
            "returncode": None,
            "promoted_theorems": [],
        }
    command = ["lean", rel(LEAN_PATH)]
    completed = subprocess.run(
        command,
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    return {
        "path": rel(LEAN_PATH),
        "status": "checked" if completed.returncode == 0 else "blocked",
        "blocker": None if completed.returncode == 0 else "proof_engineering_timebox",
        "command": " ".join(command),
        "returncode": completed.returncode,
        "stdout": completed.stdout,
        "stderr": completed.stderr,
        "promoted_theorems": PROMOTED_LEAN_THEOREMS if completed.returncode == 0 else [],
    }


def write_report(report: dict[str, Any]) -> None:
    REPORT_PATH.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def write_summary_csv(report: dict[str, Any]) -> None:
    rows = []
    for family, count in report["summary"]["source_row_counts"].items():
        rows.append(
            {
                "section": family,
                "row_count": count,
                "permission_label_counts": "",
                "public_discovery_permission_total": "",
                "expected_outcome_drift_total": "",
                "mismatch_total": "",
            }
        )
    rows.append(
        {
            "section": "all_joined_rows",
            "row_count": sum(report["summary"]["source_row_counts"].values()),
            "permission_label_counts": json.dumps(
                report["summary"]["permission_label_counts"], sort_keys=True
            ),
            "public_discovery_permission_total": report["summary"][
                "public_discovery_permission_total"
            ],
            "expected_outcome_drift_total": report["summary"]["drift_totals"][
                "expected_outcome_drift_total"
            ],
            "mismatch_total": report["summary"]["mismatch_total"],
        }
    )
    with SUMMARY_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def expected_output_paths() -> list[Path]:
    outputs = [
        Path(__file__).resolve(),
        REPORT_PATH,
        SUMMARY_PATH,
        LEAN_PATH,
    ]
    if RESULT_PATH.exists():
        outputs.append(RESULT_PATH)
    return outputs


def update_manifest(report: dict[str, Any]) -> None:
    if MANIFEST_PATH.exists():
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    else:
        manifest = {"artifacts": [], "created_at": "2026-05-22T23:29:32Z", "problem": PROBLEM_ID}
    other_artifacts = [
        entry
        for entry in manifest.get("artifacts", [])
        if entry.get("work_order_id") != WORK_ORDER_ID
    ]
    output_entries = []
    for path in expected_output_paths():
        if not path.exists():
            continue
        output_entries.append(
            {
                "path": rel(path),
                "sha256": sha256_path(path),
                "kind": kind_for_output(path),
                "work_order_id": WORK_ORDER_ID,
            }
        )
    manifest["artifacts"] = other_artifacts + output_entries
    manifest["problem"] = PROBLEM_ID
    manifest["p132_w01"] = {
        "work_order_id": WORK_ORDER_ID,
        "input_paths": report["input_paths"],
        "output_paths": output_entries,
        "command_lines": [
            f"python3 {rel(Path(__file__).resolve())} --self-test --update-manifest",
            f"lean {rel(LEAN_PATH)}",
            f"python3 -m json.tool {rel(REPORT_PATH)} >/dev/null",
            f"python3 -m json.tool {rel(MANIFEST_PATH)} >/dev/null",
        ],
        "row_counts": report["summary"]["source_row_counts"],
        "permission_label_counts": report["summary"]["permission_label_counts"],
        "drift_totals": report["summary"]["drift_totals"],
        "lean_command_status": report["lean_gate"],
    }
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def kind_for_output(path: Path) -> str:
    if path == Path(__file__).resolve():
        return "cpu_join_script"
    if path == REPORT_PATH:
        return "json_report"
    if path == SUMMARY_PATH:
        return "summary_table"
    if path == LEAN_PATH:
        return "lean_permission_gate"
    if path == RESULT_PATH:
        return "workstream_result"
    return "artifact"


def manifest_errors() -> list[str]:
    errors = []
    if not MANIFEST_PATH.exists():
        return ["manifest_missing"]
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    by_path = {entry.get("path"): entry for entry in manifest.get("artifacts", [])}
    for path in expected_output_paths():
        if not path.exists():
            errors.append(f"output_missing:{rel(path)}")
            continue
        entry = by_path.get(rel(path))
        if not entry:
            errors.append(f"manifest_missing_output:{rel(path)}")
            continue
        actual = sha256_path(path)
        if entry.get("sha256") != actual:
            errors.append(f"manifest_digest_mismatch:{rel(path)}")
    return errors


def self_test(report: dict[str, Any]) -> list[str]:
    errors = []
    coverage = report["summary"]["coverage"]
    for key, ok in coverage.items():
        if not ok:
            errors.append(f"coverage_failed:{key}")
    drift = report["summary"]["drift_totals"]
    for key in [
        "expected_outcome_drift_total",
        "p091_total_mismatches",
        "p102_expected_outcome_drift_total",
        "p102_mismatch_total",
        "p115_inherited_outcome_drift_total",
        "p115_unsupported_public_discovery_total",
    ]:
        if drift.get(key) != 0:
            errors.append(f"nonzero_drift_or_mismatch:{key}={drift.get(key)}")
    if report["summary"]["mismatch_total"] != 0:
        errors.append(f"nonzero_join_mismatch_total:{report['summary']['mismatch_total']}")
    if report["lean_gate"]["status"] != "checked":
        errors.append(f"lean_gate_not_checked:{report['lean_gate'].get('blocker')}")
    try:
        json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"report_json_parse_failed:{exc}")
    errors.extend(manifest_errors())
    unsupported_rows = [
        row
        for row in report["rows"]["p115_source_family_rows"]
        if row["p115_unsupported_public_discovery"]
    ]
    if unsupported_rows:
        errors.append(f"unsupported_public_discovery_rows:{len(unsupported_rows)}")
    inherited_without_permission = [
        row
        for row in report["rows"]["p115_source_family_rows"]
        if row["p115_public_discovery_allowed"] and not row["public_discovery_permission"]
    ]
    if inherited_without_permission:
        errors.append(
            f"p115_public_discovery_not_reproduced:{len(inherited_without_permission)}"
        )
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="run coverage and manifest checks")
    parser.add_argument(
        "--update-manifest",
        action="store_true",
        help="refresh artifacts/manifest.json for P132-W01 outputs",
    )
    args = parser.parse_args(argv)

    report = build_report()
    write_report(report)
    write_summary_csv(report)
    if args.update_manifest:
        update_manifest(report)
    if args.self_test:
        errors = self_test(report)
        if errors:
            for error in errors:
                print(f"FAIL {error}", file=sys.stderr)
            return 1
        print(
            "PASS p132_w01_self_test "
            f"rows={sum(report['summary']['source_row_counts'].values())} "
            f"public_discovery_permission_total="
            f"{report['summary']['public_discovery_permission_total']}"
        )
    else:
        print(f"wrote {rel(REPORT_PATH)}")
        print(f"wrote {rel(SUMMARY_PATH)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

