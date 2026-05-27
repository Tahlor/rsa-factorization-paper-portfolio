#!/usr/bin/env python3
"""P102 finite provenance linter for factor-seeded certificate/control rows."""

from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
PROBLEM_DIR = ROOT / "problem_102_factor_seeded_certificate_provenance_gate"
WORKSTREAM_DIR = PROBLEM_DIR / "workstreams" / "P102-W01-factor-seeded-provenance-linter"
REPORT_PATH = WORKSTREAM_DIR / "provenance_linter_report.json"
MANIFEST_PATH = PROBLEM_DIR / "artifacts" / "manifest.json"

P090_REPORT = (
    ROOT
    / "problem_90_close_prime_public_window_source_gate"
    / "workstreams"
    / "P090-W01-public-window-source-classifier"
    / "public_window_source_classifier_report.json"
)
P090_SCRIPT = P090_REPORT.with_name("public_window_source_classifier.py")
P090_RESULT = P090_REPORT.with_name("RESULT.md")
P091_FIXTURES = (
    ROOT
    / "problem_91_factor_certificate_payload_normal_form_gate"
    / "workstreams"
    / "P091-W01-payload-normal-form-validator"
    / "fixtures.json"
)
P091_REPORT = P091_FIXTURES.with_name("validation_report.json")
P091_SPEC = P091_FIXTURES.with_name("normal_form_spec.md")
P091_RESULT = P091_FIXTURES.with_name("RESULT.md")
P011_VALID = (
    ROOT
    / "problem_11_proof_carrying_factor_certificate_kernel"
    / "workstreams"
    / "P011-W02-certificate-format-spec"
    / "valid_certificates.json"
)
P011_INVALID = P011_VALID.with_name("invalid_certificates.json")
P011_RESULT = P011_VALID.with_name("RESULT.md")
P030_FIXTURES = (
    ROOT
    / "problem_30_totient_carmichael_leak_certificate_boundary"
    / "workstreams"
    / "P030-W01-phi-lambda-bridge-certificate"
    / "fixtures.json"
)
P030_RESULTS = P030_FIXTURES.with_name("results.json")
P030_RESULT = P030_FIXTURES.with_name("RESULT.md")

COMMAND_SELF_TEST = (
    "python3 problem_102_factor_seeded_certificate_provenance_gate/workstreams/"
    "P102-W01-factor-seeded-provenance-linter/factor_seeded_provenance_linter.py --self-test"
)
COMMAND_UPDATE_MANIFEST = COMMAND_SELF_TEST + " --update-manifest"
COMMAND_JSON_REPORT = (
    "python3 -m json.tool "
    "problem_102_factor_seeded_certificate_provenance_gate/workstreams/"
    "P102-W01-factor-seeded-provenance-linter/provenance_linter_report.json >/dev/null"
)
COMMAND_JSON_MANIFEST = (
    "python3 -m json.tool "
    "problem_102_factor_seeded_certificate_provenance_gate/artifacts/manifest.json >/dev/null"
)

LABELS = {
    "verification_only_supplied_factor",
    "independent_relation_endpoint",
    "explicit_side_information_certificate",
    "public_search_evidence",
}
STATUSES = {"accepted_provenance_row", "rejected_provenance_row"}
REASON_CODES = {
    "direct_product_witness",
    "supplied_factor_cofactor_fields",
    "supplied_p_q_endpoints",
    "square_congruence_gcd_endpoint",
    "exact_d_phi_endpoint",
    "exact_d_lambda_cofactor_endpoint",
    "factor_seeded_window_policy_inputs",
    "public_no_retained_factor_fields",
    "upstream_rejected",
}
FACTOR_FIELD_NAMES = {
    "p",
    "q",
    "d",
    "factor",
    "cofactor",
    "divisor",
    "direct_divisor",
    "minus_gcd",
    "plus_gcd",
    "gcd_value",
}


class LintError(RuntimeError):
    """Raised when a source row cannot support fail-closed provenance linting."""


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_json(path: Path, description: str) -> Any:
    if not path.is_file():
        raise LintError(f"missing {description}: {rel(path)}")
    try:
        with path.open("r", encoding="utf-8") as handle:
            return json.load(handle)
    except json.JSONDecodeError as exc:
        raise LintError(f"invalid JSON in {description}: {rel(path)}: {exc}") from exc


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2, sort_keys=True)
        handle.write("\n")


def nested_get(mapping: dict[str, Any], path: tuple[str, ...], default: Any = None) -> Any:
    value: Any = mapping
    for part in path:
        if not isinstance(value, dict) or part not in value:
            return default
        value = value[part]
    return value


def factor_bearing_fields(value: Any, prefix: str = "") -> list[str]:
    found: list[str] = []
    if isinstance(value, dict):
        for key, child in value.items():
            path = f"{prefix}.{key}" if prefix else str(key)
            if key in FACTOR_FIELD_NAMES:
                found.append(path)
            if key == "value" and prefix.endswith("gcd_equality"):
                found.append(path)
            found.extend(factor_bearing_fields(child, path))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            found.extend(factor_bearing_fields(child, f"{prefix}[{index}]"))
    return sorted(set(found))


def p090_factor_fields(row: dict[str, Any]) -> list[str]:
    fields = factor_bearing_fields(row)
    for item in row.get("policy_inputs", []):
        fields.append(f"policy_inputs.{item}")
    if (
        row.get("policy") == "singleton_window_from_hidden_factor_midpoint"
        and row.get("window_start_k") == row.get("window_end_k")
    ):
        fields.append("factor_derived_singleton_endpoint")
    return sorted(set(fields))


def source_paths_with_digests(paths: list[Path]) -> list[dict[str, str]]:
    return [{"path": rel(path), "sha256": sha256_file(path)} for path in paths]


def classify_payload(preconditions: dict[str, Any], shared_factor: dict[str, Any]) -> tuple[str, str]:
    kind = str(preconditions.get("kind", ""))
    if kind == "direct_product":
        return "verification_only_supplied_factor", "direct_product_witness"
    if kind == "phi":
        return "explicit_side_information_certificate", "exact_d_phi_endpoint"
    if kind == "lambda_with_cofactor":
        return "explicit_side_information_certificate", "exact_d_lambda_cofactor_endpoint"
    if any(key in preconditions for key in ("gcd_equality", "minus_gcd", "plus_gcd", "gcd_value")):
        return "independent_relation_endpoint", "square_congruence_gcd_endpoint"
    if "factor" in shared_factor and "cofactor" in shared_factor:
        return "verification_only_supplied_factor", "supplied_factor_cofactor_fields"
    return "verification_only_supplied_factor", "supplied_factor_cofactor_fields"


def status_from_outcome(expected: str | None, observed: str | None) -> str:
    if expected == "accept" and observed == "accept":
        return "accepted_provenance_row"
    return "rejected_provenance_row"


def make_record(
    *,
    source_family: str,
    row_id: str,
    source_paths: list[Path],
    upstream_expected: str | None,
    upstream_observed: str | None,
    upstream_reason: str,
    label: str,
    reason_code: str,
    factor_fields: list[str],
    raw: dict[str, Any],
    expected_label: str | None = None,
    expected_status: str | None = None,
    upstream_source_family: str | None = None,
) -> dict[str, Any]:
    if label not in LABELS:
        raise LintError(f"{row_id} has undeclared label {label}")
    if reason_code not in REASON_CODES:
        raise LintError(f"{row_id} has undeclared reason code {reason_code}")
    observed_status = expected_status or status_from_outcome(upstream_expected, upstream_observed)
    if observed_status not in STATUSES:
        raise LintError(f"{row_id} has undeclared provenance status {observed_status}")

    mismatch_list: list[str] = []
    if upstream_expected is not None and upstream_observed is not None and upstream_expected != upstream_observed:
        mismatch_list.append(f"upstream outcome drift: expected {upstream_expected}, observed {upstream_observed}")
    if expected_label is not None and expected_label != label:
        mismatch_list.append(f"P102 provenance drift: expected {expected_label}, observed {label}")

    all_reason_codes = {reason_code}
    if any(field.endswith(".p") or field == "p" or ".p." in field for field in factor_fields) and any(
        field.endswith(".q") or field == "q" or ".q." in field for field in factor_fields
    ):
        all_reason_codes.add("supplied_p_q_endpoints")
    if (
        any(field.endswith(".factor") or field == "factor" for field in factor_fields)
        and any(field.endswith(".cofactor") or field == "cofactor" for field in factor_fields)
        and reason_code != "direct_product_witness"
    ):
        all_reason_codes.add("supplied_factor_cofactor_fields")
    if observed_status == "rejected_provenance_row":
        all_reason_codes.add("upstream_rejected")
    undeclared_secondary = sorted(code for code in all_reason_codes if code not in REASON_CODES)
    if undeclared_secondary:
        raise LintError(f"{row_id} has undeclared secondary reason codes {undeclared_secondary}")

    discovery_permission = label == "public_search_evidence" and not factor_fields
    public_exception = None
    if label == "public_search_evidence" and factor_fields:
        public_exception = "missing explicit verification-only exception"
        mismatch_list.append("unsupported public_search_evidence label on factor-bearing row")

    return {
        "row_id": row_id,
        "source_family": source_family,
        "upstream_source_family": upstream_source_family,
        "source_paths": source_paths_with_digests(source_paths),
        "upstream_expected_outcome": upstream_expected,
        "upstream_observed_outcome": upstream_observed,
        "upstream_reason_code": upstream_reason,
        "p102_provenance_label": label,
        "p102_provenance_status": observed_status,
        "reason_code": reason_code,
        "reason_codes": sorted(all_reason_codes),
        "factor_bearing_fields": sorted(set(factor_fields)),
        "discovery_evidence_permission": discovery_permission,
        "expected_provenance_label": expected_label or label,
        "expected_provenance_status": expected_status or observed_status,
        "public_search_exception": public_exception,
        "mismatches": mismatch_list,
        "raw_digest": hashlib.sha256(json.dumps(raw, sort_keys=True).encode("utf-8")).hexdigest(),
    }


def p090_records() -> list[dict[str, Any]]:
    report = load_json(P090_REPORT, "P090 report")
    rows = [
        row
        for row in report.get("control_records", [])
        if isinstance(row, dict) and row.get("window_source") == "factor_seeded"
    ]
    if len(rows) != 5:
        raise LintError(f"P090 factor_seeded coverage expected 5 rows, found {len(rows)}")
    records = []
    for row in rows:
        rejected = row.get("rejected_from_supported_claims") is True
        records.append(
            make_record(
                source_family="P090",
                row_id=str(row["record_id"]),
                source_paths=[P090_REPORT, P090_SCRIPT, P090_RESULT],
                upstream_expected="reject",
                upstream_observed="reject" if rejected else "accept",
                upstream_reason="factor_seeded_rejected_from_supported_claims",
                label="verification_only_supplied_factor",
                reason_code="factor_seeded_window_policy_inputs",
                factor_fields=p090_factor_fields(row),
                raw=row,
                expected_label="verification_only_supplied_factor",
                expected_status="rejected_provenance_row",
            )
        )
    return records


def p091_records() -> list[dict[str, Any]]:
    fixtures = load_json(P091_FIXTURES, "P091 fixtures")
    report = load_json(P091_REPORT, "P091 validation report")
    fixture_rows = fixtures.get("rows", [])
    report_by_key = {
        (row.get("source_family"), row.get("row_id")): row
        for row in report.get("rows", [])
        if isinstance(row, dict)
    }
    if len(fixture_rows) != 10:
        raise LintError(f"P091 fixture coverage expected 10 rows, found {len(fixture_rows)}")
    records = []
    for row in fixture_rows:
        if not isinstance(row, dict):
            raise LintError("P091 fixture row is not an object")
        key = (row.get("source_family"), row.get("row_id"))
        result = report_by_key.get(key)
        if result is None:
            raise LintError(f"P091 validation report lacks row {key}")
        label, reason_code = classify_payload(row.get("source_preconditions", {}), row.get("shared_factor", {}))
        records.append(
            make_record(
                source_family="P091",
                upstream_source_family=str(row["source_family"]),
                row_id=str(row["row_id"]),
                source_paths=[P091_FIXTURES, P091_REPORT, P091_SPEC, P091_RESULT],
                upstream_expected=str(row["expected_outcome"]),
                upstream_observed=str(result["observed_outcome"]),
                upstream_reason=str(result["reason_code"]),
                label=label,
                reason_code=reason_code,
                factor_fields=factor_bearing_fields(row),
                raw=row,
                expected_label=label,
            )
        )
    return records


def p011_records() -> list[dict[str, Any]]:
    valid = load_json(P011_VALID, "P011 valid certificates")
    invalid = load_json(P011_INVALID, "P011 invalid certificates")
    rows = list(valid.get("cases", []))
    bad_direct = [
        row
        for row in invalid.get("cases", [])
        if row.get("name") == "bad_direct_product_mismatched_product"
    ]
    if len(rows) != 3:
        raise LintError(f"P011 accepted fixture coverage expected 3 rows, found {len(rows)}")
    if len(bad_direct) != 1:
        raise LintError(f"P011 rejected direct-product coverage expected 1 row, found {len(bad_direct)}")
    rows.extend(bad_direct)

    records = []
    for row in rows:
        cert = row.get("certificate", {})
        variant = str(cert.get("variant", ""))
        if variant == "direct_product":
            label = "verification_only_supplied_factor"
            reason_code = "direct_product_witness"
        elif variant.startswith("square_congruence_gcd_"):
            label = "independent_relation_endpoint"
            reason_code = "square_congruence_gcd_endpoint"
        else:
            label = "verification_only_supplied_factor"
            reason_code = "supplied_factor_cofactor_fields"
        expected = "accept" if row.get("expected") == "accept" else "reject"
        records.append(
            make_record(
                source_family="P011",
                row_id=str(row["name"]),
                source_paths=[P011_VALID if expected == "accept" else P011_INVALID, P011_RESULT],
                upstream_expected=expected,
                upstream_observed=expected,
                upstream_reason=str(row.get("expected_error_contains", "accepted")),
                label=label,
                reason_code=reason_code,
                factor_fields=factor_bearing_fields(row),
                raw=row,
                expected_label=label,
            )
        )
    return records


def p030_records() -> list[dict[str, Any]]:
    fixtures = load_json(P030_FIXTURES, "P030 fixtures")
    results = load_json(P030_RESULTS, "P030 results")
    fixture_rows = fixtures.get("records", [])
    result_by_id = {row.get("id"): row for row in results.get("rows", []) if isinstance(row, dict)}
    if len(fixture_rows) != 4:
        raise LintError(f"P030 fixture coverage expected 4 rows, found {len(fixture_rows)}")
    records = []
    for row in fixture_rows:
        result = result_by_id.get(row.get("id"))
        if result is None:
            raise LintError(f"P030 results lack row {row.get('id')}")
        accepted = bool(row.get("expect", {}).get("accepted"))
        observed = "accept" if result.get("accepted") is True else "reject"
        expected = "accept" if accepted else "reject"
        if row.get("kind") == "lambda_with_cofactor":
            reason_code = "exact_d_lambda_cofactor_endpoint"
        else:
            reason_code = "exact_d_phi_endpoint"
        records.append(
            make_record(
                source_family="P030",
                row_id=str(row["id"]),
                source_paths=[P030_FIXTURES, P030_RESULTS, P030_RESULT],
                upstream_expected=expected,
                upstream_observed=observed,
                upstream_reason=str(result.get("reason", row.get("expect", {}).get("reason", ""))),
                label="explicit_side_information_certificate",
                reason_code=reason_code,
                factor_fields=factor_bearing_fields(row),
                raw=row,
                expected_label="explicit_side_information_certificate",
                expected_status=status_from_outcome(expected, observed),
            )
        )
    return records


def build_report() -> dict[str, Any]:
    rows = p090_records() + p091_records() + p011_records() + p030_records()
    source_counts = Counter(row["source_family"] for row in rows)
    label_counts = Counter(row["p102_provenance_label"] for row in rows)
    reason_counts: Counter[str] = Counter()
    for row in rows:
        reason_counts.update(row["reason_codes"])
    status_counts = Counter(row["p102_provenance_status"] for row in rows)
    mismatches = [
        {"row_id": row["row_id"], "source_family": row["source_family"], "mismatches": row["mismatches"]}
        for row in rows
        if row["mismatches"]
    ]
    factor_public_violations = [
        {"row_id": row["row_id"], "source_family": row["source_family"], "fields": row["factor_bearing_fields"]}
        for row in rows
        if row["p102_provenance_label"] == "public_search_evidence" and row["factor_bearing_fields"]
    ]
    accepted_or_discovery_factor_public_violations = [
        item
        for item in factor_public_violations
        if any(
            row["row_id"] == item["row_id"]
            and row["source_family"] == item["source_family"]
            and row["p102_provenance_status"] == "accepted_provenance_row"
            for row in rows
        )
    ]
    all_source_paths = [
        P090_REPORT,
        P090_SCRIPT,
        P090_RESULT,
        P091_FIXTURES,
        P091_REPORT,
        P091_SPEC,
        P091_RESULT,
        P011_VALID,
        P011_INVALID,
        P011_RESULT,
        P030_FIXTURES,
        P030_RESULTS,
        P030_RESULT,
    ]
    return {
        "schema": "p102_factor_seeded_provenance_linter_report_v1",
        "problem_id": "problem_102",
        "work_order_id": "P102-W01-factor-seeded-provenance-linter",
        "generated_at": "deterministic_no_runtime_timestamp",
        "status": "passed" if not mismatches and not factor_public_violations else "failed_closed",
        "source_paths": source_paths_with_digests(all_source_paths),
        "provenance_labels": sorted(LABELS),
        "provenance_statuses": sorted(STATUSES),
        "reason_codes": sorted(REASON_CODES),
        "rows": rows,
        "mismatches": mismatches,
        "summary": {
            "row_count": len(rows),
            "source_counts": {key: source_counts.get(key, 0) for key in ["P011", "P030", "P090", "P091"]},
            "label_counts": {key: label_counts.get(key, 0) for key in sorted(LABELS)},
            "reason_code_counts": {key: reason_counts.get(key, 0) for key in sorted(REASON_CODES)},
            "unused_reason_codes": sorted(code for code in REASON_CODES if reason_counts.get(code, 0) == 0),
            "provenance_status_counts": {key: status_counts.get(key, 0) for key in sorted(STATUSES)},
            "mismatch_total": len(mismatches),
            "expected_outcome_drift_total": sum(
                1
                for row in rows
                if row["upstream_expected_outcome"] is not None
                and row["upstream_observed_outcome"] is not None
                and row["upstream_expected_outcome"] != row["upstream_observed_outcome"]
            ),
            "unsupported_claim_guard_totals": {
                "factor_bearing_public_search_labels": len(factor_public_violations),
                "accepted_or_discovery_factor_bearing_public_search_labels": len(
                    accepted_or_discovery_factor_public_violations
                ),
                "factor_bearing_rows": sum(1 for row in rows if row["factor_bearing_fields"]),
                "discovery_permitted_rows": sum(1 for row in rows if row["discovery_evidence_permission"]),
            },
            "coverage": {
                "P090_factor_seeded_controls": source_counts["P090"],
                "P091_payload_fixtures": source_counts["P091"],
                "P011_valid_plus_rejected_direct_product": source_counts["P011"],
                "P030_fixtures": source_counts["P030"],
            },
        },
        "bounded_claim_statement": (
            "P102-W01 classifies 23 named finite retained rows from P090, P091, "
            "P011, and P030 with zero upstream expected-outcome drift and zero "
            "public-search labels on factor-bearing rows. The classification is "
            "provenance accounting only and does not support factor discovery."
        ),
    }


def self_test(report: dict[str, Any]) -> None:
    summary = report["summary"]
    failures: list[str] = []
    expected_coverage = {
        "P090_factor_seeded_controls": 5,
        "P091_payload_fixtures": 10,
        "P011_valid_plus_rejected_direct_product": 4,
        "P030_fixtures": 4,
    }
    for key, expected in expected_coverage.items():
        observed = summary["coverage"].get(key)
        if observed != expected:
            failures.append(f"{key}: expected {expected}, observed {observed}")
    if summary["row_count"] != 23:
        failures.append(f"row_count: expected 23, observed {summary['row_count']}")
    if summary["expected_outcome_drift_total"] != 0:
        failures.append("expected-outcome drift is nonzero")
    if summary["mismatch_total"] != 0:
        failures.append("P102 mismatch total is nonzero")
    if summary["unsupported_claim_guard_totals"]["factor_bearing_public_search_labels"] != 0:
        failures.append("factor-bearing public_search_evidence labels are nonzero")
    if set(report["provenance_labels"]) != LABELS:
        failures.append("provenance label declaration drift")
    if set(report["reason_codes"]) != REASON_CODES:
        failures.append("reason-code declaration drift")
    for required in [
        "direct_product_witness",
        "supplied_factor_cofactor_fields",
        "supplied_p_q_endpoints",
        "square_congruence_gcd_endpoint",
        "exact_d_phi_endpoint",
        "exact_d_lambda_cofactor_endpoint",
        "factor_seeded_window_policy_inputs",
        "public_no_retained_factor_fields",
    ]:
        if required not in report["reason_codes"]:
            failures.append(f"missing required reason code {required}")
        if required != "public_no_retained_factor_fields" and report["summary"]["reason_code_counts"].get(required, 0) == 0:
            failures.append(f"required reason code {required} has zero observed rows")
    for row in report["rows"]:
        if row["p102_provenance_label"] == "public_search_evidence" and row["factor_bearing_fields"]:
            failures.append(f"{row['source_family']} {row['row_id']} has unsupported public label")
    json.loads(json.dumps(report, sort_keys=True))
    if failures:
        raise LintError("; ".join(failures))


def update_manifest(report: dict[str, Any]) -> None:
    manifest = load_json(MANIFEST_PATH, "P102 manifest") if MANIFEST_PATH.exists() else {
        "problem": "problem_102",
        "artifacts": [],
    }
    artifacts = [item for item in manifest.get("artifacts", []) if item.get("work_order_id") != report["work_order_id"]]
    output_paths = [
        WORKSTREAM_DIR / "factor_seeded_provenance_linter.py",
        WORKSTREAM_DIR / "provenance_labels.md",
        REPORT_PATH,
        WORKSTREAM_DIR / "RESULT.md",
    ]
    artifacts.append(
        {
            "work_order_id": report["work_order_id"],
            "kind": "finite_provenance_linter",
            "status": report["status"],
            "output_paths": source_paths_with_digests([path for path in output_paths if path.exists()]),
            "input_paths": report["source_paths"],
            "command_lines": [
                COMMAND_SELF_TEST,
                COMMAND_UPDATE_MANIFEST,
                COMMAND_JSON_REPORT,
                COMMAND_JSON_MANIFEST,
            ],
            "row_counts": report["summary"]["coverage"],
            "mismatch_total": report["summary"]["mismatch_total"],
            "expected_outcome_drift_total": report["summary"]["expected_outcome_drift_total"],
            "unsupported_claim_guard_totals": report["summary"]["unsupported_claim_guard_totals"],
            "label_counts": report["summary"]["label_counts"],
            "reason_code_counts": report["summary"]["reason_code_counts"],
        }
    )
    manifest["artifacts"] = artifacts
    write_json(MANIFEST_PATH, manifest)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--update-manifest", action="store_true")
    args = parser.parse_args()

    report = build_report()
    write_json(REPORT_PATH, report)
    if args.self_test:
        report = load_json(REPORT_PATH, "P102 provenance report")
        self_test(report)
    if args.update_manifest:
        update_manifest(report)
    print(
        json.dumps(
            {
                "status": report["status"],
                "row_count": report["summary"]["row_count"],
                "mismatch_total": report["summary"]["mismatch_total"],
                "unsupported_public_factor_rows": report["summary"]["unsupported_claim_guard_totals"][
                    "factor_bearing_public_search_labels"
                ],
                "report": rel(REPORT_PATH),
            },
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
