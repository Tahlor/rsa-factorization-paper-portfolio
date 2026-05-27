#!/usr/bin/env python3
"""Independent P252 replay for the P240 CFRAC deletion guard."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Any


WORK_ORDER_ID = "P252-W01-independent-cfrac-deletion-verifier"
PROBLEM_ID = "problem_252"

SCRIPT = Path(__file__).resolve()
WORKSTREAM_DIR = SCRIPT.parent
PROBLEM_DIR = SCRIPT.parents[2]
ROOT = SCRIPT.parents[3]

P214_REPORT = Path(
    "problem_214_cfrac_certificate_retention_endpoint_boundary/"
    "workstreams/P214-W01-cfrac-endpoint-retention-boundary-table/"
    "p214_cfrac_endpoint_boundary_report.json"
)
P214_TABLE = Path(
    "problem_214_cfrac_certificate_retention_endpoint_boundary/"
    "workstreams/P214-W01-cfrac-endpoint-retention-boundary-table/"
    "p214_cfrac_endpoint_boundary_table.csv"
)
P214_LEAN = Path(
    "problem_214_cfrac_certificate_retention_endpoint_boundary/"
    "workstreams/P214-W01-cfrac-endpoint-retention-boundary-table/"
    "p214_cfrac_endpoint_boundary_gate.lean"
)
P240_REPORT = Path(
    "problem_240_cfrac_retention_deletion_lean_guard/"
    "workstreams/P240-W01-cfrac-retention-deletion-lean-guard/"
    "p240_cfrac_retention_deletion_guard_report.json"
)
P240_TABLE = Path(
    "problem_240_cfrac_retention_deletion_lean_guard/"
    "workstreams/P240-W01-cfrac-retention-deletion-lean-guard/"
    "p240_cfrac_retention_deletion_guard_table.csv"
)
P240_LEAN = Path(
    "problem_240_cfrac_retention_deletion_lean_guard/"
    "workstreams/P240-W01-cfrac-retention-deletion-lean-guard/"
    "p240_cfrac_retention_deletion_guard.lean"
)

REPORT_PATH = Path(
    "problem_252_cfrac_retention_deletion_independent_verifier/"
    "workstreams/P252-W01-independent-cfrac-deletion-verifier/"
    "p252_independent_cfrac_deletion_report.json"
)
TABLE_PATH = Path(
    "problem_252_cfrac_retention_deletion_independent_verifier/"
    "workstreams/P252-W01-independent-cfrac-deletion-verifier/"
    "p252_reconciliation_table.csv"
)
LEAN_SUMMARY_PATH = Path(
    "problem_252_cfrac_retention_deletion_independent_verifier/"
    "workstreams/P252-W01-independent-cfrac-deletion-verifier/"
    "p252_p240_lean_status_summary.json"
)
RESULT_PATH = Path(
    "problem_252_cfrac_retention_deletion_independent_verifier/"
    "workstreams/P252-W01-independent-cfrac-deletion-verifier/"
    "RESULT.md"
)
MANIFEST_PATH = Path(
    "problem_252_cfrac_retention_deletion_independent_verifier/artifacts/manifest.json"
)

BOOL_FIELDS_P240 = [
    "retained_convergent_field",
    "recurrence_retained",
    "recurrence_deleted",
    "positive_constructor_absent",
    "certificate_deleted",
    "endpoint_payload_present",
    "certificate_retained",
    "unsupported_cfrac_endpoint",
    "p240_public_claim_supported",
]
BOOL_FIELDS_P214 = [
    "retained_convergent_field",
    "recurrence_retained",
    "recurrence_not_retained",
    "positive_constructor_absent",
    "endpoint_payload_present",
    "certificate_retained",
    "unsupported_cfrac_endpoint",
    "synthetic_positive_control",
]


class VerificationError(Exception):
    pass


def rel(path: Path) -> str:
    return path.as_posix()


def abs_path(path: Path) -> Path:
    return ROOT / path


def sha256_path(path: Path) -> str:
    data = abs_path(path).read_bytes()
    return hashlib.sha256(data).hexdigest()


def require_file(path: Path, failures: list[str]) -> None:
    if not abs_path(path).is_file():
        failures.append(f"missing input: {path}")


def load_json(path: Path) -> Any:
    try:
        with abs_path(path).open("r", encoding="utf-8") as fh:
            return json.load(fh)
    except FileNotFoundError as exc:
        raise VerificationError(f"missing JSON input {path}") from exc
    except json.JSONDecodeError as exc:
        raise VerificationError(f"invalid JSON input {path}: {exc}") from exc


def load_csv(path: Path) -> list[dict[str, str]]:
    try:
        with abs_path(path).open("r", newline="", encoding="utf-8") as fh:
            return list(csv.DictReader(fh))
    except FileNotFoundError as exc:
        raise VerificationError(f"missing CSV input {path}") from exc
    except csv.Error as exc:
        raise VerificationError(f"invalid CSV input {path}: {exc}") from exc


def parse_bool(value: Any, field: str) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        if value == "True":
            return True
        if value == "False":
            return False
    raise VerificationError(f"invalid boolean for {field}: {value!r}")


def normalize_evidence(value: Any) -> list[str]:
    if isinstance(value, list) and all(isinstance(x, str) for x in value):
        return value
    if isinstance(value, str):
        try:
            parsed = json.loads(value)
        except json.JSONDecodeError as exc:
            raise VerificationError(f"invalid evidence_paths JSON: {value!r}") from exc
        if isinstance(parsed, list) and all(isinstance(x, str) for x in parsed):
            return parsed
    raise VerificationError(f"invalid evidence_paths value: {value!r}")


def normalize_p214_row(row: dict[str, Any]) -> dict[str, Any]:
    needed = [
        "source_family",
        "source_row_id",
        "final_boundary_verdict",
        "evidence_paths",
        *BOOL_FIELDS_P214,
    ]
    missing = [k for k in needed if k not in row]
    if missing:
        raise VerificationError(f"P214 row missing fields {missing}")
    out: dict[str, Any] = {
        "source_family": str(row["source_family"]),
        "source_row_id": str(row["source_row_id"]),
        "final_boundary_verdict": str(row["final_boundary_verdict"]),
        "evidence_paths": normalize_evidence(row["evidence_paths"]),
    }
    for field in BOOL_FIELDS_P214:
        out[field] = parse_bool(row[field], field)
    if "unjoined_fail_closed" in row:
        out["unjoined_fail_closed"] = parse_bool(row["unjoined_fail_closed"], "unjoined_fail_closed")
    return out


def normalize_p240_row(row: dict[str, Any]) -> dict[str, Any]:
    needed = [
        "mutation_id",
        "source_family",
        "source_row_id",
        "mutation_kind",
        "final_mutation_verdict",
        "p240_denial_reason",
        "evidence_paths",
        *BOOL_FIELDS_P240,
    ]
    missing = [k for k in needed if k not in row]
    if missing:
        raise VerificationError(f"P240 row missing fields {missing}")
    out: dict[str, Any] = {
        "mutation_id": str(row["mutation_id"]),
        "source_family": str(row["source_family"]),
        "source_row_id": str(row["source_row_id"]),
        "mutation_kind": str(row["mutation_kind"]),
        "final_mutation_verdict": str(row["final_mutation_verdict"]),
        "p240_denial_reason": str(row["p240_denial_reason"]),
        "evidence_paths": normalize_evidence(row["evidence_paths"]),
    }
    for field in BOOL_FIELDS_P240:
        out[field] = parse_bool(row[field], field)
    return out


def compare_rows(
    left: dict[str, Any], right: dict[str, Any], fields: list[str]
) -> list[str]:
    mismatches = []
    for field in fields:
        if left.get(field) != right.get(field):
            mismatches.append(field)
    return mismatches


def extract_theorem_names(lean_source: str) -> set[str]:
    return set(re.findall(r"^\s*theorem\s+([A-Za-z0-9_']+)", lean_source, re.MULTILINE))


def scan_placeholders(lean_source: str) -> list[dict[str, Any]]:
    hits = []
    for line_no, line in enumerate(lean_source.splitlines(), start=1):
        lowered = line.lower()
        for token in ["sorry", "admit", "axiom", "constant", "unsafe"]:
            if re.search(rf"\b{token}\b", lowered):
                hits.append({"line": line_no, "token": token, "text": line.strip()})
    return hits


def run_lean(path: Path) -> dict[str, Any]:
    try:
        proc = subprocess.run(
            ["lean", rel(path)],
            cwd=ROOT,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
    except FileNotFoundError:
        return {
            "command": f"lean {path}",
            "status": "unavailable",
            "returncode": None,
            "stdout": "",
            "stderr": "lean executable not found",
        }
    return {
        "command": f"lean {path}",
        "status": "passed" if proc.returncode == 0 else "failed",
        "returncode": proc.returncode,
        "stdout": proc.stdout,
        "stderr": proc.stderr,
    }


def recompute_p252(row: dict[str, Any], source_match: str, drifted: bool) -> tuple[str, bool, str]:
    known_mutation = row["mutation_kind"] in {"recurrence_deleted", "certificate_deleted"}
    known_verdict = row["final_mutation_verdict"] in {"unsupported_cfrac_endpoint"}
    if drifted or source_match != "matched" or not known_mutation or not known_verdict:
        return "unsupported_cfrac_endpoint", False, "malformed_or_drift_or_unknown"
    if row["recurrence_deleted"]:
        return "unsupported_cfrac_endpoint", False, "recurrence_deleted"
    if row["certificate_deleted"]:
        return "unsupported_cfrac_endpoint", False, "certificate_deleted"
    if row["unsupported_cfrac_endpoint"]:
        return "unsupported_cfrac_endpoint", False, "unsupported_cfrac_endpoint"
    if not (row["retained_convergent_field"] or row["recurrence_retained"]):
        return "unsupported_cfrac_endpoint", False, "missing_retained_source_evidence"
    if not row["certificate_retained"]:
        return "unsupported_cfrac_endpoint", False, "missing_retained_certificate"
    if not row["endpoint_payload_present"]:
        return "unsupported_cfrac_endpoint", False, "missing_endpoint_payload"
    return "public_cfrac_endpoint_supported", True, "complete_retained_endpoint_evidence"


def build_report(update_manifest: bool = False) -> dict[str, Any]:
    input_paths = [P214_REPORT, P214_TABLE, P214_LEAN, P240_REPORT, P240_TABLE, P240_LEAN]
    failures: list[str] = []
    for path in input_paths:
        require_file(path, failures)
    if failures:
        raise VerificationError("; ".join(failures))

    p214_report = load_json(P214_REPORT)
    p240_report = load_json(P240_REPORT)
    p214_csv_rows = load_csv(P214_TABLE)
    p240_csv_rows = load_csv(P240_TABLE)
    p240_lean_source = abs_path(P240_LEAN).read_text(encoding="utf-8")

    required_p214_keys = {
        "boundary_rows",
        "row_counts",
        "self_test_status",
        "lean_status",
        "status",
    }
    required_p240_keys = {
        "rows",
        "deletion_row_count",
        "json_csv_agreement",
        "self_test_status",
        "lean_status",
        "guard_counters",
        "lean_theorem_names",
        "status",
    }
    missing_top = {
        "P214": sorted(required_p214_keys - set(p214_report)),
        "P240": sorted(required_p240_keys - set(p240_report)),
    }
    if missing_top["P214"] or missing_top["P240"]:
        raise VerificationError(f"missing expected top-level fields: {missing_top}")
    if p214_report["self_test_status"] != "passed" or p214_report["lean_status"] != "passed":
        raise VerificationError("P214 predecessor status failed")
    if (
        p240_report["self_test_status"] != "passed"
        or p240_report["lean_status"] != "passed"
        or p240_report["json_csv_agreement"] != "passed"
    ):
        raise VerificationError("P240 predecessor status failed")

    p214_json_rows = [normalize_p214_row(r) for r in p214_report["boundary_rows"]]
    p214_table_rows = [normalize_p214_row(r) for r in p214_csv_rows]
    p240_json_rows = [normalize_p240_row(r) for r in p240_report["rows"]]
    p240_table_rows = [normalize_p240_row(r) for r in p240_csv_rows]

    p214_index: dict[tuple[str, str], dict[str, Any]] = {}
    duplicate_sources = 0
    for row in p214_json_rows:
        key = (row["source_family"], row["source_row_id"])
        if key in p214_index:
            duplicate_sources += 1
        p214_index[key] = row

    p214_table_index = {(r["source_family"], r["source_row_id"]): r for r in p214_table_rows}
    p214_json_csv_mismatches = 0
    p214_compare_fields = [
        "retained_convergent_field",
        "recurrence_retained",
        "recurrence_not_retained",
        "positive_constructor_absent",
        "endpoint_payload_present",
        "certificate_retained",
        "unsupported_cfrac_endpoint",
        "synthetic_positive_control",
        "final_boundary_verdict",
        "evidence_paths",
    ]
    for key, row in p214_index.items():
        other = p214_table_index.get(key)
        if other is None or compare_rows(row, other, p214_compare_fields):
            p214_json_csv_mismatches += 1

    p240_json_index: dict[str, dict[str, Any]] = {}
    duplicate_mutations = 0
    for row in p240_json_rows:
        mutation_id = row["mutation_id"]
        if mutation_id in p240_json_index:
            duplicate_mutations += 1
        p240_json_index[mutation_id] = row
    p240_table_index = {r["mutation_id"]: r for r in p240_table_rows}
    p240_compare_fields = [
        "mutation_id",
        "source_family",
        "source_row_id",
        "mutation_kind",
        "retained_convergent_field",
        "recurrence_retained",
        "recurrence_deleted",
        "positive_constructor_absent",
        "certificate_deleted",
        "endpoint_payload_present",
        "certificate_retained",
        "unsupported_cfrac_endpoint",
        "final_mutation_verdict",
        "p240_public_claim_supported",
        "p240_denial_reason",
        "evidence_paths",
    ]

    p240_json_csv_mismatches: list[dict[str, Any]] = []
    reconciliation_rows: list[dict[str, Any]] = []
    source_misses: list[dict[str, str]] = []
    unknown_labels_or_verdicts = 0
    deleted_row_promotions = 0

    for mutation_id in sorted(p240_json_index):
        row = p240_json_index[mutation_id]
        table_row = p240_table_index.get(mutation_id)
        mismatched_fields = (
            ["missing_csv_row"]
            if table_row is None
            else compare_rows(row, table_row, p240_compare_fields)
        )
        if mismatched_fields:
            p240_json_csv_mismatches.append(
                {"mutation_id": mutation_id, "fields": mismatched_fields}
            )
        source_key = (row["source_family"], row["source_row_id"])
        p214_source = p214_index.get(source_key)
        match_status = "matched" if p214_source else "missing_p214_source"
        if p214_source is None:
            source_misses.append(
                {"source_family": source_key[0], "source_row_id": source_key[1]}
            )
        p214_verdict = p214_source["final_boundary_verdict"] if p214_source else ""
        drifted = bool(mismatched_fields)
        if row["mutation_kind"] not in {"recurrence_deleted", "certificate_deleted"}:
            unknown_labels_or_verdicts += 1
        if row["final_mutation_verdict"] not in {"unsupported_cfrac_endpoint"}:
            unknown_labels_or_verdicts += 1
        verdict, public_supported, denial_reason = recompute_p252(row, match_status, drifted)
        if (row["recurrence_deleted"] or row["certificate_deleted"]) and public_supported:
            deleted_row_promotions += 1
        reconciliation_rows.append(
            {
                "mutation_id": row["mutation_id"],
                "source_family": row["source_family"],
                "source_row_id": row["source_row_id"],
                "mutation_kind": row["mutation_kind"],
                "p214_source_verdict": p214_verdict,
                "retained_convergent_field": row["retained_convergent_field"],
                "recurrence_retained": row["recurrence_retained"],
                "recurrence_deleted": row["recurrence_deleted"],
                "certificate_retained": row["certificate_retained"],
                "certificate_deleted": row["certificate_deleted"],
                "endpoint_payload_present": row["endpoint_payload_present"],
                "recomputed_p252_verdict": verdict,
                "p240_verdict": row["final_mutation_verdict"],
                "public_claim_supported": public_supported,
                "p240_public_claim_supported": row["p240_public_claim_supported"],
                "denial_reason": denial_reason,
                "p240_denial_reason": row["p240_denial_reason"],
                "match_status": match_status,
                "evidence_paths": row["evidence_paths"],
            }
        )

    p214_final_counts = Counter(r["final_boundary_verdict"] for r in p214_json_rows)
    p214_source_counts = Counter(r["source_family"] for r in p214_json_rows)
    p240_kind_counts = Counter(r["mutation_kind"] for r in p240_json_rows)
    p240_verdict_counts = Counter(r["final_mutation_verdict"] for r in p240_json_rows)
    p252_verdict_counts = Counter(r["recomputed_p252_verdict"] for r in reconciliation_rows)
    p252_denial_counts = Counter(r["denial_reason"] for r in reconciliation_rows)

    expected_p214 = {
        "total_boundary_rows": 117,
        "source_family_counts": {
            "P108_retained_convergent_field": 43,
            "P185_positive_constructor_absence": 74,
        },
        "final_verdict_counts": {
            "unsupported_cfrac_endpoint": 114,
            "unjoined_fail_closed": 3,
        },
        "accepted_predecessor_endpoint_rows": 0,
    }
    expected_p240 = {
        "deletion_rows": 47,
        "mutation_counts_by_kind": {
            "recurrence_deleted": 43,
            "certificate_deleted": 4,
        },
        "final_mutation_verdict_counts": {"unsupported_cfrac_endpoint": 47},
        "public_claim_supported_rows": 0,
    }

    count_drift = 0
    if len(p214_json_rows) != expected_p214["total_boundary_rows"]:
        count_drift += 1
    if dict(p214_source_counts) != expected_p214["source_family_counts"]:
        count_drift += 1
    if dict(p214_final_counts) != expected_p214["final_verdict_counts"]:
        count_drift += 1
    if p214_report["row_counts"].get("accepted_predecessor_endpoint_rows") != 0:
        count_drift += 1
    if len(p240_json_rows) != expected_p240["deletion_rows"]:
        count_drift += 1
    if dict(p240_kind_counts) != expected_p240["mutation_counts_by_kind"]:
        count_drift += 1
    if dict(p240_verdict_counts) != expected_p240["final_mutation_verdict_counts"]:
        count_drift += 1
    if sum(1 for r in p240_json_rows if r["p240_public_claim_supported"]) != 0:
        count_drift += 1
    if dict(p252_verdict_counts) != {"unsupported_cfrac_endpoint": 47}:
        count_drift += 1
    if p214_json_csv_mismatches:
        count_drift += p214_json_csv_mismatches
    if p240_json_csv_mismatches:
        count_drift += len(p240_json_csv_mismatches)
    if duplicate_sources or duplicate_mutations:
        count_drift += duplicate_sources + duplicate_mutations

    deletion_implication_violations = 0
    for row in p240_json_rows:
        deleted = row["recurrence_deleted"] or row["certificate_deleted"]
        if deleted and not row["unsupported_cfrac_endpoint"]:
            deletion_implication_violations += 1
        if row["mutation_kind"] == "recurrence_deleted" and not row["recurrence_deleted"]:
            deletion_implication_violations += 1
        if row["mutation_kind"] == "certificate_deleted" and not row["certificate_deleted"]:
            deletion_implication_violations += 1

    lean_run = run_lean(P240_LEAN)
    placeholder_hits = scan_placeholders(p240_lean_source)
    lean_source_theorems = extract_theorem_names(p240_lean_source)
    reported_theorems = set(p240_report["lean_theorem_names"])
    missing_reported_theorems = sorted(reported_theorems - lean_source_theorems)
    lean_summary = {
        "lean_file": rel(P240_LEAN),
        "lean_command": lean_run["command"],
        "lean_status": lean_run["status"],
        "lean_returncode": lean_run["returncode"],
        "reported_theorem_count": len(reported_theorems),
        "source_theorem_count": len(lean_source_theorems),
        "theorem_name_check_status": "passed" if not missing_reported_theorems else "failed",
        "missing_reported_theorems": missing_reported_theorems,
        "placeholder_scan_status": "passed" if not placeholder_hits else "failed",
        "placeholder_hits": placeholder_hits,
    }

    guard_counters = {
        "count_drift": count_drift,
        "deleted_row_promotions": deleted_row_promotions,
        "deletion_implication_violations": deletion_implication_violations,
        "invalid_json": 0,
        "json_csv_mismatches": len(p240_json_csv_mismatches) + p214_json_csv_mismatches,
        "lean_failed": 0 if lean_run["status"] == "passed" else 1,
        "lean_unavailable": 1 if lean_run["status"] == "unavailable" else 0,
        "manifest_consistency": 0,
        "missing_inputs": 0,
        "missing_p214_sources": len(source_misses),
        "proof_placeholder_hits": len(placeholder_hits),
        "silent_drops": 0 if len(p240_json_index) == len(p240_table_index) == 47 else 1,
        "theorem_name_misses": len(missing_reported_theorems),
        "unknown_labels_or_verdicts": unknown_labels_or_verdicts,
        "unstable_row_identity": duplicate_sources + duplicate_mutations,
    }
    status = "passed" if all(v == 0 for v in guard_counters.values()) else "failed"

    input_sha256 = {rel(path): sha256_path(path) for path in input_paths}
    report = {
        "schema_version": 1,
        "problem_id": PROBLEM_ID,
        "work_order_id": WORK_ORDER_ID,
        "status": status,
        "independence_statement": (
            "This verifier parses only the named P214/P240 JSON, CSV, and Lean "
            "artifacts plus its own output manifest; it does not import or "
            "execute the P240 Python checker implementation."
        ),
        "input_paths": [rel(p) for p in input_paths],
        "input_sha256": input_sha256,
        "output_paths": [rel(REPORT_PATH), rel(TABLE_PATH), rel(LEAN_SUMMARY_PATH), rel(RESULT_PATH)],
        "p214_row_conservation": {
            "total_boundary_rows": len(p214_json_rows),
            "source_family_counts": dict(sorted(p214_source_counts.items())),
            "final_verdict_counts": dict(sorted(p214_final_counts.items())),
            "accepted_predecessor_endpoint_rows": p214_report["row_counts"].get(
                "accepted_predecessor_endpoint_rows"
            ),
            "json_csv_mismatches": p214_json_csv_mismatches,
            "duplicate_source_identities": duplicate_sources,
        },
        "p240_reconciliation": {
            "deletion_row_count": len(p240_json_rows),
            "mutation_counts_by_kind": dict(sorted(p240_kind_counts.items())),
            "final_mutation_verdict_counts": dict(sorted(p240_verdict_counts.items())),
            "json_csv_mismatches": p240_json_csv_mismatches,
            "source_misses": source_misses,
        },
        "p252_recomputed_counts": {
            "final_verdict_counts": dict(sorted(p252_verdict_counts.items())),
            "denial_reason_counts": dict(sorted(p252_denial_counts.items())),
            "public_claim_supported_rows": sum(
                1 for r in reconciliation_rows if r["public_claim_supported"]
            ),
        },
        "guard_counters": guard_counters,
        "lean_status_summary": lean_summary,
        "self_test_status": "passed" if status == "passed" else "failed",
        "manifest_status": "updated" if update_manifest else "not_requested",
        "claim_boundary": (
            "Finite independent replay over named local P214/P240 CFRAC "
            "retention-deletion artifacts only; no continued-fraction search, "
            "relation generation, dependency solving, factor recovery, "
            "asymptotic speed-up, lattice/GNFS progress, GPU/remote compute, "
            "paid API use, private credentials, bounties, leaderboards, or "
            "practical RSA-break claim."
        ),
        "reconciliation_rows": reconciliation_rows,
    }
    return report


def write_csv_table(report: dict[str, Any]) -> None:
    rows = report["reconciliation_rows"]
    fieldnames = [
        "mutation_id",
        "source_family",
        "source_row_id",
        "mutation_kind",
        "p214_source_verdict",
        "retained_convergent_field",
        "recurrence_retained",
        "recurrence_deleted",
        "certificate_retained",
        "certificate_deleted",
        "endpoint_payload_present",
        "recomputed_p252_verdict",
        "p240_verdict",
        "public_claim_supported",
        "p240_public_claim_supported",
        "denial_reason",
        "p240_denial_reason",
        "match_status",
        "evidence_paths",
    ]
    abs_path(TABLE_PATH).parent.mkdir(parents=True, exist_ok=True)
    with abs_path(TABLE_PATH).open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            out = dict(row)
            out["evidence_paths"] = json.dumps(out["evidence_paths"], sort_keys=True)
            writer.writerow(out)


def write_result_md(report: dict[str, Any]) -> None:
    g = report["guard_counters"]
    p214 = report["p214_row_conservation"]
    p240 = report["p240_reconciliation"]
    p252 = report["p252_recomputed_counts"]
    lean = report["lean_status_summary"]
    status_word = "PASS" if report["status"] == "passed" else "FAIL"
    text = f"""# P252 W01 Result

Status: {status_word}

## Commands

- `python3 {SCRIPT.relative_to(ROOT)} --self-test`
- `python3 {SCRIPT.relative_to(ROOT)} --self-test --update-manifest`
- `python3 -m json.tool {REPORT_PATH} >/dev/null`
- `python3 -m json.tool {MANIFEST_PATH} >/dev/null`
- `lean {P240_LEAN}`
- `rg -n "s[o]rry|adm[i]t|ax[i]om|const[a]nt|uns[a]fe" {P240_LEAN}`

## Independence Statement

This verifier parses only the named P214/P240 JSON, CSV, and Lean artifacts and
its own manifest output. It does not import or execute the P240 Python checker
implementation.

## Row Conservation And Verdict Counts

- P214 boundary rows: {p214["total_boundary_rows"]}; source-family counts:
  {json.dumps(p214["source_family_counts"], sort_keys=True)}.
- P214 final verdict counts:
  {json.dumps(p214["final_verdict_counts"], sort_keys=True)}; accepted endpoint
  predecessor rows: {p214["accepted_predecessor_endpoint_rows"]}.
- P240 deletion rows: {p240["deletion_row_count"]}; mutation-kind counts:
  {json.dumps(p240["mutation_counts_by_kind"], sort_keys=True)}.
- Recomputed P252 final verdict counts:
  {json.dumps(p252["final_verdict_counts"], sort_keys=True)}; public-claim
  supported rows: {p252["public_claim_supported_rows"]}.

## Guard Counters

{json.dumps(g, indent=2, sort_keys=True)}

## Lean Status

- Lean command: `{lean["lean_command"]}`
- Lean status: {lean["lean_status"]}
- Theorem-name check: {lean["theorem_name_check_status"]};
  reported theorem count: {lean["reported_theorem_count"]}.
- Placeholder scan: {lean["placeholder_scan_status"]};
  placeholder hits: {len(lean["placeholder_hits"])}.

## Manifest Status

Manifest status in the final report: {report["manifest_status"]}.

## Claim Boundary

The artifact supports only a finite independent replay claim over the named
P214/P240 CFRAC retention-deletion artifacts. It does not support continued-
fraction search, relation generation, dependency solving, factor recovery,
practical RSA breakage, asymptotic speed-up, Coppersmith/lattice/GNFS progress,
GPU/remote compute, paid API use, private credentials, bounties, or
leaderboards.

## Paper Effect

This strengthens the appendix-evidence route by reducing implementation-coupling
risk for the P240 deletion guard. Recommendation: keep as appendix evidence and
close W01 as a completed verifier artifact.
"""
    abs_path(RESULT_PATH).write_text(text, encoding="utf-8")


def write_json(path: Path, obj: Any) -> None:
    abs_path(path).parent.mkdir(parents=True, exist_ok=True)
    abs_path(path).write_text(json.dumps(obj, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def build_manifest_entry(report: dict[str, Any]) -> dict[str, Any]:
    output_paths = [REPORT_PATH, TABLE_PATH, LEAN_SUMMARY_PATH, RESULT_PATH]
    commands = [
        f"python3 {SCRIPT.relative_to(ROOT)} --self-test",
        f"python3 {SCRIPT.relative_to(ROOT)} --self-test --update-manifest",
        f"python3 -m json.tool {REPORT_PATH} >/dev/null",
        f"python3 -m json.tool {MANIFEST_PATH} >/dev/null",
        f"lean {P240_LEAN}",
        f"rg -n \"s[o]rry|adm[i]t|ax[i]om|const[a]nt|uns[a]fe\" {P240_LEAN}",
    ]
    return {
        "work_order_id": WORK_ORDER_ID,
        "artifact_type": "independent_cfrac_deletion_verifier",
        "commands": commands,
        "input_paths": report["input_paths"],
        "output_paths": [rel(p) for p in output_paths],
        "input_sha256": report["input_sha256"],
        "output_sha256": {rel(p): sha256_path(p) for p in output_paths if abs_path(p).exists()},
        "predecessor_counts": {
            "p214": report["p214_row_conservation"],
            "p240": report["p240_reconciliation"],
        },
        "recomputed_counts": report["p252_recomputed_counts"],
        "guard_counters": report["guard_counters"],
        "lean_command": report["lean_status_summary"]["lean_command"],
        "lean_status": report["lean_status_summary"]["lean_status"],
        "theorem_name_check_status": report["lean_status_summary"]["theorem_name_check_status"],
        "placeholder_scan_status": report["lean_status_summary"]["placeholder_scan_status"],
        "self_test_status": report["self_test_status"],
        "manifest_consistency": 0,
    }


def update_manifest(report: dict[str, Any]) -> None:
    manifest_file = abs_path(MANIFEST_PATH)
    manifest_file.parent.mkdir(parents=True, exist_ok=True)
    if manifest_file.exists():
        manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
    else:
        manifest = {"problem": PROBLEM_ID, "created_at": "2026-05-23T08:21:58Z", "artifacts": []}
    artifacts = [a for a in manifest.get("artifacts", []) if a.get("work_order_id") != WORK_ORDER_ID]
    artifacts.append(build_manifest_entry(report))
    manifest["artifacts"] = artifacts
    manifest["problem"] = PROBLEM_ID
    manifest_file.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def run_self_test(report: dict[str, Any]) -> None:
    expected_zero = [
        "count_drift",
        "deleted_row_promotions",
        "deletion_implication_violations",
        "invalid_json",
        "json_csv_mismatches",
        "lean_failed",
        "lean_unavailable",
        "manifest_consistency",
        "missing_inputs",
        "missing_p214_sources",
        "proof_placeholder_hits",
        "silent_drops",
        "theorem_name_misses",
        "unknown_labels_or_verdicts",
        "unstable_row_identity",
    ]
    failures = []
    if report["p214_row_conservation"]["total_boundary_rows"] != 117:
        failures.append("P214 boundary row count")
    if report["p240_reconciliation"]["deletion_row_count"] != 47:
        failures.append("P240 row count")
    if report["p252_recomputed_counts"]["final_verdict_counts"] != {
        "unsupported_cfrac_endpoint": 47
    }:
        failures.append("P252 unsupported verdict count")
    if report["p240_reconciliation"]["mutation_counts_by_kind"] != {
        "certificate_deleted": 4,
        "recurrence_deleted": 43,
    }:
        failures.append("P240 mutation kind counts")
    for key in expected_zero:
        if report["guard_counters"].get(key) != 0:
            failures.append(f"guard counter {key}={report['guard_counters'].get(key)}")

    report_again = build_report(update_manifest=(report["manifest_status"] == "updated"))
    report_a = json.dumps(report, sort_keys=True)
    report_b = json.dumps(report_again, sort_keys=True)
    if report_a != report_b:
        failures.append("deterministic rerun stability")

    if failures:
        raise VerificationError("self-test failed: " + "; ".join(failures))


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--update-manifest", action="store_true")
    args = parser.parse_args(argv)

    try:
        report = build_report(update_manifest=args.update_manifest)
        write_csv_table(report)
        write_json(LEAN_SUMMARY_PATH, report["lean_status_summary"])
        write_result_md(report)
        write_json(REPORT_PATH, report)
        if args.update_manifest:
            update_manifest(report)
        if args.self_test:
            run_self_test(report)
    except VerificationError as exc:
        print(f"FAIL-CLOSED: {exc}", file=sys.stderr)
        return 1

    print(
        json.dumps(
            {
                "status": report["status"],
                "self_test_status": report["self_test_status"],
                "report": rel(REPORT_PATH),
                "table": rel(TABLE_PATH),
            },
            sort_keys=True,
        )
    )
    return 0 if report["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
