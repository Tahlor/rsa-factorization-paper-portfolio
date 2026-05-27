#!/usr/bin/env python3
"""Paper-level smoke checks for certificate_multiplier_controls.

The script intentionally checks only the counts promoted in paper.tex and
source_audit.md.  Full verification remains in the original workstream commands.
"""

from __future__ import annotations

import json
import os
import pathlib
import sys


PAPER_DIR = pathlib.Path(__file__).resolve().parents[1]
PORTFOLIO_ROOT = PAPER_DIR.parents[1]
ORIGINAL_ROOT = pathlib.Path(
    os.environ.get("ORIGINAL_ROOT", "/home/ubuntu/Projects/prime_factorization")
)
RSA_ROOT = ORIGINAL_ROOT / "rsa_factorization"


def load_json(path: pathlib.Path):
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def expect(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def check_resources() -> None:
    manifest = load_json(PAPER_DIR / "resources" / "manifest.json")
    counts = manifest["counts"]
    expected = {
        "node_count": 97,
        "selected_record_count": 28,
        "preserved_result_count": 6,
        "negative_result_count": 12,
        "archive_reference_count": 79,
        "active_node_count": 0,
    }
    for key, value in expected.items():
        expect(counts.get(key) == value, f"manifest count {key} != {value}")
    expect(
        manifest["families"] == ["multiplier_factor_certificate"],
        "unexpected family list",
    )


def check_copied_proofs() -> None:
    expected = [
        "P028_kN_transfer_certificate.lean",
        "P132_PublicDiscoveryPermissionGate.lean",
        "P272_SourceUnionGuard.lean",
        "P360_SourceUnionSurface.lean",
        "P738_DeniedPayloadSplice.lean",
    ]
    for name in expected:
        path = PAPER_DIR / "proofs" / name
        expect(path.exists(), f"missing copied proof {name}")
        expect(path.stat().st_size > 0, f"empty copied proof {name}")


def check_original_reports() -> None:
    p033 = load_json(
        RSA_ROOT
        / "problem_33_multiplier_certificate_source_gate"
        / "workstreams"
        / "P033-W01-source-precondition-gate"
        / "lean_preconditions.json"
    )
    expect(len(p033["rows"]) == 5, "P033 emitted precondition count changed")

    p132 = load_json(
        RSA_ROOT
        / "problem_132_factor_certificate_public_discovery_permission_lean_gate"
        / "workstreams"
        / "P132-W01-public-discovery-permission-lean-gate"
        / "public_discovery_permission_report.json"
    )
    expect(p132["summary"]["public_discovery_permission_total"] == 2, "P132 public count changed")
    expect(p132["summary"]["mismatch_total"] == 0, "P132 mismatch total changed")

    p216 = load_json(
        RSA_ROOT
        / "problem_216_factor_certificate_public_private_control_mutation_suite"
        / "workstreams"
        / "P216-W01-factor-certificate-control-mutation-suite"
        / "mutation_suite_report.json"
    )
    expect(p216["mutation_count"] == 42, "P216 mutation count changed")
    expect(all(value == 0 for value in p216["guard_totals"].values()), "P216 guard total nonzero")

    p272 = load_json(
        RSA_ROOT
        / "problem_272_factor_certificate_source_union_lean_guard"
        / "workstreams"
        / "P272-W01-factor-certificate-source-union-lean-guard"
        / "p272_source_union_guard_report.json"
    )
    expect(p272["row_counts"]["mapping_records"] == 47, "P272 mapping count changed")
    expect(p272["guard_verdict_counts"] == {"allowed": 4, "denied": 43}, "P272 verdict counts changed")
    expect(all(value == 0 for value in p272["guard_counters"].values()), "P272 guard counter nonzero")

    p360 = load_json(
        RSA_ROOT
        / "problem_360_factor_certificate_public_private_source_union_lean_surface"
        / "workstreams"
        / "P360-W01-lean-source-union-surface"
        / "p360_source_union_surface_report.json"
    )
    expect(p360["row_counts"]["unique_mutation_ids"] == 42, "P360 unique mutation count changed")
    expect(p360["p314_counts"] == {"allowed": 3, "denied": 39}, "P360 P314 counts changed")
    expect(p360["failures"] == [], "P360 failures present")

    p254 = load_json(
        RSA_ROOT
        / "problem_254_multiplier_payload_source_independent_verifier"
        / "workstreams"
        / "P254-W01-p219-p241-independent-verifier"
        / "p254_p219_p241_independent_verification_report.json"
    )
    expect(p254["p219"]["json_rows"] == 160, "P254 P219 JSON row count changed")
    expect(p254["p219"]["csv_rows"] == 160, "P254 P219 CSV row count changed")
    expect(p254["status"] == "passed", "P254 status changed")

    p738 = load_json(
        RSA_ROOT
        / "problem_738_p679_denied_payload_splice_nonpromotion_falsifier"
        / "workstreams"
        / "P738-W01-p679-denied-payload-splice-nonpromotion-falsifier"
        / "report.json"
    )
    counters = p738["counters"]
    expect(counters["generated_denied_payload_splice_mutations"] == 19200, "P738 mutation count changed")
    expect(counters["payload_splice_admission_count"] == 0, "P738 splice admission count changed")
    expect(counters["p011_validator_acceptance_after_payload_splice_count"] == 0, "P738 validator count changed")


def main() -> int:
    try:
        expect(PORTFOLIO_ROOT.name == "rsa-factorization-paper-portfolio", "unexpected repo root")
        check_resources()
        check_copied_proofs()
        check_original_reports()
    except Exception as exc:  # noqa: BLE001 - simple command-line smoke test
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    print("PASS: certificate_multiplier_controls paper claims match local resource and report counts")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
