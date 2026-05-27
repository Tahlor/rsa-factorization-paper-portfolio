#!/usr/bin/env python3
"""Deterministic P257 witness/payload minimality replay.

This checker is intentionally standard-library only. It verifies predecessor
counters, maps P243 mutation rows into the closed P257 vocabulary, checks the
Std-only Lean guard when Lean is available, and can update the P257 manifest.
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
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
PROBLEM = ROOT / "problem_257_coppersmith_witness_payload_minimality_lean_guard"
WORKSTREAM = PROBLEM / "workstreams" / "P257-W01-coppersmith-witness-payload-minimality-lean-guard"
REPORT_PATH = WORKSTREAM / "p257_coppersmith_witness_payload_minimality_report.json"
TABLE_PATH = WORKSTREAM / "p257_mapped_label_table.csv"
LEAN_PATH = WORKSTREAM / "P257CoppersmithWitnessPayloadMinimalityGuard.lean"
RESULT_PATH = WORKSTREAM / "RESULT.md"
MANIFEST_PATH = PROBLEM / "artifacts" / "manifest.json"

P168_REPORT = ROOT / "problem_168_coppersmith_no_leak_rewrite_normal_form/workstreams/P168-W01-coppersmith-no-leak-normal-form-replay/no_leak_normal_form_report.json"
P176_REPORT = ROOT / "problem_176_coppersmith_witness_support_minimality_matrix/workstreams/P176-W01-coppersmith-witness-support-minimality-matrix/coppersmith_witness_support_minimality_report.json"
P192_REPORT = ROOT / "problem_192_coppersmith_no_leak_witness_denial_lean_ladder/workstreams/P192-W01-no-leak-witness-denial-lean-ladder/p192_no_leak_witness_denial_report.json"
P192_LEAN = ROOT / "problem_192_coppersmith_no_leak_witness_denial_lean_ladder/workstreams/P192-W01-no-leak-witness-denial-lean-ladder/P192NoLeakWitnessDenialLadder.lean"
P243_REPORT = ROOT / "problem_243_coppersmith_witness_payload_deletion_controls/workstreams/P243-W01-witness-payload-deletion-controls/p243_witness_payload_deletion_report.json"
P243_CSV = ROOT / "problem_243_coppersmith_witness_payload_deletion_controls/workstreams/P243-W01-witness-payload-deletion-controls/p243_witness_payload_deletion_mutations.csv"

VOCABULARY = [
    "no_leak_rewrite_only",
    "template_source_declared",
    "monomial_budget_only",
    "witness_source_declared",
    "explicit_witness_deleted",
    "endpoint_payload_deleted",
    "endpoint_certificate_present",
    "root_recovery_ready",
    "unsupported_coppersmith_public_claim",
]

REQUIRED_CSV_COLUMNS = [
    "mutation_id",
    "source_problem",
    "source_row_id",
    "join_key",
    "original_constructor",
    "deletion_label",
    "mutation_kind",
    "witness_present",
    "endpoint_payload_present",
    "endpoint_certificate_present",
    "endpoint_ready",
    "root_recovery_ready",
    "final_verdict",
    "reason_code",
    "unsupported_public_claim",
    "evidence_paths",
]

THEOREM_NAMES = [
    "P257.no_leak_rewrite_only_denied_endpoint",
    "P257.no_leak_rewrite_only_denied_root",
    "P257.template_source_declared_denied_endpoint",
    "P257.template_source_declared_denied_root",
    "P257.monomial_budget_only_denied_endpoint",
    "P257.monomial_budget_only_denied_root",
    "P257.witness_source_declared_denied_endpoint",
    "P257.witness_source_declared_denied_root",
    "P257.explicit_witness_deleted_denied_endpoint",
    "P257.explicit_witness_deleted_denied_root",
    "P257.endpoint_payload_deleted_denied_endpoint",
    "P257.endpoint_payload_deleted_denied_root",
    "P257.unsupported_coppersmith_public_claim_denied_endpoint",
    "P257.unsupported_coppersmith_public_claim_denied_root",
    "P257.denied_standalone_label_not_endpoint_evidence",
    "P257.denied_standalone_label_not_root_recovery_evidence",
    "P257.endpoint_evidence_requires_endpoint_certificate",
    "P257.endpoint_evidence_requires_root_recovery_witness",
    "P257.root_recovery_evidence_requires_endpoint_certificate",
    "P257.root_recovery_evidence_requires_root_recovery_witness",
    "P257.endpoint_evidence_allowed_iff_both_retained",
    "P257.root_recovery_evidence_allowed_iff_both_retained",
]


class CheckError(RuntimeError):
    pass


def rel(path: Path) -> str:
    return path.resolve().relative_to(ROOT).as_posix()


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def load_json(path: Path) -> Any:
    if not path.exists():
        raise CheckError(f"missing JSON input: {rel(path)}")
    try:
        with path.open("r", encoding="utf-8") as fh:
            return json.load(fh)
    except json.JSONDecodeError as exc:
        raise CheckError(f"invalid JSON input {rel(path)}: {exc}") from exc


def require_equal(name: str, observed: Any, expected: Any) -> dict[str, Any]:
    return {"observed": observed, "expected": expected, "pass": observed == expected}


def bool_text(value: str, column: str, mutation_id: str) -> bool:
    if value == "True":
        return True
    if value == "False":
        return False
    raise CheckError(f"invalid boolean in {column} for {mutation_id}: {value!r}")


def check_predecessors(p168: dict[str, Any], p176: dict[str, Any], p192: dict[str, Any], p243: dict[str, Any]) -> dict[str, Any]:
    checks = {
        "P168_emitted_rows": require_equal("P168_emitted_rows", p168["coverage"]["emitted_total_entries"], 243),
        "P168_total_root_recovery_ready_rows": require_equal("P168_total_root_recovery_ready_rows", p168["guard_counters"]["total_root_recovery_ready_rows"], 0),
        "P168_silent_drop_count": require_equal("P168_silent_drop_count", p168["guard_counters"]["silent_drop_count"], 0),
        "P168_inherited_drift": require_equal("P168_inherited_drift", p168["guard_counters"]["inherited_drift"], 0),
        "P176_emitted_rows": require_equal("P176_emitted_rows", p176["coverage"]["total_emitted_rows"], 644),
        "P176_p168_rows_inside": require_equal("P176_p168_rows_inside", p176["coverage"]["by_source"]["P168"]["emitted_rows"], 243),
        "P176_silent_drop_count": require_equal("P176_silent_drop_count", p176["guard_counters"]["silent_drop_count"], 0),
        "P176_inherited_drift": require_equal("P176_inherited_drift", p176["guard_counters"]["inherited_drift"], 0),
        "P176_total_endpoint_ready_rows": require_equal("P176_total_endpoint_ready_rows", p176["guard_counters"]["total_endpoint_ready_rows"], 0),
        "P192_emitted_rows": require_equal("P192_emitted_rows", p192["coverage"]["total_emitted_rows"], 644),
        "P192_silent_drop_count": require_equal("P192_silent_drop_count", p192["guard_counters"]["silent_drop_count"], 0),
        "P192_denied_constructor_promotions": require_equal("P192_denied_constructor_promotions", p192["guard_counters"]["denied_constructor_promotions"], 0),
        "P192_total_endpoint_ready_rows": require_equal("P192_total_endpoint_ready_rows", p192["guard_counters"]["total_endpoint_ready_rows"], 0),
        "P243_source_rows": require_equal("P243_source_rows", p243["total_source_rows"], 1531),
        "P243_source_rows_P168": require_equal("P243_source_rows_P168", p243["source_row_counts"]["P168"], 243),
        "P243_source_rows_P176": require_equal("P243_source_rows_P176", p243["source_row_counts"]["P176"], 644),
        "P243_source_rows_P192": require_equal("P243_source_rows_P192", p243["source_row_counts"]["P192"], 644),
        "P243_mutation_rows": require_equal("P243_mutation_rows", p243["mutation_row_count"], 4098),
        "P243_endpoint_ready_after_mutation": require_equal("P243_endpoint_ready_after_mutation", p243["mutation_counts"]["endpoint_ready_rows"], 0),
        "P243_root_recovery_ready_after_mutation": require_equal("P243_root_recovery_ready_after_mutation", p243["mutation_counts"]["root_recovery_ready_rows"], 0),
    }
    failed = [name for name, item in checks.items() if not item["pass"]]
    if failed:
        raise CheckError(f"predecessor counter drift: {', '.join(failed)}")
    return {"checks": checks, "pass": True}


def map_label(row: dict[str, str]) -> tuple[str, str]:
    label = row["deletion_label"]
    constructor = row["original_constructor"]
    if label in VOCABULARY:
        return label, "p243_label_direct"
    if "monomial_budget" in constructor:
        return "monomial_budget_only", "original_constructor_contains_monomial_budget"
    if "template_source" in constructor or "template_support" in constructor:
        return "template_source_declared", "original_constructor_contains_template_source"
    return "", "unmapped_label"


def read_mutations() -> list[dict[str, str]]:
    if not P243_CSV.exists():
        raise CheckError(f"missing CSV input: {rel(P243_CSV)}")
    with P243_CSV.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        if reader.fieldnames != REQUIRED_CSV_COLUMNS:
            raise CheckError(f"unexpected P243 CSV columns: {reader.fieldnames!r}")
        rows = list(reader)
    if len(rows) != 4098:
        raise CheckError(f"expected 4098 P243 mutation rows, observed {len(rows)}")
    seen: set[str] = set()
    for row in rows:
        mutation_id = row["mutation_id"]
        if not mutation_id or mutation_id in seen:
            raise CheckError(f"missing or duplicate mutation_id: {mutation_id!r}")
        seen.add(mutation_id)
        if not row["source_row_id"]:
            raise CheckError(f"absent stable source_row_id for {mutation_id}")
        if not row["deletion_label"]:
            raise CheckError(f"absent deletion/control label for {mutation_id}")
        for column in [
            "witness_present",
            "endpoint_payload_present",
            "endpoint_certificate_present",
            "endpoint_ready",
            "root_recovery_ready",
            "unsupported_public_claim",
        ]:
            bool_text(row[column], column, mutation_id)
        if not row["evidence_paths"]:
            raise CheckError(f"absent evidence paths for {mutation_id}")
    return rows


def build_outputs(rows: list[dict[str, str]], lean_status: dict[str, Any], predecessor_checks: dict[str, Any]) -> dict[str, Any]:
    mapped_rows: list[dict[str, str]] = []
    counts: dict[str, Counter[str]] = {
        "by_source_problem": Counter(),
        "by_original_constructor": Counter(),
        "by_p243_deletion_label": Counter(),
        "by_p257_mapped_label": Counter({label: 0 for label in VOCABULARY}),
        "by_final_verdict": Counter(),
        "by_reason_code": Counter(),
        "by_witness_present_status": Counter(),
        "by_endpoint_payload_status": Counter(),
        "by_endpoint_certificate_status": Counter(),
        "by_endpoint_ready_status": Counter(),
        "by_root_recovery_ready_status": Counter(),
    }
    unmapped = 0
    unsupported_promotions = 0
    ready_without_both = 0
    for row in rows:
        mapped_label, map_reason = map_label(row)
        if not mapped_label:
            unmapped += 1
        endpoint_ready = bool_text(row["endpoint_ready"], "endpoint_ready", row["mutation_id"])
        root_ready = bool_text(row["root_recovery_ready"], "root_recovery_ready", row["mutation_id"])
        cert_present = bool_text(row["endpoint_certificate_present"], "endpoint_certificate_present", row["mutation_id"])
        if mapped_label == "unsupported_coppersmith_public_claim" and (endpoint_ready or root_ready):
            unsupported_promotions += 1
        if (endpoint_ready or root_ready) and not (cert_present and root_ready):
            ready_without_both += 1
        compact = {
            "mutation_id": row["mutation_id"],
            "source_problem": row["source_problem"],
            "source_row_id": row["source_row_id"],
            "join_key": row["join_key"],
            "original_constructor": row["original_constructor"],
            "p243_deletion_label": row["deletion_label"],
            "p257_mapped_label": mapped_label,
            "map_reason": map_reason,
            "final_verdict": row["final_verdict"],
            "reason_code": row["reason_code"],
            "witness_present": row["witness_present"],
            "endpoint_payload_present": row["endpoint_payload_present"],
            "endpoint_certificate_present": row["endpoint_certificate_present"],
            "endpoint_ready": row["endpoint_ready"],
            "root_recovery_ready": row["root_recovery_ready"],
        }
        mapped_rows.append(compact)
        counts["by_source_problem"][row["source_problem"]] += 1
        counts["by_original_constructor"][row["original_constructor"]] += 1
        counts["by_p243_deletion_label"][row["deletion_label"]] += 1
        counts["by_p257_mapped_label"][mapped_label] += 1
        counts["by_final_verdict"][row["final_verdict"]] += 1
        counts["by_reason_code"][row["reason_code"]] += 1
        counts["by_witness_present_status"][row["witness_present"]] += 1
        counts["by_endpoint_payload_status"][row["endpoint_payload_present"]] += 1
        counts["by_endpoint_certificate_status"][row["endpoint_certificate_present"]] += 1
        counts["by_endpoint_ready_status"][row["endpoint_ready"]] += 1
        counts["by_root_recovery_ready_status"][row["root_recovery_ready"]] += 1

    if unmapped:
        raise CheckError(f"unmapped P257 labels: {unmapped}")
    if unsupported_promotions:
        raise CheckError(f"unsupported-label promotions: {unsupported_promotions}")
    if ready_without_both:
        raise CheckError(f"ready row without both retained certificate and root witness: {ready_without_both}")

    with TABLE_PATH.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(mapped_rows[0].keys()))
        writer.writeheader()
        writer.writerows(mapped_rows)

    report = {
        "schema_version": "p257_coppersmith_witness_payload_minimality_guard_v1",
        "problem_id": "problem_257",
        "artifact": "P257-W01-coppersmith-witness-payload-minimality-lean-guard",
        "deterministic_replay": True,
        "claim_boundary": "Finite Coppersmith witness/payload minimality guard over named local P168/P176/P192/P243 artifacts only. No public-N factor recovery, hidden leakage, Coppersmith execution, lattice reduction, GNFS relevance, asymptotic speed-up, GPU/remote compute, paid API, private credential, bounty, leaderboard result, or practical RSA break is asserted.",
        "input_paths": {
            "P168_report": rel(P168_REPORT),
            "P176_report": rel(P176_REPORT),
            "P192_report": rel(P192_REPORT),
            "P192_lean": rel(P192_LEAN),
            "P243_report": rel(P243_REPORT),
            "P243_mutation_csv": rel(P243_CSV),
        },
        "outputs": {
            "checker_script": rel(Path(__file__)),
            "json_report": rel(REPORT_PATH),
            "mapped_label_table_csv": rel(TABLE_PATH),
            "lean_file": rel(LEAN_PATH),
            "result": rel(RESULT_PATH),
        },
        "required_vocabulary": VOCABULARY,
        "predecessor_checks": predecessor_checks,
        "row_count": len(rows),
        "mapped_label_counts": {name: dict(counter) for name, counter in counts.items()},
        "unmapped_label_count": unmapped,
        "zero_promotion_counters": {
            "unsupported_label_promotions": unsupported_promotions,
            "endpoint_ready_rows_after_mapping": counts["by_endpoint_ready_status"].get("True", 0),
            "root_recovery_ready_rows_after_mapping": counts["by_root_recovery_ready_status"].get("True", 0),
            "ready_rows_without_both_retained_endpoint_certificate_and_root_witness": ready_without_both,
        },
        "lean": lean_status,
        "self_test": {
            "status": "pass" if lean_status["proof_status"] == "pass" else "blocked",
            "checks": [
                "P168/P176/P192/P243 JSON parsed",
                "P243 mutation CSV parsed with stable row identities and evidence paths",
                "exact predecessor counters matched",
                "required P257 vocabulary present",
                "zero unmapped labels",
                "zero inherited drift and silent drops",
                "zero unsupported-label promotions",
                "Lean guard checked and placeholder scan passed",
            ],
        },
    }
    with REPORT_PATH.open("w", encoding="utf-8") as fh:
        json.dump(report, fh, indent=2, sort_keys=True)
        fh.write("\n")
    return report


def check_lean() -> dict[str, Any]:
    source = LEAN_PATH.read_text(encoding="utf-8")
    blocked_terms = ["so" + "rry", "ad" + "mit", "ax" + "iom", "un" + "safe"]
    hits = sorted(set(re.findall(r"\b(?:" + "|".join(blocked_terms) + r")\b", source)))
    lean = shutil.which("lean")
    result = {
        "available": bool(lean),
        "path": rel(LEAN_PATH),
        "command": f"lean {rel(LEAN_PATH)}",
        "imports": ["Std"],
        "placeholder_hits": hits,
        "proof_status": "not_run",
        "stdout": "",
        "stderr": "",
        "theorem_names": THEOREM_NAMES,
    }
    if hits:
        result["proof_status"] = "blocked"
        result["stderr"] = f"placeholder or forbidden Lean token present: {hits}"
        return result
    if not lean:
        result["proof_status"] = "blocked"
        result["stderr"] = "lean executable not found"
        return result
    proc = subprocess.run([lean, str(LEAN_PATH)], cwd=ROOT, text=True, capture_output=True, check=False)
    result["stdout"] = proc.stdout
    result["stderr"] = proc.stderr
    result["proof_status"] = "pass" if proc.returncode == 0 else "fail"
    return result


def check_workstream_forbidden_tokens() -> dict[str, Any]:
    blocked_terms = ["so" + "rry", "ad" + "mit", "ax" + "iom", "un" + "safe"]
    pattern = re.compile(r"\b(?:" + "|".join(blocked_terms) + r")\b")
    hits: list[dict[str, Any]] = []
    for path in sorted(WORKSTREAM.iterdir()):
        if not path.is_file():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for line_number, line in enumerate(text.splitlines(), start=1):
            if pattern.search(line):
                hits.append({"path": rel(path), "line": line_number})
    return {"pass": not hits, "hits": hits}


def update_manifest(report: dict[str, Any], command_line: str) -> None:
    manifest = load_json(MANIFEST_PATH) if MANIFEST_PATH.exists() else {"problem": "problem_257", "artifacts": []}
    files = [
        Path(path)
        for path in [
            P168_REPORT,
            P176_REPORT,
            P192_REPORT,
            P192_LEAN,
            P243_REPORT,
            P243_CSV,
            Path(__file__),
            REPORT_PATH,
            TABLE_PATH,
            LEAN_PATH,
            RESULT_PATH,
        ]
    ]
    entry = {
        "id": "P257-W01-coppersmith-witness-payload-minimality-lean-guard",
        "type": "replay_plus_std_only_lean_guard",
        "work_order": "P257-W01-coppersmith-witness-payload-minimality-lean-guard",
        "input_paths": report["input_paths"],
        "output_paths": report["outputs"],
        "command_lines": [
            f"python3 {rel(Path(__file__))} --self-test",
            command_line,
            f"lean {rel(LEAN_PATH)}",
        ],
        "sha256": {rel(path): sha256(path) for path in files},
        "predecessor_coverage_counts": report["predecessor_checks"]["checks"],
        "label_counts": report["mapped_label_counts"],
        "zero_promotion_counters": report["zero_promotion_counters"],
        "lean_theorem_names": report["lean"]["theorem_names"],
        "lean_blocker": "" if report["lean"]["proof_status"] == "pass" else report["lean"]["stderr"],
        "self_test_status": report["self_test"]["status"],
    }
    artifacts = [item for item in manifest.get("artifacts", []) if item.get("id") != entry["id"]]
    artifacts.append(entry)
    manifest["artifacts"] = artifacts
    manifest["problem"] = "problem_257"
    with MANIFEST_PATH.open("w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=2, sort_keys=True)
        fh.write("\n")


def verify_manifest_consistency(report: dict[str, Any]) -> bool:
    if not MANIFEST_PATH.exists():
        return True
    manifest = load_json(MANIFEST_PATH)
    entry = next((item for item in manifest.get("artifacts", []) if item.get("id") == "P257-W01-coppersmith-witness-payload-minimality-lean-guard"), None)
    if entry is None:
        return True
    for path_text, digest in entry.get("sha256", {}).items():
        path = ROOT / path_text
        if not path.exists() or sha256(path) != digest:
            return False
    return entry.get("self_test_status") == report["self_test"]["status"]


def run(update_manifest_flag: bool) -> dict[str, Any]:
    p168 = load_json(P168_REPORT)
    p176 = load_json(P176_REPORT)
    p192 = load_json(P192_REPORT)
    p243 = load_json(P243_REPORT)
    predecessor_checks = check_predecessors(p168, p176, p192, p243)
    rows = read_mutations()
    lean_status = check_lean()
    if lean_status["proof_status"] != "pass":
        raise CheckError(f"Lean guard did not pass: {lean_status['stderr']}")
    forbidden_token_scan = check_workstream_forbidden_tokens()
    if not forbidden_token_scan["pass"]:
        raise CheckError(f"forbidden token scan failed: {forbidden_token_scan['hits']}")
    report = build_outputs(rows, lean_status, predecessor_checks)
    report["forbidden_token_scan"] = forbidden_token_scan
    with REPORT_PATH.open("w", encoding="utf-8") as fh:
        json.dump(report, fh, indent=2, sort_keys=True)
        fh.write("\n")
    if update_manifest_flag:
        update_manifest(report, f"python3 {rel(Path(__file__))} --self-test --update-manifest")
        report = load_json(REPORT_PATH)
    if not verify_manifest_consistency(report):
        raise CheckError("manifest consistency check failed")
    return report


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true", help="run all fail-closed checks")
    parser.add_argument("--update-manifest", action="store_true", help="update P257 artifact manifest")
    args = parser.parse_args(argv)
    try:
        report = run(args.update_manifest)
    except CheckError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    if args.self_test:
        print(json.dumps({
            "status": report["self_test"]["status"],
            "row_count": report["row_count"],
            "unmapped_label_count": report["unmapped_label_count"],
            "lean_proof_status": report["lean"]["proof_status"],
        }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
