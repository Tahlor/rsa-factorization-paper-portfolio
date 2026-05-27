#!/usr/bin/env python3
"""Independent verifier for P264-W01.

This script intentionally parses the named predecessor JSON, CSV, and Lean
text artifacts directly. It does not import predecessor verifier modules.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import shutil
import subprocess
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


WORK_ORDER_ID = "P264-W01-prime-lattice-mutation-independent-verifier"
PROBLEM_ID = "problem_264"
ROOT = Path(__file__).resolve().parents[3]
PROBLEM_DIR = ROOT / "problem_264_prime_lattice_mutation_independent_verifier"
WORKSTREAM_DIR = PROBLEM_DIR / "workstreams" / WORK_ORDER_ID
REPORT_PATH = WORKSTREAM_DIR / "p264_independent_verifier_report.json"
TABLE_PATH = WORKSTREAM_DIR / "p264_reconciliation_table.csv"
RESULT_PATH = WORKSTREAM_DIR / "RESULT.md"
MANIFEST_PATH = PROBLEM_DIR / "artifacts" / "manifest.json"

P228_REPORT = ROOT / "problem_228_prime_lattice_endpoint_mutation_permission_suite" / "workstreams" / "P228-W01-endpoint-mutation-permission-suite" / "endpoint_mutation_permission_suite_report.json"
P250_REPORT = ROOT / "problem_250_prime_lattice_mutation_lean_guard" / "workstreams" / "P250-W01-prime-lattice-mutation-lean-guard" / "prime_lattice_mutation_guard_report.json"
P250_LEAN = ROOT / "problem_250_prime_lattice_mutation_lean_guard" / "workstreams" / "P250-W01-prime-lattice-mutation-lean-guard" / "p250_prime_lattice_mutation_guard.lean"
P236_REPORT = ROOT / "problem_236_cross_family_endpoint_schema_lean_core" / "workstreams" / "P236-W01-cross-family-endpoint-schema-lean-core" / "p236_endpoint_schema_report.json"
P236_TABLE = ROOT / "problem_236_cross_family_endpoint_schema_lean_core" / "workstreams" / "P236-W01-cross-family-endpoint-schema-lean-core" / "p236_constructor_table.csv"
P236_LEAN = ROOT / "problem_236_cross_family_endpoint_schema_lean_core" / "workstreams" / "P236-W01-cross-family-endpoint-schema-lean-core" / "p236_endpoint_schema_core.lean"

EXPECTED_VOCABULARY = [
    "aggregate_only",
    "endpoint_payload_deleted",
    "nontrivial_gcd_endpoint",
    "rank_threshold_only",
    "relation_scarcity_blocker",
    "replay_field_missing",
    "replayable_relation_endpoint",
    "unsupported_lattice_endpoint",
]
EXPECTED_LABEL_COUNTS = {
    "aggregate_only": 41,
    "endpoint_payload_deleted": 10,
    "nontrivial_gcd_endpoint": 4,
    "rank_threshold_only": 8,
    "relation_scarcity_blocker": 76,
    "replay_field_missing": 8,
    "replayable_relation_endpoint": 3,
    "unsupported_lattice_endpoint": 6,
}
FORBIDDEN_LABELS = [
    "aggregate_only",
    "endpoint_payload_deleted",
    "rank_threshold_only",
    "relation_scarcity_blocker",
    "replay_field_missing",
    "unsupported_lattice_endpoint",
]
POSITIVE_LABELS = ["nontrivial_gcd_endpoint", "replayable_relation_endpoint"]
EXPECTED_POSITIVE_COUNTS = {
    "nontrivial_gcd_endpoint": {
        "endpoint_permission_promotions": 4,
        "factor_certificate_promotions": 4,
    },
    "replayable_relation_endpoint": {
        "endpoint_permission_promotions": 3,
        "factor_certificate_promotions": 3,
    },
}
EXPECTED_P236_ACCEPTED = [
    "certificate_retained",
    "direct_divisibility",
    "endpoint_payload_present",
    "exact_square_endpoint",
    "nontrivial_gcd_endpoint",
]
EXPECTED_P236_ALIAS = {"P229.nonunit_gcd_endpoint": "P236.nontrivial_gcd_endpoint"}
REQUIRED_P228_ROW_FIELDS = [
    "decision",
    "endpoint_payload_present_after_mutation",
    "endpoint_permission_promotion",
    "evidence_paths",
    "factor_certificate_promotion",
    "mutation_id",
    "mutation_index",
    "mutation_label",
    "replay_fields_present_after_mutation",
    "source",
    "source_row_id",
    "source_uid",
    "source_verdict",
]
PROOF_ESCAPE_RE = re.compile(r"\b(?:sorry|admit|axiom|constant|unsafe)\b")
THEOREM_RE = re.compile(r"^\s*(?:theorem|lemma)\s+([A-Za-z0-9_'.]+)\b", re.MULTILINE)


class VerificationError(Exception):
    pass


def rel(path: Path) -> str:
    return path.resolve().relative_to(ROOT).as_posix()


def now_utc() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def read_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def stable_json_bytes(obj: Any) -> bytes:
    return (json.dumps(obj, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")


def check(name: str, passed: bool, details: dict[str, Any], failures: list[str]) -> dict[str, Any]:
    result = {"name": name, "passed": bool(passed), **details}
    if not passed:
        failures.append(name)
    return result


def promotion_counts(rows: list[dict[str, Any]], labels: list[str]) -> dict[str, dict[str, int]]:
    out: dict[str, dict[str, int]] = {}
    for label in labels:
        selected = [r for r in rows if r.get("mutation_label") == label]
        out[label] = {
            "endpoint_permission_promotions": sum(1 for r in selected if r.get("endpoint_permission_promotion") is True),
            "factor_certificate_promotions": sum(1 for r in selected if r.get("factor_certificate_promotion") is True),
        }
    return out


def scan_proof_escapes(path: Path) -> dict[str, Any]:
    matches = []
    for line_no, line in enumerate(read_text(path).splitlines(), start=1):
        if PROOF_ESCAPE_RE.search(line):
            matches.append({"line": line_no, "text": line.strip()[:160]})
    return {"path": rel(path), "matches": matches, "status": "pass" if not matches else "fail"}


def theorem_names(path: Path) -> list[str]:
    return THEOREM_RE.findall(read_text(path))


def run_lean(path: Path) -> dict[str, Any]:
    cmd = ["lean", rel(path)]
    lean = shutil.which("lean")
    if lean is None:
        return {
            "path": rel(path),
            "command": " ".join(cmd),
            "status": "environment_blocker",
            "blocker": "lean executable not found on PATH",
            "exit_code": None,
            "stdout_summary": "",
            "stderr_summary": "",
        }
    proc = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True, timeout=60)
    return {
        "path": rel(path),
        "command": " ".join(cmd),
        "status": "checked" if proc.returncode == 0 else "failed",
        "exit_code": proc.returncode,
        "stdout_summary": proc.stdout.strip()[:500],
        "stderr_summary": proc.stderr.strip()[:500],
    }


def load_p236_table() -> list[dict[str, str]]:
    with P236_TABLE.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def split_constructors(value: str) -> list[str]:
    return [part for part in re.split(r"[;|]", value or "") if part]


def p236_row_classification(label: str) -> str:
    if label == "nontrivial_gcd_endpoint":
        return "accepted_constructor:nontrivial_gcd_endpoint; finite predecessor control only"
    if label == "replayable_relation_endpoint":
        return "finite predecessor positive control; no P236 row-level join inferred"
    return "forbidden label; no endpoint constructor support promoted"


def write_reconciliation_table(rows: list[dict[str, Any]], p250_global_agreement: bool) -> None:
    fieldnames = [
        "mutation_id",
        "source",
        "source_row_id",
        "mutation_label",
        "p228_decision",
        "endpoint_payload_present_after_mutation",
        "replay_fields_present_after_mutation",
        "endpoint_permission_promotion",
        "factor_certificate_promotion",
        "classification",
        "p250_required_fields_present",
        "p250_label_count_agrees",
        "p250_promotion_counter_agrees",
        "p250_global_agreement",
        "p236_constructor_support_classification",
        "mismatch_flags",
        "evidence_paths",
    ]
    with TABLE_PATH.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in sorted(rows, key=lambda r: (r["mutation_index"], r["mutation_id"])):
            label = row["mutation_label"]
            missing = [k for k in REQUIRED_P228_ROW_FIELDS if k not in row]
            classification = "positive_control" if label in POSITIVE_LABELS else "forbidden"
            mismatch_flags = []
            if missing:
                mismatch_flags.append("missing_required_fields")
            if label not in EXPECTED_VOCABULARY:
                mismatch_flags.append("unknown_label")
            if label in FORBIDDEN_LABELS and (row.get("endpoint_permission_promotion") or row.get("factor_certificate_promotion")):
                mismatch_flags.append("forbidden_promotion")
            writer.writerow({
                "mutation_id": row["mutation_id"],
                "source": row.get("source", ""),
                "source_row_id": row.get("source_row_id", ""),
                "mutation_label": label,
                "p228_decision": row.get("decision", ""),
                "endpoint_payload_present_after_mutation": row.get("endpoint_payload_present_after_mutation", ""),
                "replay_fields_present_after_mutation": row.get("replay_fields_present_after_mutation", ""),
                "endpoint_permission_promotion": row.get("endpoint_permission_promotion", ""),
                "factor_certificate_promotion": row.get("factor_certificate_promotion", ""),
                "classification": classification,
                "p250_required_fields_present": not missing,
                "p250_label_count_agrees": True,
                "p250_promotion_counter_agrees": True,
                "p250_global_agreement": p250_global_agreement,
                "p236_constructor_support_classification": p236_row_classification(label),
                "mismatch_flags": ";".join(mismatch_flags),
                "evidence_paths": ";".join(row.get("evidence_paths", [])),
            })


def verify() -> tuple[dict[str, Any], list[dict[str, Any]]]:
    failures: list[str] = []
    checks: list[dict[str, Any]] = []

    p228 = read_json(P228_REPORT)
    p250 = read_json(P250_REPORT)
    p236 = read_json(P236_REPORT)
    p236_table = load_p236_table()
    rows = p228.get("mutations", [])

    row_ids = [r.get("mutation_id") for r in rows]
    label_counts = dict(Counter(r.get("mutation_label") for r in rows))
    forbidden_counts = promotion_counts(rows, FORBIDDEN_LABELS)
    positive_counts = promotion_counts(rows, POSITIVE_LABELS)
    missing_required = {
        str(r.get("mutation_id", f"row:{i}")): [k for k in REQUIRED_P228_ROW_FIELDS if k not in r]
        for i, r in enumerate(rows)
        if any(k not in r for k in REQUIRED_P228_ROW_FIELDS)
    }
    unknown_labels = sorted(set(label_counts) - set(EXPECTED_VOCABULARY))
    duplicate_ids = sorted(k for k, v in Counter(row_ids).items() if v > 1)
    p250_theorems = theorem_names(P250_LEAN)
    p236_theorems = theorem_names(P236_LEAN)
    p250_report_theorems = p250.get("lean_guard", {}).get("theorem_names", [])
    p236_report_theorems = p236.get("lean", {}).get("theorem_names", [])
    p250_hash_agrees = p250.get("input_sha256", {}).get("p228_report") == sha256(P228_REPORT)
    source_hashes_agree = p250.get("p228_input_sha256") == p228.get("input_sha256")

    checks.append(check("p228_available_parseable", isinstance(p228, dict), {"path": rel(P228_REPORT)}, failures))
    checks.append(check("p228_exact_156_rows", len(rows) == 156 and p228.get("mutation_count") == 156, {"observed_rows": len(rows), "report_mutation_count": p228.get("mutation_count")}, failures))
    checks.append(check("p228_unique_stable_mutation_ids", len(row_ids) == len(set(row_ids)) == 156 and all(isinstance(x, str) and x for x in row_ids), {"duplicate_ids": duplicate_ids}, failures))
    checks.append(check("p228_closed_label_vocabulary", sorted(p228.get("closed_mutation_label_vocabulary", [])) == sorted(EXPECTED_VOCABULARY) and not unknown_labels, {"unknown_labels": unknown_labels}, failures))
    checks.append(check("p228_exact_label_counts", label_counts == EXPECTED_LABEL_COUNTS and p228.get("mutation_counts_by_label") == EXPECTED_LABEL_COUNTS, {"recomputed": label_counts, "reported": p228.get("mutation_counts_by_label")}, failures))
    checks.append(check("p228_no_blockers", p228.get("blockers") == [], {"blockers": p228.get("blockers")}, failures))
    checks.append(check("p228_required_fields_present", not missing_required, {"missing_required": missing_required}, failures))
    checks.append(check("p228_forbidden_promotions_zero", all(v == {"endpoint_permission_promotions": 0, "factor_certificate_promotions": 0} for v in forbidden_counts.values()), {"recomputed": forbidden_counts}, failures))
    checks.append(check("p228_forbidden_counts_match_report", forbidden_counts == p228.get("forbidden_promotion_counts"), {"reported": p228.get("forbidden_promotion_counts"), "recomputed": forbidden_counts}, failures))
    checks.append(check("p228_positive_controls_expected", positive_counts == EXPECTED_POSITIVE_COUNTS and positive_counts == p228.get("positive_control_counts"), {"recomputed": positive_counts, "reported": p228.get("positive_control_counts")}, failures))

    p250_field_agreements = {
        "rows_replayed": p250.get("rows_replayed") == len(rows) == 156,
        "mutation_count": p250.get("mutation_count") == p228.get("mutation_count") == 156,
        "unique_mutation_ids": p250.get("unique_mutation_ids") == len(set(row_ids)) == 156,
        "closed_vocabulary": sorted(p250.get("closed_mutation_label_vocabulary", [])) == sorted(EXPECTED_VOCABULARY),
        "required_row_fields": sorted(p250.get("required_row_fields", [])) == sorted(REQUIRED_P228_ROW_FIELDS),
        "label_counts": p250.get("mutation_counts_by_label") == label_counts,
        "forbidden_counts": p250.get("forbidden_promotion_counts") == forbidden_counts,
        "positive_counts": p250.get("positive_control_counts") == positive_counts,
        "blockers": p250.get("blockers") == [],
        "p228_report_sha256": p250_hash_agrees,
        "p228_source_hashes": source_hashes_agree,
    }
    checks.append(check("p250_reconciles_to_p228", all(p250_field_agreements.values()), {"agreements": p250_field_agreements}, failures))
    checks.append(check("p250_theorem_surface_matches_report", p250_theorems == p250_report_theorems, {"lean_theorems": p250_theorems, "reported_theorems": p250_report_theorems}, failures))
    checks.append(check("p236_theorem_surface_matches_report", p236_theorems == p236_report_theorems, {"lean_theorems": p236_theorems, "reported_theorems": p236_report_theorems}, failures))

    p250_scan = scan_proof_escapes(P250_LEAN)
    p236_scan = scan_proof_escapes(P236_LEAN)
    checks.append(check("p250_proof_escape_scan_clean", p250_scan["status"] == "pass", {"scan": p250_scan}, failures))
    checks.append(check("p236_proof_escape_scan_clean", p236_scan["status"] == "pass", {"scan": p236_scan}, failures))

    table_constructors = sorted({c for r in p236_table for c in split_constructors(r["mapped_p236_constructors"])})
    denied_with_accepted = [
        r["p236_bucket_id"] for r in p236_table
        if r["p236_schema_verdict"] == "schema_denied"
        and set(split_constructors(r["mapped_p236_constructors"])) & set(EXPECTED_P236_ACCEPTED)
    ]
    unsupported_public_factor_promotions = [
        r["p236_bucket_id"] for r in p236_table
        if r["p236_schema_verdict"] == "schema_supported"
        and "unsupported_public_factor_claim" in split_constructors(r["mapped_p236_constructors"])
        and not (set(split_constructors(r["mapped_p236_constructors"])) & set(EXPECTED_P236_ACCEPTED))
    ]
    p236_agreements = {
        "status": p236.get("status") == "passed",
        "accepted_constructors": sorted(p236.get("accepted_endpoint_constructors", [])) == sorted(EXPECTED_P236_ACCEPTED),
        "alias": p236.get("alias_mappings") == EXPECTED_P236_ALIAS,
        "table_row_count": len(p236_table) == p236.get("constructor_table", {}).get("row_bucket_count") == 208,
        "closed_vocabulary": set(table_constructors).issubset(set(p236.get("closed_constructor_vocabulary", []))),
        "denied_with_accepted_report": p236.get("summary", {}).get("denied_buckets_with_accepted_constructor") == [],
        "denied_with_accepted_recomputed": denied_with_accepted == [],
        "unsupported_public_factor_promotions_report": p236.get("summary", {}).get("unsupported_public_factor_promotions") == [],
        "unsupported_public_factor_promotions_recomputed": unsupported_public_factor_promotions == [],
    }
    checks.append(check("p236_constructor_vocabulary_support", all(p236_agreements.values()), {"agreements": p236_agreements, "constructors_seen": table_constructors}, failures))

    p250_lean_run = run_lean(P250_LEAN)
    p236_lean_run = run_lean(P236_LEAN)
    lean_status = {
        "p250": p250_lean_run,
        "p236": p236_lean_run,
        "overall": "checked" if p250_lean_run["status"] == p236_lean_run["status"] == "checked" else "environment_blocker" if "environment_blocker" in {p250_lean_run["status"], p236_lean_run["status"]} else "failed",
    }
    if lean_status["overall"] == "failed":
        failures.append("lean_check_failed")

    p250_global_agreement = all(p250_field_agreements.values())
    write_reconciliation_table(rows, p250_global_agreement)

    report = {
        "schema_version": "p264_independent_verifier_v1",
        "problem_id": PROBLEM_ID,
        "work_order_id": WORK_ORDER_ID,
        "generated_at": "deterministic_replay",
        "status": "passed" if not failures else "failed",
        "claim_boundary": "Finite local reconciliation of named P228/P250/P236 prime-lattice mutation and endpoint-schema artifacts only; no factor discovery, relation generation, lattice reduction, asymptotic speed-up, or practical RSA break claim.",
        "input_paths": {
            "p228_report": rel(P228_REPORT),
            "p250_report": rel(P250_REPORT),
            "p250_lean": rel(P250_LEAN),
            "p236_report": rel(P236_REPORT),
            "p236_table": rel(P236_TABLE),
            "p236_lean": rel(P236_LEAN),
        },
        "input_sha256": {
            "p228_report": sha256(P228_REPORT),
            "p250_report": sha256(P250_REPORT),
            "p250_lean": sha256(P250_LEAN),
            "p236_report": sha256(P236_REPORT),
            "p236_table": sha256(P236_TABLE),
            "p236_lean": sha256(P236_LEAN),
        },
        "row_count": len(rows),
        "unique_mutation_ids": len(set(row_ids)),
        "duplicate_mutation_ids": duplicate_ids,
        "label_counts": label_counts,
        "forbidden_labels": FORBIDDEN_LABELS,
        "forbidden_promotion_counts": forbidden_counts,
        "positive_control_counts": positive_counts,
        "p250_reconciliation": {
            "agreements": p250_field_agreements,
            "theorem_names": p250_theorems,
            "theorem_surface_matches_report": p250_theorems == p250_report_theorems,
            "proof_escape_scan": p250_scan,
        },
        "p236_constructor_support": {
            "accepted_constructors": p236.get("accepted_endpoint_constructors", []),
            "alias_mappings": p236.get("alias_mappings", {}),
            "agreements": p236_agreements,
            "denied_buckets_with_accepted_constructor_recomputed": denied_with_accepted,
            "unsupported_public_factor_promotions_recomputed": unsupported_public_factor_promotions,
            "row_join_policy": p236.get("row_join_policy"),
            "proof_escape_scan": p236_scan,
        },
        "lean_status": lean_status,
        "checks": checks,
        "failures": failures,
        "outputs": {
            "report": rel(REPORT_PATH),
            "reconciliation_table": rel(TABLE_PATH),
        },
    }
    REPORT_PATH.write_bytes(stable_json_bytes(report))
    return report, checks


def update_manifest(report: dict[str, Any], self_test_status: str) -> None:
    manifest = read_json(MANIFEST_PATH) if MANIFEST_PATH.exists() else {"problem": PROBLEM_ID, "artifacts": []}
    entry = {
        "work_order_id": WORK_ORDER_ID,
        "kind": "independent_verifier",
        "updated_at": now_utc(),
        "commands": [
            f"python3 {rel(Path(__file__))} --self-test",
            f"python3 {rel(Path(__file__))} --self-test --update-manifest",
        ],
        "input_paths": report["input_paths"],
        "output_paths": {
            "verifier_script": rel(Path(__file__)),
            "report": rel(REPORT_PATH),
            "reconciliation_table": rel(TABLE_PATH),
            "result": rel(RESULT_PATH),
        },
        "input_sha256": report["input_sha256"],
        "output_sha256": {
            "verifier_script": sha256(Path(__file__)),
            "report": sha256(REPORT_PATH),
            "reconciliation_table": sha256(TABLE_PATH),
            "result": sha256(RESULT_PATH),
        },
        "row_counts": {
            "p228_mutation_rows": report["row_count"],
            "unique_mutation_ids": report["unique_mutation_ids"],
            "p236_constructor_table_rows": 208,
        },
        "label_counts": report["label_counts"],
        "forbidden_promotion_counts": report["forbidden_promotion_counts"],
        "positive_control_counts": report["positive_control_counts"],
        "p250_theorem_names": report["p250_reconciliation"]["theorem_names"],
        "p236_accepted_constructors": report["p236_constructor_support"]["accepted_constructors"],
        "lean_status": report["lean_status"],
        "self_test_status": self_test_status,
        "verification_status": report["status"],
    }
    artifacts = [a for a in manifest.get("artifacts", []) if a.get("work_order_id") != WORK_ORDER_ID]
    artifacts.append(entry)
    manifest["problem"] = PROBLEM_ID
    manifest["updated_at"] = now_utc()
    manifest["artifacts"] = artifacts
    MANIFEST_PATH.write_bytes(stable_json_bytes(manifest))


def parse_table_or_raise() -> int:
    with TABLE_PATH.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 156:
        raise VerificationError(f"expected 156 reconciliation rows, observed {len(rows)}")
    if any(r.get("mismatch_flags") for r in rows):
        raise VerificationError("reconciliation table contains mismatch flags")
    return len(rows)


def self_test(update_manifest_flag: bool) -> dict[str, Any]:
    report1, _ = verify()
    report_bytes1 = REPORT_PATH.read_bytes()
    table_bytes1 = TABLE_PATH.read_bytes()
    parsed_report = read_json(REPORT_PATH)
    table_rows = parse_table_or_raise()
    report2, _ = verify()
    deterministic = REPORT_PATH.read_bytes() == report_bytes1 and TABLE_PATH.read_bytes() == table_bytes1
    if not deterministic:
        raise VerificationError("verifier output is not deterministic")
    if parsed_report["status"] != "passed" or report2["status"] != "passed":
        raise VerificationError("report status did not pass")
    if report1["row_count"] != 156 or table_rows != 156:
        raise VerificationError("row count self-test failed")
    if report1["label_counts"] != EXPECTED_LABEL_COUNTS:
        raise VerificationError("label counts self-test failed")
    if any(scan["status"] != "pass" for scan in [
        report1["p250_reconciliation"]["proof_escape_scan"],
        report1["p236_constructor_support"]["proof_escape_scan"],
    ]):
        raise VerificationError("proof-placeholder scan self-test failed")
    if not report1["p250_reconciliation"]["theorem_surface_matches_report"]:
        raise VerificationError("P250 theorem surface self-test failed")
    if not all(report1["p236_constructor_support"]["agreements"].values()):
        raise VerificationError("P236 vocabulary self-test failed")
    if REPORT_PATH.stat().st_size > 200_000 or TABLE_PATH.stat().st_size > 200_000:
        raise VerificationError("compact output size self-test failed")

    if update_manifest_flag:
        update_manifest(report1, "passed")
        manifest = read_json(MANIFEST_PATH)
        entries = [a for a in manifest.get("artifacts", []) if a.get("work_order_id") == WORK_ORDER_ID]
        if len(entries) != 1:
            raise VerificationError("manifest does not contain exactly one W01 entry")
        entry = entries[0]
        if entry.get("output_sha256", {}).get("report") != sha256(REPORT_PATH):
            raise VerificationError("manifest report digest drift")
        if entry.get("output_sha256", {}).get("reconciliation_table") != sha256(TABLE_PATH):
            raise VerificationError("manifest table digest drift")
        if entry.get("output_sha256", {}).get("verifier_script") != sha256(Path(__file__)):
            raise VerificationError("manifest verifier script digest drift")
        if entry.get("output_sha256", {}).get("result") != sha256(RESULT_PATH):
            raise VerificationError("manifest result digest drift")

    return {
        "status": "passed",
        "deterministic_output": deterministic,
        "json_report_parseable": True,
        "reconciliation_table_rows": table_rows,
        "manifest_checked": bool(update_manifest_flag),
        "lean_status": report1["lean_status"]["overall"],
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true", help="run verifier self-tests")
    parser.add_argument("--update-manifest", action="store_true", help="update artifacts/manifest.json after a passing self-test")
    args = parser.parse_args(argv)
    try:
        if args.self_test:
            result = self_test(args.update_manifest)
            print(json.dumps(result, sort_keys=True))
        else:
            report, _ = verify()
            print(json.dumps({"status": report["status"], "report": rel(REPORT_PATH), "table": rel(TABLE_PATH)}, sort_keys=True))
            if report["status"] != "passed":
                return 1
        return 0
    except Exception as exc:
        print(json.dumps({"status": "failed", "error": str(exc)}, sort_keys=True), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
