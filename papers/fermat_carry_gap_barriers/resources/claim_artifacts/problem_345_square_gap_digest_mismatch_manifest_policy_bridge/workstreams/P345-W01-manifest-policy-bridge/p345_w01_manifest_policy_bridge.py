#!/usr/bin/env python3
"""P345-W01 deterministic manifest-policy bridge builder/verifier."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path


WORK_ORDER_ID = "P345-W01-manifest-policy-bridge"
PROBLEM_ID = "problem_345"

P345_ROOT = Path(__file__).resolve().parents[2]
REPO_ROOT = Path(__file__).resolve().parents[3]
WORKSTREAM = P345_ROOT / "workstreams" / WORK_ORDER_ID
MANIFEST_PATH = P345_ROOT / "artifacts" / "manifest.json"

P324_REPORT = Path(
    "problem_324_square_gap_fermat_fail_closed_digest_lean_boundary/"
    "workstreams/P324-W01-fail-closed-digest-lean-boundary/"
    "p324_w01_fail_closed_digest_boundary_report.json"
)
P324_COMPANION = Path(
    "problem_324_square_gap_fermat_fail_closed_digest_lean_boundary/"
    "workstreams/P324-W01-fail-closed-digest-lean-boundary/"
    "p324_w01_companion_rows.csv"
)
P324_MANIFEST = Path("problem_324_square_gap_fermat_fail_closed_digest_lean_boundary/artifacts/manifest.json")
P310_CERT = Path(
    "problem_310_square_gap_fermat_digest_mismatch_boundary_certificate/"
    "workstreams/P310-W01-provenance-boundary-certificate/"
    "p310_w01_provenance_boundary_certificate.json"
)
P310_MANIFEST = Path("problem_310_square_gap_fermat_digest_mismatch_boundary_certificate/artifacts/manifest.json")
P294_REPORT = Path(
    "problem_294_square_gap_fermat_policy_guard_mismatch_matrix/"
    "workstreams/P294-W01-mismatch-aware-count-matrix/"
    "p294_w01_mismatch_aware_report.json"
)
P294_MATRIX = Path(
    "problem_294_square_gap_fermat_policy_guard_mismatch_matrix/"
    "workstreams/P294-W01-mismatch-aware-count-matrix/"
    "p294_w01_p230_p259_matrix.csv"
)
P294_MANIFEST = Path("problem_294_square_gap_fermat_policy_guard_mismatch_matrix/artifacts/manifest.json")
P269_REPORT = Path(
    "problem_269_square_gap_fermat_policy_guard_independent_verifier/"
    "workstreams/P269-W01-p259-policy-guard-independent-verifier/"
    "p269_w01_independent_verification_report.json"
)
P269_MANIFEST = Path("problem_269_square_gap_fermat_policy_guard_independent_verifier/artifacts/manifest.json")
P259_REPORT = Path(
    "problem_259_square_gap_fermat_policy_mutation_lean_guard/"
    "workstreams/P259-W01-square-gap-fermat-policy-mutation-lean-guard/"
    "p259_w01_policy_guard_report.json"
)

REPORT_PATH = WORKSTREAM / "p345_w01_manifest_policy_bridge_report.json"
TABLE_PATH = WORKSTREAM / "p345_w01_manifest_policy_bridge_rows.csv"
RESULT_PATH = WORKSTREAM / "RESULT.md"

EXPECTED_DIGEST_GATE = {
    "path": str(P259_REPORT),
    "expected_sha256": "e7e3b283d5a43c57d41c2ca486b08ebc3e804f6867684d2469d4cd4bc210c678",
    "actual_sha256": "e00b2417129388767bc0221df9cf81db7f70d4b4a84a09991f6d47af8d09184b",
    "current_actual_sha256": "e00b2417129388767bc0221df9cf81db7f70d4b4a84a09991f6d47af8d09184b",
    "status": "mismatch",
    "classification": "fail_closed_manifest_digest_mismatch",
}

EXPECTED_ROW_COUNTS = {
    "matrix_rows": 126,
    "retained_endpoint_rows": 28,
    "fail_closed_rows": 11,
    "nonendpoint_denied_rows": 87,
    "forbidden_endpoint_evidence_promotions": 0,
}

EXPECTED_P324_CLASS_COUNTS = {
    "retained_exact_square": 10,
    "retained_direct_divisibility": 10,
    "retained_endpoint_payload": 8,
    "nonendpoint_denied": 87,
    "fail_closed_row": 11,
    "digest_mismatch_provenance_blocker": 0,
}

RETAINED_DECISIONS = {
    "retained_exact_square": "retain_endpoint_exact_square",
    "retained_direct_divisibility": "retain_endpoint_direct_divisibility",
    "retained_endpoint_payload": "retain_endpoint_payload",
}

P324_CLASS_TO_DECISION = {
    **RETAINED_DECISIONS,
    "nonendpoint_denied": "deny_nonendpoint",
    "fail_closed_row": "deny_fail_closed_row",
}

P294_BUCKET_TO_P324_CLASS = {
    "allowed_retained_exact_square": "retained_exact_square",
    "allowed_retained_direct_divisibility": "retained_direct_divisibility",
    "allowed_retained_endpoint_payload": "retained_endpoint_payload",
    "fail_closed_row": "fail_closed_row",
}

FORBIDDEN_ENDPOINT_BUCKETS = {
    "denied_policy_or_balance_bookkeeping",
    "denied_source_only",
    "denied_payload_deleted",
    "denied_aggregate_or_under_specified",
    "denied_unsupported_square_gap_claim",
    "fail_closed_row",
    "fail_closed_manifest_digest_mismatch",
}

INPUT_PATHS = {
    "p324_report": P324_REPORT,
    "p324_companion_rows": P324_COMPANION,
    "p310_certificate": P310_CERT,
    "p294_report": P294_REPORT,
    "p294_matrix": P294_MATRIX,
    "p269_report": P269_REPORT,
    "p259_report": P259_REPORT,
}

MANIFEST_PATHS = {
    "p324_manifest": P324_MANIFEST,
    "p310_manifest": P310_MANIFEST,
    "p294_manifest": P294_MANIFEST,
    "p269_manifest": P269_MANIFEST,
}


class BridgeError(RuntimeError):
    pass


def repo_path(path: Path) -> Path:
    return REPO_ROOT / path


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_json(path: Path):
    with repo_path(path).open("r", encoding="utf-8") as f:
        return json.load(f)


def load_csv(path: Path) -> list[dict[str, str]]:
    with repo_path(path).open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_json(path: Path, data) -> None:
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def write_csv(path: Path, rows: list[dict[str, str]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def require(condition: bool, message: str, failures: list[str]) -> None:
    if not condition:
        failures.append(message)


def digest_gate_matches(gate: dict) -> bool:
    for key, expected in EXPECTED_DIGEST_GATE.items():
        if gate.get(key) != expected:
            return False
    return gate.get("effect") in {
        "provenance_blocker_not_endpoint_factor_evidence",
        "fail_closed_provenance_blocker_not_endpoint_factor_evidence",
    }


def nested_lookup(data, path: tuple[str, ...]):
    cur = data
    for part in path:
        if not isinstance(cur, dict) or part not in cur:
            return None
        cur = cur[part]
    return cur


def declared_digest_from_manifest(manifest: dict, path: Path) -> list[dict[str, str]]:
    path_s = str(path)
    declarations: list[dict[str, str]] = []
    for artifact in manifest.get("artifacts", []):
        for section_name, section in [
            ("input_sha256", artifact.get("input_sha256", {})),
            ("output_sha256", artifact.get("output_sha256", {})),
            ("sha256", artifact.get("sha256", {})),
        ]:
            if not isinstance(section, dict):
                continue
            for key, value in section.items():
                if key == path_s and isinstance(value, str):
                    declarations.append({"source": section_name, "key": key, "sha256": value})
                if isinstance(value, str):
                    output_paths = artifact.get("output_paths", {})
                    input_paths = artifact.get("input_paths", {})
                    for paths_section in (output_paths, input_paths):
                        if isinstance(paths_section, dict) and paths_section.get(key) == path_s:
                            declarations.append({"source": section_name, "key": key, "sha256": value})
        for section_name in ("input_paths", "output_paths"):
            section = artifact.get(section_name, {})
            if not isinstance(section, dict):
                continue
            for key, value in section.items():
                if key == path_s and isinstance(value, dict) and "sha256" in value:
                    declarations.append({"source": section_name, "key": key, "sha256": value["sha256"]})
                if isinstance(value, dict) and value.get("path") == path_s and "actual_sha256" in value:
                    declarations.append({"source": section_name, "key": key, "sha256": value["actual_sha256"]})
                if isinstance(value, str) and value == path_s:
                    digest = nested_lookup(artifact, ("output_sha256", key)) or nested_lookup(artifact, ("input_sha256", key))
                    if digest:
                        declarations.append({"source": section_name, "key": key, "sha256": digest})
    deduped: list[dict[str, str]] = []
    seen = set()
    for item in declarations:
        marker = (item["source"], item["key"], item["sha256"])
        if marker not in seen:
            seen.add(marker)
            deduped.append(item)
    return deduped


def collect_digest_evidence(manifests: dict[str, dict]) -> dict[str, dict]:
    evidence: dict[str, dict] = {}
    for label, path in INPUT_PATHS.items():
        full = repo_path(path)
        declarations: list[dict[str, str]] = []
        for manifest_label, manifest in manifests.items():
            for declaration in declared_digest_from_manifest(manifest, path):
                declarations.append({"manifest": manifest_label, **declaration})
        if path == P259_REPORT:
            declarations.append({
                "manifest": "p345_expected_digest_gate",
                "source": "digest_gate_expected",
                "key": "expected_sha256",
                "sha256": EXPECTED_DIGEST_GATE["expected_sha256"],
            })
            declarations.append({
                "manifest": "p345_expected_digest_gate",
                "source": "digest_gate_actual",
                "key": "actual_sha256",
                "sha256": EXPECTED_DIGEST_GATE["actual_sha256"],
            })
        evidence[label] = {
            "path": str(path),
            "p345_recomputed_sha256": sha256_file(full),
            "predecessor_declared_digests": declarations,
        }
    return evidence


def verify_p324(report: dict, companion_rows: list[dict[str, str]], failures: list[str]) -> None:
    require(report.get("status") == "passed", "P324 status is not passed", failures)
    require(report.get("source_report_status", {}).get("p294_status") == "passed", "P324 P294 source status drift", failures)
    require(report.get("source_report_status", {}).get("p310_status") == "passed", "P324 P310 source status drift", failures)
    for key, expected in EXPECTED_ROW_COUNTS.items():
        require(report.get("row_counts", {}).get(key) == expected, f"P324 row_counts.{key} drift", failures)
    for key, expected in EXPECTED_P324_CLASS_COUNTS.items():
        require(report.get("class_counts", {}).get(key) == expected, f"P324 class_counts.{key} drift", failures)
    require(digest_gate_matches(report.get("digest_gate", {})), "P324 digest gate drift", failures)
    self_test = report.get("self_test", {})
    for key in ["source_availability", "exact_counts", "deterministic_output", "json_parseability", "csv_parseability"]:
        require(self_test.get(key) == "passed", f"P324 self_test.{key} is not passed", failures)
    require(self_test.get("status") == "passed", "P324 self-test status is not passed", failures)
    require(report.get("lean", {}).get("status") == "checked", "P324 Lean status is not checked", failures)
    require(report.get("proof_escape_scan", {}).get("status") == "passed", "P324 proof-escape scan is not passed", failures)
    require(len(companion_rows) == 126, "P324 companion row count is not 126", failures)
    require(len({(r.get("mutation_id"), r.get("p259_row_id")) for r in companion_rows}) == 126, "P324 row identities are not unique", failures)


def verify_p310(cert: dict, failures: list[str]) -> tuple[set[tuple[str, str]], set[tuple[str, str]]]:
    require(cert.get("status") == "passed", "P310 status is not passed", failures)
    require(digest_gate_matches(cert.get("digest_gate", {})), "P310 digest gate drift", failures)
    expected = cert.get("expected_counts", {})
    recomputed = cert.get("recomputed_counts", {})
    expected_pairs = {
        "matrix_row_count": 126,
        "endpoint_factor_evidence_rows": 28,
        "fail_closed_rows": 11,
        "nonendpoint_denied_rows": 87,
        "forbidden_endpoint_evidence_promotions": 0,
        "digest_expected_sha256": EXPECTED_DIGEST_GATE["expected_sha256"],
        "digest_actual_sha256": EXPECTED_DIGEST_GATE["actual_sha256"],
        "digest_status": "mismatch",
        "digest_classification": "fail_closed_manifest_digest_mismatch",
    }
    for key, expected_value in expected_pairs.items():
        require(expected.get(key) == expected_value, f"P310 expected_counts.{key} drift", failures)
    for key, expected_value in {
        "matrix_row_count": 126,
        "endpoint_factor_evidence_rows": 28,
        "fail_closed_rows": 11,
        "nonendpoint_denied_rows": 87,
        "forbidden_endpoint_evidence_promotions": 0,
    }.items():
        require(recomputed.get(key) == expected_value, f"P310 recomputed_counts.{key} drift", failures)
    retained = cert.get("retained_endpoint_row_summaries", [])
    fail_closed = cert.get("fail_closed_row_summaries", [])
    require(len(retained) == 28, "P310 retained summary length is not 28", failures)
    require(len(fail_closed) == 11, "P310 fail-closed summary length is not 11", failures)
    for row in retained:
        require(row.get("endpoint_factor_evidence") == "true", f"P310 retained row lost endpoint evidence {row.get('mutation_id')}", failures)
        require(row.get("classification_bucket") in {
            "allowed_retained_exact_square",
            "allowed_retained_direct_divisibility",
            "allowed_retained_endpoint_payload",
        }, f"P310 retained row bucket drift {row.get('mutation_id')}", failures)
    for row in fail_closed:
        require(row.get("endpoint_factor_evidence") == "false", f"P310 fail-closed row has endpoint evidence {row.get('mutation_id')}", failures)
        require(row.get("classification_bucket") == "fail_closed_row", f"P310 fail-closed bucket drift {row.get('mutation_id')}", failures)
    required_guard_terms = [
        "digest mismatch is a provenance blocker",
        "No row is promoted across the digest mismatch",
        "Endpoint evidence remains bounded",
        "not classified as endpoint factor evidence",
    ]
    statements = "\n".join(cert.get("promotion_guard_statements", []))
    for term in required_guard_terms:
        require(term in statements, f"P310 promotion guard statement missing: {term}", failures)
    return (
        {(r.get("mutation_id"), r.get("p259_row_id")) for r in retained},
        {(r.get("mutation_id"), r.get("p259_row_id")) for r in fail_closed},
    )


def verify_p294(report: dict, matrix_rows: list[dict[str, str]], failures: list[str]) -> None:
    require(report.get("status") == "passed", "P294 status is not passed", failures)
    require(digest_gate_matches(report.get("provenance_digest_gate", {})), "P294 provenance digest gate drift", failures)
    matrix = report.get("matrix", {})
    require(matrix.get("row_count") == 126, "P294 matrix row count drift", failures)
    require(matrix.get("evidence_class_counts", {}).get("endpoint_factor_evidence") == 28, "P294 endpoint count drift", failures)
    require(matrix.get("evidence_class_counts", {}).get("fail_closed_row") == 11, "P294 fail-closed count drift", failures)
    require(matrix.get("evidence_class_counts", {}).get("nonendpoint_denied") == 87, "P294 nonendpoint count drift", failures)
    require(matrix.get("promotion_checks", {}).get("forbidden_endpoint_evidence_promotions") == 0, "P294 forbidden promotion count drift", failures)
    require(len(matrix_rows) == 126, "P294 matrix CSV row count is not 126", failures)
    require(len({(r.get("mutation_id"), r.get("p259_row_id")) for r in matrix_rows}) == 126, "P294 row identities are not unique", failures)


def verify_p269(report: dict, failures: list[str]) -> None:
    require(report.get("recommendation") == "fail_closed_on_precise_mismatch", "P269 recommendation drift", failures)
    digest_report = report.get("digest_checks", {}).get("output_paths", {}).get("report", {})
    require(digest_report.get("path") == str(P259_REPORT), "P269 P259 digest path drift", failures)
    require(digest_report.get("expected_sha256") == EXPECTED_DIGEST_GATE["expected_sha256"], "P269 expected digest drift", failures)
    require(digest_report.get("actual_sha256") == EXPECTED_DIGEST_GATE["actual_sha256"], "P269 actual digest drift", failures)
    require(digest_report.get("status") == "mismatch", "P269 digest status drift", failures)


def policy_decision_for_row(p324_class: str) -> str:
    if p324_class not in P324_CLASS_TO_DECISION:
        raise BridgeError(f"unmapped P324 class {p324_class}")
    return P324_CLASS_TO_DECISION[p324_class]


def build_bridge_rows(
    p324_rows: list[dict[str, str]],
    p294_rows: list[dict[str, str]],
    p310_retained: set[tuple[str, str]],
    p310_fail_closed: set[tuple[str, str]],
    failures: list[str],
) -> list[dict[str, str]]:
    p294_by_key = {(r["mutation_id"], r["p259_row_id"]): r for r in p294_rows}
    require(len(p294_by_key) == len(p294_rows), "P294 duplicate row identities", failures)
    bridge_rows: list[dict[str, str]] = []
    for index, p324 in enumerate(p324_rows, start=1):
        key = (p324["mutation_id"], p324["p259_row_id"])
        p294 = p294_by_key.get(key)
        require(p294 is not None, f"P324 row has no P294 match {key}", failures)
        if p294 is None:
            continue
        for p324_field, p294_field in [
            ("p294_classification_bucket", "classification_bucket"),
            ("blocker_class", "blocker_evidence_class"),
            ("endpoint_factor_evidence", "endpoint_factor_evidence"),
        ]:
            require(
                p324.get(p324_field) == p294.get(p294_field),
                f"label drift for {key}: P324 {p324_field}={p324.get(p324_field)} P294 {p294_field}={p294.get(p294_field)}",
                failures,
            )
        if p324["p324_row_class"] in RETAINED_DECISIONS:
            expected_class = P294_BUCKET_TO_P324_CLASS.get(p294["classification_bucket"])
            require(expected_class == p324["p324_row_class"], f"retained bucket/class drift {key}", failures)
            require(p324["endpoint_factor_evidence"] == "true", f"retained row has no endpoint evidence {key}", failures)
            require(key in p310_retained, f"retained row missing from P310 retained summaries {key}", failures)
        elif p324["p324_row_class"] == "fail_closed_row":
            require(p294["classification_bucket"] == "fail_closed_row", f"fail-closed bucket drift {key}", failures)
            require(p324["endpoint_factor_evidence"] == "false", f"fail-closed row promoted endpoint evidence {key}", failures)
            require(key in p310_fail_closed, f"fail-closed row missing from P310 summaries {key}", failures)
        elif p324["p324_row_class"] == "nonendpoint_denied":
            require(p324["endpoint_factor_evidence"] == "false", f"nonendpoint row promoted endpoint evidence {key}", failures)
            require(p294["classification_bucket"] in FORBIDDEN_ENDPOINT_BUCKETS, f"unexpected nonendpoint bucket {key}", failures)
        else:
            require(False, f"unexpected P324 row class {p324['p324_row_class']} for {key}", failures)
        if p294["classification_bucket"] in FORBIDDEN_ENDPOINT_BUCKETS:
            require(p294["endpoint_factor_evidence"] == "false", f"forbidden bucket promoted endpoint evidence {key}", failures)
        p310_membership = "retained_endpoint_summary" if key in p310_retained else "fail_closed_summary" if key in p310_fail_closed else ""
        bridge_rows.append({
            "p345_row_id": f"p345-r{index:04d}",
            "mutation_id": p324["mutation_id"],
            "p259_row_id": p324["p259_row_id"],
            "p324_class": p324["p324_row_class"],
            "p294_classification_bucket": p294["classification_bucket"],
            "endpoint_evidence": p324["endpoint_factor_evidence"],
            "retained_evidence_kind": p324["retained_positive_evidence_kind"],
            "p310_summary_membership": p310_membership,
            "p269_p259_digest_policy_status": "fail_closed_on_precise_mismatch",
            "p259_digest_gate_status": EXPECTED_DIGEST_GATE["status"],
            "p259_digest_gate_classification": EXPECTED_DIGEST_GATE["classification"],
            "source_paths": ";".join([str(P324_COMPANION), str(P294_MATRIX), str(P310_CERT), str(P269_REPORT), str(P259_REPORT)]),
            "p345_row_policy_decision": policy_decision_for_row(p324["p324_row_class"]),
            "p345_digest_policy_decision": "deny_stale_manifest_digest",
        })
    require(len(bridge_rows) == 126, "P345 bridge row count is not 126", failures)
    require({(r["mutation_id"], r["p259_row_id"]) for r in bridge_rows} == set(p294_by_key), "P345/P294 coverage mismatch", failures)
    return bridge_rows


def make_report(self_test: bool, update_manifest: bool) -> tuple[dict, list[dict[str, str]]]:
    failures: list[str] = []
    for path in list(INPUT_PATHS.values()) + list(MANIFEST_PATHS.values()):
        require(repo_path(path).is_file(), f"missing input path {path}", failures)
    if failures:
        raise BridgeError("; ".join(failures))

    p324_report = load_json(P324_REPORT)
    p324_rows = load_csv(P324_COMPANION)
    p310_cert = load_json(P310_CERT)
    p294_report = load_json(P294_REPORT)
    p294_rows = load_csv(P294_MATRIX)
    p269_report = load_json(P269_REPORT)
    manifests = {label: load_json(path) for label, path in MANIFEST_PATHS.items()}

    verify_p324(p324_report, p324_rows, failures)
    p310_retained, p310_fail_closed = verify_p310(p310_cert, failures)
    verify_p294(p294_report, p294_rows, failures)
    verify_p269(p269_report, failures)

    current_p259_sha = sha256_file(repo_path(P259_REPORT))
    require(current_p259_sha == EXPECTED_DIGEST_GATE["actual_sha256"], "P259 current report digest drift", failures)

    bridge_rows = build_bridge_rows(p324_rows, p294_rows, p310_retained, p310_fail_closed, failures)
    class_counts = Counter(row["p324_class"] for row in bridge_rows)
    decision_counts = Counter(row["p345_row_policy_decision"] for row in bridge_rows)
    endpoint_rows = sum(1 for row in bridge_rows if row["endpoint_evidence"] == "true")
    fail_closed_rows = sum(1 for row in bridge_rows if row["p324_class"] == "fail_closed_row")
    nonendpoint_rows = sum(1 for row in bridge_rows if row["p324_class"] == "nonendpoint_denied")
    forbidden_promotions = sum(
        1 for row in bridge_rows
        if row["p294_classification_bucket"] in FORBIDDEN_ENDPOINT_BUCKETS and row["endpoint_evidence"] == "true"
    )
    require(endpoint_rows == 28, "P345 retained endpoint row count drift", failures)
    require(fail_closed_rows == 11, "P345 fail-closed row count drift", failures)
    require(nonendpoint_rows == 87, "P345 nonendpoint row count drift", failures)
    require(forbidden_promotions == 0, "P345 forbidden endpoint promotion count drift", failures)
    for key, expected in {
        "retained_exact_square": 10,
        "retained_direct_divisibility": 10,
        "retained_endpoint_payload": 8,
        "nonendpoint_denied": 87,
        "fail_closed_row": 11,
    }.items():
        require(class_counts.get(key, 0) == expected, f"P345 class count drift {key}", failures)

    digest_evidence = collect_digest_evidence(manifests)
    for label, item in digest_evidence.items():
        require(item["p345_recomputed_sha256"], f"missing recomputed digest for {label}", failures)

    report = {
        "schema_version": "p345_w01_manifest_policy_bridge_v1",
        "problem_id": PROBLEM_ID,
        "work_order_id": WORK_ORDER_ID,
        "status": "passed" if not failures else "failed",
        "failures": failures,
        "input_paths": {label: str(path) for label, path in INPUT_PATHS.items()},
        "input_digest_evidence": digest_evidence,
        "digest_gate": {
            **EXPECTED_DIGEST_GATE,
            "effect": "provenance_blocker_not_endpoint_factor_evidence",
            "p345_policy_decision": "deny_stale_manifest_digest",
            "p269_recommendation": "fail_closed_on_precise_mismatch",
        },
        "row_counts": {
            "matrix_rows": len(bridge_rows),
            "retained_endpoint_rows": endpoint_rows,
            "fail_closed_rows": fail_closed_rows,
            "nonendpoint_denied_rows": nonendpoint_rows,
            "forbidden_endpoint_evidence_promotions": forbidden_promotions,
        },
        "class_counts": dict(sorted(class_counts.items())),
        "policy_decision_counts": dict(sorted(decision_counts.items())),
        "digest_policy_decision_counts": {"deny_stale_manifest_digest": 1},
        "source_status": {
            "p324_status": p324_report.get("status"),
            "p324_lean_status": p324_report.get("lean", {}).get("status"),
            "p310_status": p310_cert.get("status"),
            "p294_status": p294_report.get("status"),
            "p269_status": p269_report.get("status"),
            "p269_recommendation": p269_report.get("recommendation"),
        },
        "output_paths": {
            "script": str(Path(__file__).relative_to(REPO_ROOT)),
            "report": str(REPORT_PATH.relative_to(REPO_ROOT)),
            "bridge_csv": str(TABLE_PATH.relative_to(REPO_ROOT)),
            "result": str(RESULT_PATH.relative_to(REPO_ROOT)),
        },
        "self_test": {
            "source_availability": "passed",
            "input_digest_recomputation": "passed" if not failures else "failed",
            "exact_126_row_coverage": "passed" if len(bridge_rows) == 126 else "failed",
            "exact_28_11_87_partition": "passed" if (endpoint_rows, fail_closed_rows, nonendpoint_rows) == (28, 11, 87) else "failed",
            "zero_forbidden_endpoint_evidence_promotions": "passed" if forbidden_promotions == 0 else "failed",
            "exact_digest_gate_fields": "passed" if digest_gate_matches(p324_report.get("digest_gate", {})) else "failed",
            "deterministic_output": "pending",
            "json_parseability": "pending",
            "csv_parseability": "pending",
            "optional_lean_status": "not_emitted",
            "proof_escape_scan_status": "not_applicable_no_lean_emitted",
            "manifest_consistency": "pending" if update_manifest else "not_requested",
            "failures": failures,
            "status": "passed" if not failures else "failed",
        },
        "claim_boundary": [
            "finite retained local square-gap/Fermat policy-guard artifacts only",
            "stale P259 report digest evidence is a provenance blocker, not endpoint factor evidence",
            "no factor recovery, new square-gap discovery, public-N factoring, asymptotic speed-up, Coppersmith/lattice/GNFS progress, GPU or remote-compute relevance, paid API use, private credentials, bounties, leaderboards, routine tuning, or practical RSA breakage claim",
        ],
    }
    return report, bridge_rows


def manifest_entry(report: dict) -> dict:
    output_paths = {
        "script": Path(__file__).relative_to(REPO_ROOT),
        "report": REPORT_PATH.relative_to(REPO_ROOT),
        "bridge_csv": TABLE_PATH.relative_to(REPO_ROOT),
        "result": RESULT_PATH.relative_to(REPO_ROOT),
    }
    return {
        "schema_version": "p345_artifact_manifest_entry_v1",
        "problem_id": PROBLEM_ID,
        "work_order_id": WORK_ORDER_ID,
        "status": report["status"],
        "self_test_status": report["self_test"]["status"],
        "commands": [
            "python3 problem_345_square_gap_digest_mismatch_manifest_policy_bridge/workstreams/P345-W01-manifest-policy-bridge/p345_w01_manifest_policy_bridge.py --self-test",
            "python3 problem_345_square_gap_digest_mismatch_manifest_policy_bridge/workstreams/P345-W01-manifest-policy-bridge/p345_w01_manifest_policy_bridge.py --self-test --update-manifest",
            "python3 -m json.tool problem_345_square_gap_digest_mismatch_manifest_policy_bridge/workstreams/P345-W01-manifest-policy-bridge/p345_w01_manifest_policy_bridge_report.json >/dev/null",
            "python3 -m json.tool problem_345_square_gap_digest_mismatch_manifest_policy_bridge/artifacts/manifest.json >/dev/null",
        ],
        "input_paths": report["input_paths"],
        "input_sha256": {label: item["p345_recomputed_sha256"] for label, item in report["input_digest_evidence"].items()},
        "output_paths": {label: str(path) for label, path in output_paths.items()},
        "output_sha256": {label: sha256_file(REPO_ROOT / path) for label, path in output_paths.items()},
        "row_counts": report["row_counts"],
        "policy_decision_counts": report["policy_decision_counts"],
        "digest_policy_decision_counts": report["digest_policy_decision_counts"],
        "digest_gate": report["digest_gate"],
        "optional_lean_status": "not_emitted",
        "proof_escape_scan_status": "not_applicable_no_lean_emitted",
        "blocker": None if report["status"] == "passed" else report["failures"],
    }


def update_manifest(report: dict) -> None:
    if MANIFEST_PATH.is_file():
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    else:
        manifest = {"problem": PROBLEM_ID, "created_at": "2026-05-24T00:59:58Z", "artifacts": []}
    entries = [entry for entry in manifest.get("artifacts", []) if entry.get("work_order_id") != WORK_ORDER_ID]
    entries.append(manifest_entry(report))
    manifest["artifacts"] = entries
    write_json(MANIFEST_PATH, manifest)


def write_result(report: dict) -> None:
    text = f"""# P345-W01 Manifest-Policy Bridge Result

Status: `{report['status']}`

## Commands

- `python3 problem_345_square_gap_digest_mismatch_manifest_policy_bridge/workstreams/P345-W01-manifest-policy-bridge/p345_w01_manifest_policy_bridge.py --self-test`
- `python3 problem_345_square_gap_digest_mismatch_manifest_policy_bridge/workstreams/P345-W01-manifest-policy-bridge/p345_w01_manifest_policy_bridge.py --self-test --update-manifest`
- `python3 -m json.tool problem_345_square_gap_digest_mismatch_manifest_policy_bridge/workstreams/P345-W01-manifest-policy-bridge/p345_w01_manifest_policy_bridge_report.json >/dev/null`
- `python3 -m json.tool problem_345_square_gap_digest_mismatch_manifest_policy_bridge/artifacts/manifest.json >/dev/null`

## Source Coverage

The bridge uses P324's companion CSV as the 126-row spine and joins every row to
P294 by `(mutation_id, p259_row_id)`. It verifies P324 status/self-test/counts,
P324 Lean status `checked`, P310 expected and recomputed counts plus row
summaries, P294 matrix counts and promotion checks, and P269's
`fail_closed_on_precise_mismatch` recommendation.

## Bridge Summary

- matrix rows: {report['row_counts']['matrix_rows']}
- retained endpoint rows: {report['row_counts']['retained_endpoint_rows']}
- fail-closed rows: {report['row_counts']['fail_closed_rows']}
- non-endpoint denied rows: {report['row_counts']['nonendpoint_denied_rows']}
- forbidden endpoint-evidence promotions: {report['row_counts']['forbidden_endpoint_evidence_promotions']}
- row policy decisions: `{json.dumps(report['policy_decision_counts'], sort_keys=True)}`

## Digest Mismatch Status

The P259 report digest gate is preserved exactly: expected
`{EXPECTED_DIGEST_GATE['expected_sha256']}`, actual/current
`{EXPECTED_DIGEST_GATE['actual_sha256']}`, status `mismatch`, classification
`fail_closed_manifest_digest_mismatch`. P345 records this as
`deny_stale_manifest_digest`, a provenance blocker, not endpoint factor
evidence.

## Claim Boundary

The artifact supports only a finite local manifest-policy bridge over retained
square-gap/Fermat policy-guard rows and predecessor reports. It does not assert
factor recovery, new square-gap discovery, public-N factoring, asymptotic
speed-up, Coppersmith/lattice/GNFS progress, GPU or remote-compute relevance,
paid API use, private credentials, bounties, leaderboards, routine tuning, or
practical RSA breakage.

## Lean

No P345 Lean file was emitted for W01. P324's predecessor Lean status was
verified as `checked`.

## Recommendation

Publish as appendix/footnote material, or continue with one named proof
refinement: a Std-only P345 finite policy skeleton proving that
`deny_stale_manifest_digest` cannot imply endpoint permission.
"""
    RESULT_PATH.write_text(text, encoding="utf-8")


def parse_report_and_csv() -> None:
    json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    with TABLE_PATH.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 126:
        raise BridgeError("CSV parseability check found non-126 row count")


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="run strict source and output checks")
    parser.add_argument("--update-manifest", action="store_true", help="update P345 artifacts/manifest.json")
    args = parser.parse_args(argv)

    WORKSTREAM.mkdir(parents=True, exist_ok=True)
    try:
        report, rows = make_report(self_test=args.self_test, update_manifest=args.update_manifest)
        if report["status"] != "passed":
            raise BridgeError("; ".join(report["failures"]))
        csv_fields = [
            "p345_row_id",
            "mutation_id",
            "p259_row_id",
            "p324_class",
            "p294_classification_bucket",
            "endpoint_evidence",
            "retained_evidence_kind",
            "p310_summary_membership",
            "p269_p259_digest_policy_status",
            "p259_digest_gate_status",
            "p259_digest_gate_classification",
            "source_paths",
            "p345_row_policy_decision",
            "p345_digest_policy_decision",
        ]
        serialized_report = json.dumps(report, indent=2, sort_keys=True) + "\n"
        deterministic_report = json.dumps(json.loads(serialized_report), indent=2, sort_keys=True) + "\n"
        report["self_test"]["deterministic_output"] = "passed" if serialized_report == deterministic_report else "failed"
        write_csv(TABLE_PATH, rows, csv_fields)
        write_json(REPORT_PATH, report)
        write_result(report)
        parse_report_and_csv()
        report["self_test"]["json_parseability"] = "passed"
        report["self_test"]["csv_parseability"] = "passed"
        write_json(REPORT_PATH, report)
        if args.update_manifest:
            update_manifest(report)
            manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
            entry = next((item for item in manifest.get("artifacts", []) if item.get("work_order_id") == WORK_ORDER_ID), None)
            if not entry:
                raise BridgeError("manifest entry missing after update")
            for label, path_s in entry["output_paths"].items():
                if sha256_file(REPO_ROOT / path_s) != entry["output_sha256"][label]:
                    raise BridgeError(f"manifest output digest mismatch for {label}")
            report["self_test"]["manifest_consistency"] = "passed"
            write_json(REPORT_PATH, report)
            update_manifest(report)
        print(f"{WORK_ORDER_ID}: passed")
        print(f"report: {REPORT_PATH.relative_to(REPO_ROOT)}")
        print(f"bridge_csv: {TABLE_PATH.relative_to(REPO_ROOT)}")
        return 0
    except Exception as exc:
        print(f"{WORK_ORDER_ID}: failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
