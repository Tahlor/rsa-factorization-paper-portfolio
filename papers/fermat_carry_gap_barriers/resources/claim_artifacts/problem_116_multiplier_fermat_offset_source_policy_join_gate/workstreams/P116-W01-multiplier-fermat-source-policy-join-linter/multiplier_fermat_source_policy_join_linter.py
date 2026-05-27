#!/usr/bin/env python3
"""P116 source-policy join linter for multiplier/Fermat accounting."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
PROBLEM_DIR = ROOT / "problem_116_multiplier_fermat_offset_source_policy_join_gate"
WORKSTREAM = PROBLEM_DIR / "workstreams" / "P116-W01-multiplier-fermat-source-policy-join-linter"
SCRIPT_PATH = WORKSTREAM / "multiplier_fermat_source_policy_join_linter.py"
REPORT_PATH = WORKSTREAM / "multiplier_fermat_source_policy_join_report.json"
MATRIX_PATH = WORKSTREAM / "multiplier_fermat_source_policy_matrix.csv"
RESULT_PATH = WORKSTREAM / "RESULT.md"
MANIFEST_PATH = PROBLEM_DIR / "artifacts" / "manifest.json"

P105_REPORT = ROOT / (
    "problem_105_multiplier_certificate_payload_completeness_gate/workstreams/"
    "P105-W01-multiplier-payload-completeness-linter/multiplier_payload_completeness_report.json"
)
P105_RESULT = ROOT / (
    "problem_105_multiplier_certificate_payload_completeness_gate/workstreams/"
    "P105-W01-multiplier-payload-completeness-linter/RESULT.md"
)
P111_REPORT = ROOT / (
    "problem_111_fermat_window_rounding_endpoint_policy_gate/workstreams/"
    "P111-W01-rounding-endpoint-policy-linter/rounding_endpoint_linter_report.json"
)
P111_VARIANTS = ROOT / (
    "problem_111_fermat_window_rounding_endpoint_policy_gate/workstreams/"
    "P111-W01-rounding-endpoint-policy-linter/rounding_endpoint_variant_specs.json"
)
P111_RESULT = ROOT / (
    "problem_111_fermat_window_rounding_endpoint_policy_gate/workstreams/"
    "P111-W01-rounding-endpoint-policy-linter/RESULT.md"
)

BACKGROUND_NOTES = {
    "p087_status": ROOT / "problem_87_multiplier_certificate_offset_normal_form_gate/STATUS.md",
    "p087_result": ROOT
    / "problem_87_multiplier_certificate_offset_normal_form_gate/workstreams/"
    "P087-W01-certificate-offset-normal-form-gate/RESULT.md",
    "p092_status": ROOT / "problem_92_public_fermat_window_policy_normal_form_gate/STATUS.md",
    "p092_result": ROOT
    / "problem_92_public_fermat_window_policy_normal_form_gate/workstreams/"
    "P092-W01-policy-normal-form-gate/RESULT.md",
    "p090_status": ROOT / "problem_90_close_prime_public_window_source_gate/STATUS.md",
    "p090_result": ROOT
    / "problem_90_close_prime_public_window_source_gate/workstreams/"
    "P090-W01-public-window-source-classifier/RESULT.md",
}

INPUTS = {
    "p105_report": P105_REPORT,
    "p105_result": P105_RESULT,
    "p111_report": P111_REPORT,
    "p111_variant_specs": P111_VARIANTS,
    "p111_result": P111_RESULT,
    **BACKGROUND_NOTES,
}

COMMAND_SELF_TEST = (
    "python3 problem_116_multiplier_fermat_offset_source_policy_join_gate/workstreams/"
    "P116-W01-multiplier-fermat-source-policy-join-linter/"
    "multiplier_fermat_source_policy_join_linter.py --self-test"
)
COMMAND_WRITE_JSON = COMMAND_SELF_TEST.replace(" --self-test", " --write-json")
COMMAND_UPDATE_MANIFEST = COMMAND_WRITE_JSON + " --update-manifest"
COMMAND_JSON_REPORT = (
    "python3 -m json.tool problem_116_multiplier_fermat_offset_source_policy_join_gate/workstreams/"
    "P116-W01-multiplier-fermat-source-policy-join-linter/"
    "multiplier_fermat_source_policy_join_report.json >/dev/null"
)
COMMAND_JSON_MANIFEST = (
    "python3 -m json.tool problem_116_multiplier_fermat_offset_source_policy_join_gate/"
    "artifacts/manifest.json >/dev/null"
)

EXPECTED_P105_ROW_COUNTS = {
    "p033_fixture_rows_checked": 12,
    "p033_emitted_rows_checked": 5,
    "p034_p069_joined_rows_aggregate_checked": 240,
    "selected_square_found_rows_checked": 51,
}
EXPECTED_P105_VERDICT_ROWS = {
    "reject_source_or_transfer_gate": 7,
    "accept_transfer_only_non_fermat": 5,
    "accept_offset_fixture_from_p034_p069": 51,
    "reject_no_same_parity_no_square_kN_2_mod_4": 70,
    "non_normal_form_scan_cap_exhausted_minimum_offset_recorded": 119,
}
EXPECTED_P111_COUNTS = {
    "p092_policy_spec_count": 45,
    "generated_variant_count": 405,
    "endpoint_source_mismatch_count": 0,
    "public_strict_reduction_count": 0,
    "supplied_strict_reduction_count": 36,
    "factor_seeded_rejection_count": 90,
}
EXPECTED_ENDPOINT_LABEL_COUNTS = {
    "factor_seeded": 90,
    "inclusive_fermat_equivalent": 135,
    "public_predeclared": 90,
    "supplied_gap_window": 90,
}

EXPLICIT_MULTIPLIER_CLASSES = set(EXPECTED_P105_VERDICT_ROWS)
EXPLICIT_ENDPOINT_LABELS = set(EXPECTED_ENDPOINT_LABEL_COUNTS)
JOINED_VERDICTS = {
    "exact_offset_fixture",
    "transfer_only_not_fermat_endpoint",
    "parity_obstruction",
    "scan_cap_exhausted",
    "supplied_window_endpoint",
    "factor_seeded_endpoint",
    "public_inclusive_baseline",
    "unsupported_public_strict_reduction",
    "row_level_join_not_available",
}


class LinterError(RuntimeError):
    """Raised when a fail-closed guard blocks the source-policy join."""


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_json(path: Path, label: str) -> Any:
    if not path.is_file():
        raise LinterError(f"missing {label}: {rel(path)}")
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise LinterError(f"invalid JSON in {label}: {rel(path)}: {exc}") from exc


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def input_descriptor(key: str, path: Path) -> dict[str, str]:
    if not path.is_file():
        raise LinterError(f"missing source input {key}: {rel(path)}")
    return {"key": key, "path": rel(path), "sha256": sha256_file(path)}


def validate_p105(report: dict[str, Any]) -> dict[str, Any]:
    if report.get("problem_id") != "problem_105":
        raise LinterError("P105 report problem_id is not problem_105")
    if report.get("zero_expected_outcome_drift") is not True:
        raise LinterError("P105 report does not assert zero expected-outcome drift")
    drift_counts = report.get("expected_outcome_drift_counts")
    if not isinstance(drift_counts, dict):
        raise LinterError("P105 report lacks expected_outcome_drift_counts")
    nonzero_drift = {key: value for key, value in drift_counts.items() if value != 0}
    if nonzero_drift:
        raise LinterError(f"P105 expected-outcome drift counts are nonzero: {nonzero_drift}")

    row_counts = report.get("row_counts")
    if not isinstance(row_counts, dict):
        raise LinterError("P105 report lacks row_counts")
    for key, expected in EXPECTED_P105_ROW_COUNTS.items():
        if row_counts.get(key) != expected:
            raise LinterError(f"P105 row count {key} expected {expected}, found {row_counts.get(key)!r}")

    aggregate_checks = report.get("p087_aggregate_count_checks")
    if not isinstance(aggregate_checks, list):
        raise LinterError("P105 report lacks P087 aggregate count checks")
    aggregate_by_name = {check.get("name"): check for check in aggregate_checks}
    expected_aggregate = {
        "p033_fixture_rows": 12,
        "p033_emitted_precondition_rows": 5,
        "p034_p069_joined_rows": 240,
        "selected_square_found_rows": 51,
        **{f"verdict_count:{key}": value for key, value in EXPECTED_P105_VERDICT_ROWS.items()},
    }
    for key, expected in expected_aggregate.items():
        check = aggregate_by_name.get(key)
        if not check or check.get("observed") != expected or check.get("drift") is not False:
            raise LinterError(f"P105 aggregate check {key} did not pass with expected {expected}")

    verdict_rows = report.get("p087_verdict_counts", {}).get("combined")
    if not isinstance(verdict_rows, dict):
        raise LinterError("P105 report lacks combined P087 verdict counts")
    for key, expected in EXPECTED_P105_VERDICT_ROWS.items():
        if verdict_rows.get(key) != expected:
            raise LinterError(f"P105 verdict {key} expected {expected}, found {verdict_rows.get(key)!r}")

    checked_classes = report.get("checked_verdict_classes")
    if not isinstance(checked_classes, dict):
        raise LinterError("P105 report lacks checked_verdict_classes")
    unknown = set(checked_classes) - EXPLICIT_MULTIPLIER_CLASSES
    if unknown:
        raise LinterError(f"P105 report contains unknown multiplier verdict classes: {sorted(unknown)}")

    guard = report.get("transfer_only_exact_label_guard", {})
    if guard.get("violation_count") != 0:
        raise LinterError("P105 transfer-only exact-label guard has violations")

    return {
        "row_counts": row_counts,
        "verdict_row_counts": {key: verdict_rows[key] for key in EXPECTED_P105_VERDICT_ROWS},
        "retained_example_counts": {key: int(checked_classes.get(key, 0)) for key in EXPECTED_P105_VERDICT_ROWS},
        "expected_outcome_drift_counts": drift_counts,
        "aggregate_only_note": report.get("aggregate_only_note"),
        "source_paths": report.get("source_paths", {}),
        "source_digests": report.get("source_digests", {}),
    }


def validate_p111(report: dict[str, Any], variants_doc: dict[str, Any]) -> dict[str, Any]:
    if report.get("problem_id") != "problem_111":
        raise LinterError("P111 report problem_id is not problem_111")
    if report.get("status") != "passed":
        raise LinterError("P111 report status is not passed")
    counts = report.get("counts")
    if not isinstance(counts, dict):
        raise LinterError("P111 report lacks counts")
    for key, expected in EXPECTED_P111_COUNTS.items():
        if counts.get(key) != expected:
            raise LinterError(f"P111 count {key} expected {expected}, found {counts.get(key)!r}")
    label_counts = counts.get("label_counts")
    if label_counts != EXPECTED_ENDPOINT_LABEL_COUNTS:
        raise LinterError(f"P111 endpoint label counts drifted: {label_counts!r}")
    if report.get("endpoint_source_mismatches") not in ([], None):
        raise LinterError("P111 endpoint_source_mismatches is nonempty")
    if report.get("fail_closed_reasons") not in ([], None):
        raise LinterError("P111 fail_closed_reasons is nonempty")

    variants = variants_doc.get("variants")
    if not isinstance(variants, list) or len(variants) != 405:
        raise LinterError("P111 variant specs do not contain exactly 405 variants")

    source_counts: Counter[str] = Counter()
    strict_counts: Counter[str] = Counter()
    supported_counts: Counter[str] = Counter()
    rejection_counts: Counter[str] = Counter()
    public_strict_variants: list[str] = []
    supplied_or_factor_public_claims: list[str] = []
    unknown_labels: set[str] = set()
    for variant in variants:
        label = variant.get("source_class")
        if label not in EXPLICIT_ENDPOINT_LABELS:
            unknown_labels.add(str(label))
            continue
        source_counts[label] += 1
        if variant.get("strict_reduction_flag") is True:
            strict_counts[label] += 1
            if label == "public_predeclared":
                public_strict_variants.append(str(variant.get("variant_id")))
        if variant.get("supported_public_claim") is True:
            supported_counts[label] += 1
            if label in {"supplied_gap_window", "factor_seeded"}:
                supplied_or_factor_public_claims.append(str(variant.get("variant_id")))
        if label == "factor_seeded":
            rejection_counts[label] += 1
    if unknown_labels:
        raise LinterError(f"P111 variant specs contain unknown endpoint source labels: {sorted(unknown_labels)}")
    if dict(source_counts) != EXPECTED_ENDPOINT_LABEL_COUNTS:
        raise LinterError(f"P111 variant source-label counts drifted: {dict(source_counts)!r}")
    if public_strict_variants:
        raise LinterError(f"P111 public_predeclared variants have strict reductions: {public_strict_variants[:3]}")
    if supplied_or_factor_public_claims:
        raise LinterError(
            "P111 supplied-window/factor-seeded variants are marked supported public claims: "
            f"{supplied_or_factor_public_claims[:3]}"
        )
    if strict_counts.get("supplied_gap_window", 0) != 36:
        raise LinterError("P111 supplied-window strict-reduction variant count is not 36")
    if rejection_counts.get("factor_seeded", 0) != 90:
        raise LinterError("P111 factor-seeded rejection coverage is not 90 variants")

    return {
        "counts": counts,
        "endpoint_label_counts": dict(source_counts),
        "strict_reduction_counts_by_endpoint_label": {label: strict_counts.get(label, 0) for label in EXPECTED_ENDPOINT_LABEL_COUNTS},
        "supported_public_claim_counts_by_endpoint_label": {
            label: supported_counts.get(label, 0) for label in EXPECTED_ENDPOINT_LABEL_COUNTS
        },
        "factor_seeded_rejection_count": rejection_counts.get("factor_seeded", 0),
        "input_paths": report.get("input_paths", {}),
        "input_sha256": report.get("input_sha256", {}),
        "variant_spec_path": report.get("variant_spec_path"),
        "variant_spec_sha256": report.get("variant_spec_sha256"),
    }


def joined_verdict(multiplier_class: str, endpoint_label: str) -> str:
    if endpoint_label == "factor_seeded":
        return "factor_seeded_endpoint"
    if endpoint_label == "supplied_gap_window":
        return "supplied_window_endpoint"
    if multiplier_class == "accept_offset_fixture_from_p034_p069":
        if endpoint_label == "public_predeclared":
            return "public_inclusive_baseline"
        return "exact_offset_fixture"
    if multiplier_class == "accept_transfer_only_non_fermat":
        return "transfer_only_not_fermat_endpoint"
    if multiplier_class == "reject_no_same_parity_no_square_kN_2_mod_4":
        return "parity_obstruction"
    if multiplier_class == "non_normal_form_scan_cap_exhausted_minimum_offset_recorded":
        return "scan_cap_exhausted"
    return "row_level_join_not_available"


def explanation_for(multiplier_class: str, endpoint_label: str, verdict: str) -> str:
    if verdict == "factor_seeded_endpoint":
        return "Endpoint policy is factor-seeded and rejected from supported public claims."
    if verdict == "supplied_window_endpoint":
        return "Endpoint policy uses supplied window/offset information; reductions are side-information accounting."
    if verdict == "public_inclusive_baseline":
        return "Exact multiplier-offset fixture is paired only with public-predeclared endpoint accounting and no public strict reduction."
    if verdict == "exact_offset_fixture":
        return "Exact multiplier-offset fixture is paired with inclusive Fermat-equivalent accounting, not a strict public speedup."
    if verdict == "transfer_only_not_fermat_endpoint":
        return "Multiplier row is square-congruence transfer evidence, not an exact Fermat endpoint row."
    if verdict == "parity_obstruction":
        return "Multiplier class is obstructed by the kN == 2 mod 4 no-same-parity/no-square condition."
    if verdict == "scan_cap_exhausted":
        return "Multiplier class records a minimum offset beyond the retained scan cap, not a scanned exact row."
    return "Multiplier source/gate rejection is kept fail-closed; no row-level join key is available."


def build_matrix(p105: dict[str, Any], p111: dict[str, Any], source_inputs: list[dict[str, str]]) -> list[dict[str, Any]]:
    source_paths = [item["path"] for item in source_inputs if item["key"] in {"p105_report", "p105_result", "p111_report", "p111_variant_specs", "p111_result"}]
    source_digests = {item["key"]: item["sha256"] for item in source_inputs}
    rows: list[dict[str, Any]] = []
    for multiplier_class in EXPECTED_P105_VERDICT_ROWS:
        for endpoint_label in EXPECTED_ENDPOINT_LABEL_COUNTS:
            verdict = joined_verdict(multiplier_class, endpoint_label)
            public_accounting_eligible = (
                multiplier_class == "accept_offset_fixture_from_p034_p069"
                and endpoint_label in {"public_predeclared", "inclusive_fermat_equivalent"}
            )
            row = {
                "multiplier_source_class": multiplier_class,
                "multiplier_row_count": p105["verdict_row_counts"][multiplier_class],
                "multiplier_retained_example_count": p105["retained_example_counts"][multiplier_class],
                "endpoint_source_label": endpoint_label,
                "endpoint_variant_count": p111["endpoint_label_counts"][endpoint_label],
                "endpoint_strict_reduction_count": p111["strict_reduction_counts_by_endpoint_label"][endpoint_label],
                "endpoint_supported_public_claim_count": p111["supported_public_claim_counts_by_endpoint_label"][endpoint_label],
                "public_accounting_eligible": public_accounting_eligible,
                "public_strict_reduction_allowed": False,
                "supplied_window_rejection": endpoint_label == "supplied_gap_window",
                "factor_seeded_rejection": endpoint_label == "factor_seeded",
                "joined_verdict": verdict,
                "blocker_note": "row_level_join_not_available",
                "source_paths": source_paths,
                "source_digests": source_digests,
                "inherited_drift_checks": {
                    "p105_zero_expected_outcome_drift": True,
                    "p111_endpoint_source_mismatch_count": 0,
                    "p111_public_strict_reduction_count": 0,
                },
                "explanation": explanation_for(multiplier_class, endpoint_label, verdict),
            }
            rows.append(row)
    return rows


def guard_violations(matrix: list[dict[str, Any]]) -> list[dict[str, Any]]:
    violations = []
    for row in matrix:
        promoted = row["public_strict_reduction_allowed"] is True
        transfer = row["multiplier_source_class"] == "accept_transfer_only_non_fermat"
        supplied = row["endpoint_source_label"] == "supplied_gap_window"
        factor = row["endpoint_source_label"] == "factor_seeded"
        if promoted and (transfer or supplied or factor):
            violations.append(
                {
                    "multiplier_source_class": row["multiplier_source_class"],
                    "endpoint_source_label": row["endpoint_source_label"],
                    "violation": "guarded_source_class_promoted_to_public_strict_reduction",
                }
            )
    return violations


def aggregate_counts(matrix: list[dict[str, Any]], p105: dict[str, Any], p111: dict[str, Any]) -> dict[str, Any]:
    return {
        "joined_verdict_matrix_rows": dict(Counter(row["joined_verdict"] for row in matrix)),
        "joined_verdict_classes_declared": sorted(JOINED_VERDICTS),
        "joined_verdict_zero_counts": {
            verdict: 0
            for verdict in sorted(JOINED_VERDICTS - set(Counter(row["joined_verdict"] for row in matrix)))
        },
        "multiplier_verdict_row_counts": p105["verdict_row_counts"],
        "multiplier_matrix_rows_by_verdict": dict(Counter(row["multiplier_source_class"] for row in matrix)),
        "endpoint_source_variant_counts": p111["endpoint_label_counts"],
        "endpoint_matrix_rows_by_source_label": dict(Counter(row["endpoint_source_label"] for row in matrix)),
        "public_accounting_eligible_matrix_rows": dict(Counter(str(row["public_accounting_eligible"]).lower() for row in matrix)),
        "public_strict_reduction_allowed_matrix_rows": dict(
            Counter(str(row["public_strict_reduction_allowed"]).lower() for row in matrix)
        ),
        "supplied_window_rejection_matrix_rows": dict(Counter(str(row["supplied_window_rejection"]).lower() for row in matrix)),
        "factor_seeded_rejection_matrix_rows": dict(Counter(str(row["factor_seeded_rejection"]).lower() for row in matrix)),
        "blocker_note_matrix_rows": dict(Counter(row["blocker_note"] for row in matrix)),
    }


def build_report() -> dict[str, Any]:
    p105_report = load_json(P105_REPORT, "P105 multiplier report")
    p111_report = load_json(P111_REPORT, "P111 endpoint report")
    p111_variants = load_json(P111_VARIANTS, "P111 endpoint variant specs")
    source_inputs = [input_descriptor(key, path) for key, path in INPUTS.items()]

    p105 = validate_p105(p105_report)
    p111 = validate_p111(p111_report, p111_variants)
    matrix = build_matrix(p105, p111, source_inputs)
    violations = guard_violations(matrix)
    status = "failed" if violations else "passed"

    return {
        "schema": "p116_multiplier_fermat_source_policy_join_report_v1",
        "problem_id": "problem_116",
        "work_order_id": "P116-W01-multiplier-fermat-source-policy-join-linter",
        "status": status,
        "generated_at": "deterministic_no_runtime_timestamp",
        "input_paths": source_inputs,
        "commands": [COMMAND_SELF_TEST, COMMAND_WRITE_JSON, COMMAND_UPDATE_MANIFEST],
        "row_level_join_note": "row_level_join_not_available",
        "row_level_join_available": False,
        "source_class_join_rows": len(matrix),
        "p105_validation": p105,
        "p111_validation": p111,
        "matrix": matrix,
        "aggregate_counts": aggregate_counts(matrix, p105, p111),
        "fail_closed_guard": {
            "violation_count": len(violations),
            "violations": violations,
            "checked_rules": [
                "transfer-only multiplier classes are not public strict reductions",
                "supplied-window endpoint classes are not public strict reductions",
                "factor-seeded endpoint classes are not public strict reductions",
            ],
        },
        "claim_boundary": (
            "Finite source-class join over retained P105 multiplier payload classes and P111 endpoint-policy "
            "labels for toy RSA-style semiprimes only; no row-level join key, public strict Fermat reduction, "
            "new multiplier scan, endpoint benchmark, asymptotic speed-up, or practical RSA break is claimed."
        ),
    }


def write_matrix_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    fieldnames = [
        "multiplier_source_class",
        "multiplier_row_count",
        "multiplier_retained_example_count",
        "endpoint_source_label",
        "endpoint_variant_count",
        "endpoint_strict_reduction_count",
        "endpoint_supported_public_claim_count",
        "public_accounting_eligible",
        "public_strict_reduction_allowed",
        "supplied_window_rejection",
        "factor_seeded_rejection",
        "joined_verdict",
        "blocker_note",
        "explanation",
    ]
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow({key: row[key] for key in fieldnames})


def write_manifest(report: dict[str, Any]) -> None:
    manifest = load_json(MANIFEST_PATH, "P116 manifest") if MANIFEST_PATH.is_file() else {"problem": "problem_116", "artifacts": []}
    outputs = [SCRIPT_PATH, REPORT_PATH, MATRIX_PATH]
    if RESULT_PATH.is_file():
        outputs.append(RESULT_PATH)
    artifact = {
        "work_order_id": "P116-W01-multiplier-fermat-source-policy-join-linter",
        "status": report["status"],
        "paths": [{"path": rel(path), "sha256": sha256_file(path)} for path in outputs],
        "commands": [COMMAND_SELF_TEST, COMMAND_WRITE_JSON, COMMAND_UPDATE_MANIFEST, COMMAND_JSON_REPORT, COMMAND_JSON_MANIFEST],
        "source_paths": report["input_paths"],
        "parameters": {
            "join_level": "source_class_only",
            "row_level_join_available": False,
            "multiplier_classes": sorted(EXPLICIT_MULTIPLIER_CLASSES),
            "endpoint_labels": sorted(EXPLICIT_ENDPOINT_LABELS),
        },
        "counts": {
            "source_class_join_rows": report["source_class_join_rows"],
            "joined_verdict_matrix_rows": report["aggregate_counts"]["joined_verdict_matrix_rows"],
            "guard_violation_count": report["fail_closed_guard"]["violation_count"],
            "p105_row_counts": report["p105_validation"]["row_counts"],
            "p111_counts": report["p111_validation"]["counts"],
        },
    }
    artifacts = [item for item in manifest.get("artifacts", []) if item.get("work_order_id") != artifact["work_order_id"]]
    artifacts.append(artifact)
    manifest["artifacts"] = artifacts
    manifest["problem"] = "problem_116"
    manifest.setdefault("created_at", "2026-05-22T22:23:00Z")
    manifest["updated_at"] = "2026-05-22T22:25:46Z"
    write_json(MANIFEST_PATH, manifest)


def self_test(report: dict[str, Any]) -> None:
    if report["status"] != "passed":
        raise LinterError("report status is not passed")
    if report["source_class_join_rows"] != 20:
        raise LinterError("source-class join matrix must contain 20 rows")
    if report["row_level_join_available"] is not False:
        raise LinterError("row-level join availability must be false")
    if report["row_level_join_note"] != "row_level_join_not_available":
        raise LinterError("row-level join note is missing")
    if report["fail_closed_guard"]["violation_count"] != 0:
        raise LinterError("fail-closed guard has violations")
    joined = report["aggregate_counts"]["joined_verdict_matrix_rows"]
    for verdict in [
        "exact_offset_fixture",
        "transfer_only_not_fermat_endpoint",
        "parity_obstruction",
        "scan_cap_exhausted",
        "supplied_window_endpoint",
        "factor_seeded_endpoint",
        "public_inclusive_baseline",
        "row_level_join_not_available",
    ]:
        if joined.get(verdict, 0) <= 0:
            raise LinterError(f"joined verdict {verdict} was not emitted")
    if report["aggregate_counts"]["joined_verdict_zero_counts"].get("unsupported_public_strict_reduction") != 0:
        raise LinterError("unsupported_public_strict_reduction zero-count marker missing")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="run fail-closed checks without writing outputs")
    parser.add_argument("--write-json", action="store_true", help="write JSON report and CSV matrix")
    parser.add_argument("--update-manifest", action="store_true", help="update problem artifact manifest")
    args = parser.parse_args()

    report = build_report()
    self_test(report)
    if args.write_json or args.update_manifest:
        write_json(REPORT_PATH, report)
        write_matrix_csv(MATRIX_PATH, report["matrix"])
    if args.update_manifest:
        write_manifest(report)
    if args.self_test and not (args.write_json or args.update_manifest):
        print("P116 source-policy join linter self-test passed")
    elif args.write_json or args.update_manifest:
        print(f"wrote {rel(REPORT_PATH)} and {rel(MATRIX_PATH)}")
    else:
        parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
