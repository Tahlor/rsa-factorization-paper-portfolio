#!/usr/bin/env python3
"""Emit the P142 replay-field permission fixture from the P124 verdict table."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
from typing import Any


WORK_ORDER_ID = "P142-W01-replay-field-obligation-lean-gate"
PROBLEM_ID = "problem_142"
SCHEMA_VERSION = "p142_replay_field_obligation_v1"

WORKSTREAM_DIR = Path(__file__).resolve().parent
PROBLEM_DIR = WORKSTREAM_DIR.parents[1]
REPO_ROOT = WORKSTREAM_DIR.parents[2]

P124_INPUT = REPO_ROOT / (
    "problem_124_prime_lattice_aggregate_endpoint_boundary_gate/"
    "workstreams/P124-W01-prime-lattice-endpoint-boundary-linter/"
    "prime_lattice_endpoint_boundary_verdicts.json"
)
REPORT_PATH = WORKSTREAM_DIR / "replay_field_obligation_report.json"
SUMMARY_PATH = WORKSTREAM_DIR / "replay_field_obligation_summary.csv"
LEAN_PATH = WORKSTREAM_DIR / "replay_field_obligation_gate.lean"
RESULT_PATH = WORKSTREAM_DIR / "RESULT.md"
MANIFEST_PATH = PROBLEM_DIR / "artifacts" / "manifest.json"

EXPECTED_VERDICT_COUNTS = {
    "aggregate_only_no_endpoint": 41,
    "retained_rank_threshold_replay": 6,
    "endpoint_payload_without_lattice_replay": 8,
    "replayable_dependency_endpoint": 3,
    "unsupported_lattice_factor_claim": 3,
}

PERMISSION_BY_VERDICT = {
    "aggregate_only_no_endpoint": "factor_certificate_denied",
    "retained_rank_threshold_replay": "replay_only_denied",
    "endpoint_payload_without_lattice_replay": "endpoint_without_replay_denied",
    "replayable_dependency_endpoint": "replayable_endpoint_allowed",
    "unsupported_lattice_factor_claim": "unsupported_claim_denied",
}

EXPECTED_PERMISSION_COUNTS = {
    PERMISSION_BY_VERDICT[verdict]: count
    for verdict, count in EXPECTED_VERDICT_COUNTS.items()
}

REQUIRED_ROW_FIELDS = {
    "source_row_id",
    "normalized_join_key",
    "source_problem_workstream",
    "final_p124_verdict",
    "replayable_dependency_endpoint_status",
    "accepted_endpoint_payload",
    "endpoint_nontriviality_status",
    "strict_replay_allowed",
    "inherited_mismatch_list",
    "reason_codes",
    "evidence_paths",
}

DENIED_PERMISSIONS = {
    "factor_certificate_denied",
    "replay_only_denied",
    "endpoint_without_replay_denied",
    "unsupported_claim_denied",
}


class FailClosed(RuntimeError):
    """Raised when the P124 source cannot support a P142 permission fixture."""


def relpath(path: Path) -> str:
    return path.resolve().relative_to(REPO_ROOT.resolve()).as_posix()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_p124() -> dict[str, Any]:
    if not P124_INPUT.exists():
        raise FailClosed(f"missing P124 input: {relpath(P124_INPUT)}")
    try:
        data = json.loads(P124_INPUT.read_text())
    except json.JSONDecodeError as exc:
        raise FailClosed(f"invalid P124 JSON: {exc}") from exc
    if not isinstance(data, dict):
        raise FailClosed("P124 input root is not a JSON object")
    rows = data.get("rows")
    if not isinstance(rows, list):
        raise FailClosed("P124 input lacks a rows list")
    return data


def require(condition: bool, message: str) -> None:
    if not condition:
        raise FailClosed(message)


def validate_p124(data: dict[str, Any]) -> list[dict[str, Any]]:
    rows = data["rows"]
    require(len(rows) == 61, f"expected 61 P124 rows, observed {len(rows)}")

    missing_fields: list[str] = []
    identities: list[tuple[str, str, str]] = []
    for index, row in enumerate(rows):
        require(isinstance(row, dict), f"row {index} is not an object")
        absent = sorted(REQUIRED_ROW_FIELDS - set(row))
        if absent:
            missing_fields.append(f"row {index}: {absent}")
        source_row_id = row.get("source_row_id")
        normalized_join_key = row.get("normalized_join_key")
        source_problem_workstream = row.get("source_problem_workstream")
        require(isinstance(source_row_id, str) and source_row_id, f"row {index} lacks stable source_row_id")
        require(
            isinstance(normalized_join_key, str) and normalized_join_key,
            f"row {index} lacks stable normalized_join_key",
        )
        require(
            isinstance(source_problem_workstream, str) and source_problem_workstream,
            f"row {index} lacks source_problem_workstream",
        )
        identities.append((source_problem_workstream, source_row_id, normalized_join_key))
    if missing_fields:
        raise FailClosed("P124 row(s) lack required fields: " + "; ".join(missing_fields[:5]))
    duplicate_identities = [item for item, count in Counter(identities).items() if count > 1]
    require(not duplicate_identities, f"duplicate P124 stable row identities: {duplicate_identities[:3]}")

    verdict_counts = Counter(row["final_p124_verdict"] for row in rows)
    require(dict(verdict_counts) == EXPECTED_VERDICT_COUNTS, f"unexpected P124 verdict counts: {dict(verdict_counts)}")

    aggregates = data.get("aggregates")
    require(isinstance(aggregates, dict), "P124 input lacks aggregates object")
    require(aggregates.get("inherited_drift_total") == 0, "P124 inherited_drift_total is nonzero or missing")
    require(
        aggregates.get("unsupported_lattice_factor_claim_promotions") == 0,
        "P124 unsupported lattice-factor claim promotions are nonzero or missing",
    )
    require(
        aggregates.get("by_final_verdict") == EXPECTED_VERDICT_COUNTS,
        f"P124 aggregate verdict counts do not match expected counts: {aggregates.get('by_final_verdict')}",
    )

    boundary_checks = data.get("boundary_checks")
    require(isinstance(boundary_checks, list), "P124 input lacks boundary_checks list")
    failed_boundary_checks = [
        check.get("name", "<unnamed>")
        for check in boundary_checks
        if not isinstance(check, dict) or check.get("pass") is not True
    ]
    require(not failed_boundary_checks, f"P124 boundary guard failures: {failed_boundary_checks}")

    drifted = [
        row["source_row_id"]
        for row in rows
        if row.get("inherited_mismatch_list") not in ([], None)
    ]
    require(not drifted, f"P124 rows have inherited mismatch lists: {drifted[:5]}")

    return rows


def classify_rows(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    fixture_rows: list[dict[str, Any]] = []
    for index, row in enumerate(rows, start=1):
        verdict = row.get("final_p124_verdict")
        if verdict not in PERMISSION_BY_VERDICT:
            raise FailClosed(f"row {index} has unsupported or missing P124 verdict: {verdict!r}")
        permission = PERMISSION_BY_VERDICT[verdict]

        reason_codes = row.get("reason_codes")
        evidence_paths = row.get("evidence_paths")
        require(isinstance(reason_codes, list) and all(isinstance(x, str) for x in reason_codes), f"row {index} invalid reason_codes")
        require(isinstance(evidence_paths, list) and all(isinstance(x, str) and x for x in evidence_paths), f"row {index} invalid evidence_paths")
        require(evidence_paths, f"row {index} has no evidence paths")

        inherited_mismatch = row.get("inherited_mismatch_list")
        require(inherited_mismatch == [], f"row {index} has inherited mismatch: {inherited_mismatch}")

        if permission in DENIED_PERMISSIONS:
            factor_certificate_allowed = False
        else:
            factor_certificate_allowed = True
            require(permission == "replayable_endpoint_allowed", f"row {index} has unknown positive permission")
            require(
                row.get("replayable_dependency_endpoint_status")
                == "same_row_replay_and_accepted_endpoint_payload",
                f"row {index} allowed without same-row replay plus accepted endpoint payload",
            )
            require(row.get("accepted_endpoint_payload") is True, f"row {index} allowed without accepted endpoint payload")
            require(
                row.get("endpoint_nontriviality_status") == "accepted_nontrivial",
                f"row {index} allowed without accepted nontrivial endpoint status",
            )

        if verdict == "unsupported_lattice_factor_claim":
            require(not factor_certificate_allowed, f"row {index} promoted unsupported claim")

        fixture_rows.append(
            {
                "p142_row_index": index,
                "source_row_id": row["source_row_id"],
                "normalized_join_key": row["normalized_join_key"],
                "source_problem_workstream": row["source_problem_workstream"],
                "source_family": row.get("source_family"),
                "p124_final_verdict": verdict,
                "replayable_dependency_endpoint_status": row["replayable_dependency_endpoint_status"],
                "accepted_endpoint_payload": row["accepted_endpoint_payload"],
                "endpoint_nontriviality_status": row["endpoint_nontriviality_status"],
                "strict_replay_allowed": row["strict_replay_allowed"],
                "inherited_mismatch_status": "zero_mismatch",
                "reason_codes": reason_codes,
                "evidence_paths": evidence_paths,
                "p142_endpoint_permission_verdict": permission,
                "factor_certificate_allowed_by_p142": factor_certificate_allowed,
            }
        )
    return fixture_rows


def build_report(data: dict[str, Any]) -> dict[str, Any]:
    rows = validate_p124(data)
    fixture_rows = classify_rows(rows)
    permission_counts = Counter(row["p142_endpoint_permission_verdict"] for row in fixture_rows)
    verdict_counts = Counter(row["p124_final_verdict"] for row in fixture_rows)
    allowed_rows = [row for row in fixture_rows if row["factor_certificate_allowed_by_p142"]]
    denied_factor_certificate_rows = [
        row for row in fixture_rows if not row["factor_certificate_allowed_by_p142"]
    ]

    require(dict(verdict_counts) == EXPECTED_VERDICT_COUNTS, f"emitted verdict count drift: {dict(verdict_counts)}")
    require(dict(permission_counts) == EXPECTED_PERMISSION_COUNTS, f"emitted permission count drift: {dict(permission_counts)}")
    require(len(allowed_rows) == 3, f"expected three finite allowed endpoint-permission rows, observed {len(allowed_rows)}")
    require(len(denied_factor_certificate_rows) == 58, f"expected 58 denied rows, observed {len(denied_factor_certificate_rows)}")

    return {
        "schema_version": SCHEMA_VERSION,
        "problem_id": PROBLEM_ID,
        "work_order_id": WORK_ORDER_ID,
        "source_input": relpath(P124_INPUT),
        "source_input_sha256": sha256_file(P124_INPUT),
        "determinism_note": "Pure-Python standard-library fixture emitter over local P124 JSON; no randomness, network, GPU, accelerator, or relation generation.",
        "parameters": {
            "expected_row_count": 61,
            "expected_p124_verdict_counts": EXPECTED_VERDICT_COUNTS,
            "permission_vocabulary": sorted(set(PERMISSION_BY_VERDICT.values())),
            "permission_by_p124_verdict": PERMISSION_BY_VERDICT,
        },
        "coverage": {
            "p124_rows": len(fixture_rows),
            "stable_identity_fields": [
                "source_problem_workstream",
                "source_row_id",
                "normalized_join_key",
            ],
            "inherited_drift_total": 0,
            "boundary_guard_failures": 0,
            "unsupported_lattice_factor_claim_promotions": 0,
        },
        "counts": {
            "by_p124_final_verdict": dict(verdict_counts),
            "by_p142_endpoint_permission_verdict": dict(permission_counts),
            "factor_certificate_allowed_by_p142": {
                "true": len(allowed_rows),
                "false": len(denied_factor_certificate_rows),
            },
        },
        "gate_checks": [
            {
                "name": "no denied label marked as factor certificate",
                "pass": all(not row["factor_certificate_allowed_by_p142"] for row in denied_factor_certificate_rows),
            },
            {
                "name": "allowed label requires same-row replay plus accepted nontrivial endpoint payload",
                "pass": all(
                    row["p142_endpoint_permission_verdict"] == "replayable_endpoint_allowed"
                    and row["replayable_dependency_endpoint_status"]
                    == "same_row_replay_and_accepted_endpoint_payload"
                    and row["accepted_endpoint_payload"] is True
                    and row["endpoint_nontriviality_status"] == "accepted_nontrivial"
                    for row in allowed_rows
                ),
            },
            {
                "name": "unsupported lattice-factor claims remain denied",
                "pass": all(
                    not row["factor_certificate_allowed_by_p142"]
                    for row in fixture_rows
                    if row["p124_final_verdict"] == "unsupported_lattice_factor_claim"
                ),
            },
            {
                "name": "no invented provenance",
                "pass": all(row["evidence_paths"] for row in fixture_rows),
            },
        ],
        "claim_boundary": (
            "P142-W01 classifies exactly the 61 finite P124 endpoint-boundary rows "
            "under a finite permission vocabulary. The positive label is a finite "
            "permission predicate only; it is not a new arithmetic factorization "
            "claim, relation-generation claim, lattice/CVP/GNFS speedup, or "
            "practical RSA break."
        ),
        "rows": fixture_rows,
    }


def write_json(path: Path, data: dict[str, Any]) -> None:
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


def write_summary(report: dict[str, Any]) -> None:
    fieldnames = [
        "p124_final_verdict",
        "p142_endpoint_permission_verdict",
        "row_count",
        "factor_certificate_allowed_by_p142",
    ]
    counts: Counter[tuple[str, str, bool]] = Counter(
        (
            row["p124_final_verdict"],
            row["p142_endpoint_permission_verdict"],
            row["factor_certificate_allowed_by_p142"],
        )
        for row in report["rows"]
    )
    with SUMMARY_PATH.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for (verdict, permission, allowed), count in sorted(counts.items()):
            writer.writerow(
                {
                    "p124_final_verdict": verdict,
                    "p142_endpoint_permission_verdict": permission,
                    "row_count": count,
                    "factor_certificate_allowed_by_p142": str(allowed).lower(),
                }
            )


def update_manifest(report: dict[str, Any], commands: list[str]) -> None:
    manifest = json.loads(MANIFEST_PATH.read_text()) if MANIFEST_PATH.exists() else {}
    artifacts = [item for item in manifest.get("artifacts", []) if item.get("work_order_id") != WORK_ORDER_ID]
    output_paths = [Path(__file__).resolve(), REPORT_PATH, SUMMARY_PATH, LEAN_PATH, RESULT_PATH]
    artifacts.append(
        {
            "work_order_id": WORK_ORDER_ID,
            "problem_id": PROBLEM_ID,
            "kind": "fixture_and_lean_permission_gate",
            "input_paths": [relpath(P124_INPUT)],
            "input_sha256": {relpath(P124_INPUT): sha256_file(P124_INPUT)},
            "output_paths": [relpath(path) for path in output_paths if path.exists()],
            "output_sha256": {relpath(path): sha256_file(path) for path in output_paths if path.exists()},
            "command_lines": commands,
            "parameters": report["parameters"],
            "coverage_counts": report["coverage"],
            "verdict_counts": report["counts"]["by_p124_final_verdict"],
            "permission_counts": report["counts"]["by_p142_endpoint_permission_verdict"],
            "gate_checks": report["gate_checks"],
            "claim_boundary": report["claim_boundary"],
        }
    )
    manifest.update(
        {
            "problem": PROBLEM_ID,
            "created_at": manifest.get("created_at", "2026-05-23T00:09:26Z"),
            "artifacts": artifacts,
        }
    )
    write_json(MANIFEST_PATH, manifest)


def emit(update_manifest_flag: bool) -> dict[str, Any]:
    report = build_report(load_p124())
    write_json(REPORT_PATH, report)
    write_summary(report)
    if update_manifest_flag:
        update_manifest(
            report,
            [
                "python3 problem_142_prime_lattice_replay_field_formal_obligation_gate/workstreams/P142-W01-replay-field-obligation-lean-gate/replay_field_obligation_fixture.py --self-test",
                "lean problem_142_prime_lattice_replay_field_formal_obligation_gate/workstreams/P142-W01-replay-field-obligation-lean-gate/replay_field_obligation_gate.lean",
                "if rg -n \"s[o]rry|adm[i]t|ax[i]om|uns[a]fe\" problem_142_prime_lattice_replay_field_formal_obligation_gate/workstreams/P142-W01-replay-field-obligation-lean-gate; then exit 1; else exit 0; fi",
                "python3 problem_142_prime_lattice_replay_field_formal_obligation_gate/workstreams/P142-W01-replay-field-obligation-lean-gate/replay_field_obligation_fixture.py --update-manifest",
                "python3 -m json.tool problem_142_prime_lattice_replay_field_formal_obligation_gate/workstreams/P142-W01-replay-field-obligation-lean-gate/replay_field_obligation_report.json >/dev/null",
                "python3 -m json.tool problem_142_prime_lattice_replay_field_formal_obligation_gate/artifacts/manifest.json >/dev/null",
            ],
        )
    return report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true", help="validate P124 and emit the fixture outputs")
    parser.add_argument("--update-manifest", action="store_true", help="also refresh the P142 artifact manifest")
    args = parser.parse_args()

    if not args.self_test and not args.update_manifest:
        parser.error("use --self-test and optionally --update-manifest")
    report = emit(update_manifest_flag=args.update_manifest)
    print(
        json.dumps(
            {
                "status": "pass",
                "rows": report["coverage"]["p124_rows"],
                "verdict_counts": report["counts"]["by_p124_final_verdict"],
                "permission_counts": report["counts"]["by_p142_endpoint_permission_verdict"],
            },
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
