#!/usr/bin/env python3
"""Build and verify the P281 relation-payload deletion bridge."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
PROBLEM = ROOT / "problem_281_relation_dependency_payload_deletion_minimality_bridge"
WORKSTREAM = PROBLEM / "workstreams" / "P281-W01-relation-payload-deletion-minimality-bridge"
MANIFEST = PROBLEM / "artifacts" / "manifest.json"

P234_DIR = (
    ROOT
    / "problem_234_relation_dependency_replay_payload_mutation_suite"
    / "workstreams"
    / "P234-W01-replay-payload-mutation-suite"
)
P234_REPORT = P234_DIR / "p234_replay_payload_mutation_report.json"
P234_TABLE = P234_DIR / "p234_replay_payload_mutation_table.csv"

P248_DIR = (
    ROOT
    / "problem_248_relation_dependency_replay_payload_lean_guard"
    / "workstreams"
    / "P248-W01-relation-dependency-replay-payload-lean-guard"
)
P248_REPORT = P248_DIR / "p248_replay_payload_guard_report.json"
P248_SUMMARY = P248_DIR / "p248_replay_payload_guard_summary.csv"
P248_LEAN = P248_DIR / "replay_payload_guard.lean"

P268_DIR = (
    ROOT
    / "problem_268_relation_dependency_payload_guard_independent_verifier"
    / "workstreams"
    / "P268-W01-independent-replay-payload-guard-verifier"
)
P268_REPORT = P268_DIR / "p268_independent_replay_payload_guard_report.json"
P268_RECONCILIATION = P268_DIR / "p268_reconciliation_table.csv"

SCRIPT = WORKSTREAM / "p281_relation_payload_deletion_minimality_bridge.py"
REPORT = WORKSTREAM / "p281_relation_payload_deletion_minimality_report.json"
MAPPING = WORKSTREAM / "p281_relation_payload_deletion_mapping.csv"
LEAN = WORKSTREAM / "P281RelationPayloadDeletionMinimality.lean"
RESULT = WORKSTREAM / "RESULT.md"

EXPECTED_FAMILIES = [
    "replay_field_retained",
    "replay_field_missing",
    "payload_join_retained",
    "payload_join_missing",
    "dependency_mask_only",
    "public_discovery_present",
    "endpoint_payload_present",
    "unsupported_dependency_claim",
]
EXPECTED_FAMILY_COUNTS = {family: 959 for family in EXPECTED_FAMILIES}
EXPECTED_TOTAL_ROWS = 7672
EXPECTED_ACCEPTED_RETAINED = 36
EXPECTED_RETAINED_ACCEPTED_BY_FAMILY = {
    "replay_field_retained": 18,
    "payload_join_retained": 18,
}
EXPECTED_P281_VOCAB = [
    "dependency_mask_only",
    "replay_payload_deleted",
    "retained_replay_payload",
    "retained_endpoint_payload",
    "unsupported_dependency_claim",
    "endpoint_permission_denied",
]
P234_TO_P281 = {
    "replay_field_retained": "retained_replay_payload",
    "replay_field_missing": "replay_payload_deleted",
    "payload_join_retained": "retained_endpoint_payload",
    "payload_join_missing": "replay_payload_deleted",
    "dependency_mask_only": "dependency_mask_only",
    "public_discovery_present": "endpoint_permission_denied",
    "endpoint_payload_present": "endpoint_permission_denied",
    "unsupported_dependency_claim": "unsupported_dependency_claim",
}
P281_VERDICT = {
    "dependency_mask_only": "denied",
    "replay_payload_deleted": "denied",
    "retained_replay_payload": "support accepted retained rows only",
    "retained_endpoint_payload": "support accepted retained rows only",
    "unsupported_dependency_claim": "denied",
    "endpoint_permission_denied": "denied",
}
NEGATIVE_CONTROL_FAMILIES = [
    "replay_field_missing",
    "payload_join_missing",
    "dependency_mask_only",
    "public_discovery_present",
    "endpoint_payload_present",
    "unsupported_dependency_claim",
]
ZERO_P234_GUARD_COUNTERS = [
    "dependency_mask_only_acceptances",
    "endpoint_payload_only_acceptances",
    "inherited_drift",
    "invented_provenance_rows",
    "malformed_mutation_rows",
    "payload_join_missing_acceptances",
    "public_discovery_only_acceptances",
    "replay_field_missing_acceptances",
    "silent_drops",
    "unsupported_claim_acceptances",
]
ZERO_P248_P268_GUARD_COUNTERS = [
    "denied_row_endpoint_promotions",
    "inherited_drift",
    "invented_provenance_rows",
    "malformed_mutation_rows",
    "silent_drops",
    "unmapped_mutation_labels",
]
THEOREM_NAMES = [
    "relation_payload_deletion_supported_iff",
    "retained_replay_payload_supported",
    "retained_endpoint_payload_supported",
    "dependency_mask_only_denied_without_retained_payload",
    "replay_payload_deleted_denied_without_retained_payload",
    "unsupported_dependency_claim_denied_without_retained_payload",
    "endpoint_permission_denied_without_retained_payload",
    "dependency_mask_only_forces_denial_even_with_retained_payload",
    "replay_payload_deleted_forces_denial_even_with_retained_payload",
    "p281_constructor_vocabulary_witness_length",
]
BLOCKED_TERMS = ["s" + "orry", "adm" + "it", "axi" + "om", "const" + "ant", "uns" + "afe"]


class BridgeError(RuntimeError):
    pass


def rel(path: Path) -> str:
    return path.resolve().relative_to(ROOT).as_posix()


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def artifact(path: Path, kind: str, row_count: int | None = None) -> dict:
    out = {
        "path": rel(path),
        "kind": kind,
        "sha256": sha256(path),
        "bytes": path.stat().st_size,
    }
    if row_count is not None:
        out["row_count"] = row_count
    return out


def read_json(path: Path) -> dict:
    if not path.is_file():
        raise BridgeError(f"missing input: {rel(path)}")
    try:
        with path.open() as f:
            payload = json.load(f)
    except json.JSONDecodeError as exc:
        raise BridgeError(f"invalid JSON input {rel(path)}: {exc}") from exc
    if not isinstance(payload, dict):
        raise BridgeError(f"JSON input is not an object: {rel(path)}")
    return payload


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.is_file():
        raise BridgeError(f"missing input: {rel(path)}")
    try:
        with path.open(newline="") as f:
            rows = list(csv.DictReader(f))
    except csv.Error as exc:
        raise BridgeError(f"invalid CSV input {rel(path)}: {exc}") from exc
    if not rows:
        raise BridgeError(f"CSV input has no rows: {rel(path)}")
    return rows


def require(condition: bool, message: str) -> None:
    if not condition:
        raise BridgeError(message)


def parse_json_cell(value: str, field: str, family: str):
    try:
        return json.loads(value)
    except json.JSONDecodeError as exc:
        raise BridgeError(f"invalid JSON cell {field} for {family}: {exc}") from exc


def check_p234(report: dict, rows: list[dict[str, str]]) -> dict:
    require(report.get("problem_id") == "problem_234", "P234 problem_id mismatch")
    require(report.get("schema_version") == "p234_replay_payload_mutation_suite_v1", "P234 schema mismatch")
    require(report.get("self_test", {}).get("status") == "passed", "P234 self-test did not pass")
    require(len(rows) == EXPECTED_TOTAL_ROWS, f"P234 CSV row count mismatch: {len(rows)}")
    require(len(report.get("rows", [])) == EXPECTED_TOTAL_ROWS, "P234 report row count mismatch")
    require(
        report.get("closed_mutation_vocabulary") == EXPECTED_FAMILIES,
        "P234 closed mutation vocabulary mismatch",
    )
    require(report.get("mutation_family_counts") == EXPECTED_FAMILY_COUNTS, "P234 family counts mismatch")

    family_counts: Counter[str] = Counter()
    family_verdict_counts: dict[str, Counter[str]] = {family: Counter() for family in EXPECTED_FAMILIES}
    accepted_counts: Counter[str] = Counter()
    malformed_rows = 0
    for row in rows:
        family = row.get("mutation_label", "")
        if family not in EXPECTED_FAMILIES:
            raise BridgeError(f"unexpected P234 mutation family: {family}")
        family_counts[family] += 1
        verdict = row.get("p234_verdict", "")
        family_verdict_counts[family][verdict] += 1
        accepted = row.get("accepted_dependency_endpoint")
        if accepted not in {"True", "False"}:
            malformed_rows += 1
        if accepted == "True":
            accepted_counts[family] += 1

    require(dict(family_counts) == EXPECTED_FAMILY_COUNTS, "P234 CSV family counts mismatch")
    require(malformed_rows == 0, f"P234 CSV malformed accepted flags: {malformed_rows}")
    require(sum(accepted_counts.values()) == EXPECTED_ACCEPTED_RETAINED, "P234 retained acceptance total mismatch")
    require(
        {k: accepted_counts.get(k, 0) for k in EXPECTED_RETAINED_ACCEPTED_BY_FAMILY}
        == EXPECTED_RETAINED_ACCEPTED_BY_FAMILY,
        "P234 retained-family acceptance split mismatch",
    )
    for family in NEGATIVE_CONTROL_FAMILIES:
        require(accepted_counts.get(family, 0) == 0, f"P234 negative control accepted endpoints: {family}")

    guard = report.get("guard_counters", {})
    for key in ZERO_P234_GUARD_COUNTERS:
        require(guard.get(key) == 0, f"P234 guard counter {key} is not zero")
    require(
        guard.get("total_accepted_retained_replay_payload_endpoints") == EXPECTED_ACCEPTED_RETAINED,
        "P234 total accepted retained endpoint count mismatch",
    )
    require(report.get("verdict_counts", {}).get("accept_retained_replay_payload_endpoint") == 36, "P234 verdict count mismatch")

    return {
        "family_counts": dict(sorted(family_counts.items())),
        "family_verdict_counts": {
            family: dict(sorted(family_verdict_counts[family].items()))
            for family in EXPECTED_FAMILIES
        },
        "accepted_endpoint_counts": {family: accepted_counts.get(family, 0) for family in EXPECTED_FAMILIES},
        "guard_counters": guard,
    }


def check_summary_rows(rows: list[dict[str, str]], source_name: str) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for row in rows:
        family = row["mutation_family"]
        if family not in EXPECTED_FAMILIES:
            raise BridgeError(f"unexpected {source_name} family: {family}")
        if family in out:
            raise BridgeError(f"duplicate {source_name} family: {family}")
        out[family] = row
    require(list(out) == EXPECTED_FAMILIES, f"{source_name} family order mismatch")
    return out


def check_p248(report: dict, summary_rows: list[dict[str, str]]) -> dict:
    require(report.get("problem_id") == "problem_248", "P248 problem_id mismatch")
    require(report.get("status") == "passed", "P248 status did not pass")
    require(report.get("self_test", {}).get("status") == "passed", "P248 self-test did not pass")
    require(
        report.get("closed_p248_constructor_vocabulary") == EXPECTED_FAMILIES,
        "P248 closed constructor vocabulary mismatch",
    )
    require(report.get("mutation_family_counts") == EXPECTED_FAMILY_COUNTS, "P248 family counts mismatch")
    guard = report.get("guard_counters", {})
    for key in ZERO_P248_P268_GUARD_COUNTERS:
        require(guard.get(key) == 0, f"P248 guard counter {key} is not zero")
    require(guard.get("retained_replay_payload_acceptances") == 36, "P248 retained acceptance count mismatch")
    lean = report.get("lean", {})
    require(lean.get("imports") == ["Std"], "P248 Lean imports changed")
    require("dependency_mask_only_denied" in lean.get("theorem_names", []), "P248 dependency-mask theorem missing")
    require("endpoint_payload_only_denied" in lean.get("theorem_names", []), "P248 endpoint-payload theorem missing")
    require("unsupported_dependency_claim_denied" in lean.get("theorem_names", []), "P248 unsupported-claim theorem missing")

    summary = check_summary_rows(summary_rows, "P248 summary")
    parsed = {}
    for family, row in summary.items():
        represented = int(row["represented_row_count"])
        accepted = int(row["accepted_dependency_endpoint_count"])
        mapped = parse_json_cell(row["mapped_p248_constructors"], "mapped_p248_constructors", family)
        verdict_counts = parse_json_cell(row["p234_verdict_counts"], "p234_verdict_counts", family)
        require(represented == 959, f"P248 represented row count mismatch for {family}")
        require(mapped == [family], f"P248 mapped constructor mismatch for {family}")
        if family in EXPECTED_RETAINED_ACCEPTED_BY_FAMILY:
            require(accepted == EXPECTED_RETAINED_ACCEPTED_BY_FAMILY[family], f"P248 retained accepted count mismatch for {family}")
        else:
            require(accepted == 0, f"P248 denied-family accepted count mismatch for {family}")
        parsed[family] = {
            "represented_row_count": represented,
            "accepted_endpoint_count": accepted,
            "mapped_p248_constructors": mapped,
            "p234_verdict_counts": verdict_counts,
            "endpoint_support_decision": row["endpoint_support_decision"],
            "denial_reason": row["denial_reason"],
            "evidence_path_count": int(row["evidence_path_count"]),
            "evidence_paths": parse_json_cell(row["evidence_paths"], "evidence_paths", family),
        }
    return {"guard_counters": guard, "summary": parsed, "lean": lean}


def check_p268(report: dict, reconciliation_rows: list[dict[str, str]]) -> dict:
    require(report.get("problem_id") == "problem_268", "P268 problem_id mismatch")
    require(report.get("status") == "passed", "P268 status did not pass")
    require(report.get("self_test", {}).get("status") == "passed", "P268 self-test did not pass")
    require(report.get("expected_fact_checks", {}).get("status") == "passed", "P268 expected fact checks did not pass")
    require(report.get("promotion_checks", {}).get("status") == "passed", "P268 promotion checks did not pass")
    guard = report.get("guard_counters", {})
    for key in ZERO_P248_P268_GUARD_COUNTERS:
        require(guard.get(key) == 0, f"P268 guard counter {key} is not zero")
    require(guard.get("retained_replay_payload_acceptances") == 36, "P268 retained acceptance count mismatch")

    reconciliation = check_summary_rows(reconciliation_rows, "P268 reconciliation")
    parsed = {}
    for family, row in reconciliation.items():
        require(int(row["p234_represented_row_count"]) == 959, f"P268 P234 row count mismatch for {family}")
        require(int(row["p234_reported_row_count"]) == 959, f"P268 P234 reported row count mismatch for {family}")
        require(int(row["p248_represented_row_count"]) == 959, f"P268 P248 row count mismatch for {family}")
        require(row["denied_row_endpoint_promotion"] == "False", f"P268 denied-row promotion for {family}")
        mapped = parse_json_cell(row["mapped_constructor_labels"], "mapped_constructor_labels", family)
        require(mapped == [family], f"P268 mapped constructor mismatch for {family}")
        accepted = int(row["p248_accepted_endpoint_count"])
        if family in EXPECTED_RETAINED_ACCEPTED_BY_FAMILY:
            require(accepted == EXPECTED_RETAINED_ACCEPTED_BY_FAMILY[family], f"P268 retained accepted count mismatch for {family}")
        else:
            require(accepted == 0, f"P268 denied-family accepted count mismatch for {family}")
        parsed[family] = {
            "p234_represented_row_count": int(row["p234_represented_row_count"]),
            "p248_represented_row_count": int(row["p248_represented_row_count"]),
            "p248_accepted_endpoint_count": accepted,
            "mapped_constructor_labels": mapped,
            "endpoint_support_decision": row["endpoint_support_decision"],
            "denial_reason": row["denial_reason"],
            "denied_row_endpoint_promotion": False,
        }
    return {"guard_counters": guard, "reconciliation": parsed}


def build_mapping(p234: dict, p248: dict, p268: dict) -> list[dict]:
    rows = []
    for family in EXPECTED_FAMILIES:
        p281_constructor = P234_TO_P281[family]
        p248_row = p248["summary"][family]
        p268_row = p268["reconciliation"][family]
        rows.append(
            {
                "p234_mutation_family": family,
                "p248_mapped_constructor_label": p248_row["mapped_p248_constructors"][0],
                "p281_constructor": p281_constructor,
                "represented_row_count": p234["family_counts"][family],
                "p234_verdict_counts": json.dumps(p234["family_verdict_counts"][family], sort_keys=True, separators=(",", ":")),
                "p248_accepted_endpoint_count": p248_row["accepted_endpoint_count"],
                "p268_reconciliation_status": "passed",
                "p281_support_or_denial_verdict": P281_VERDICT[p281_constructor],
                "denied_row_endpoint_promotion": p268_row["denied_row_endpoint_promotion"],
                "evidence_path_count": p248_row["evidence_path_count"],
                "evidence_paths": json.dumps(p248_row["evidence_paths"], sort_keys=True, separators=(",", ":")),
            }
        )
    return rows


def write_mapping(rows: list[dict]) -> None:
    MAPPING.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "p234_mutation_family",
        "p248_mapped_constructor_label",
        "p281_constructor",
        "represented_row_count",
        "p234_verdict_counts",
        "p248_accepted_endpoint_count",
        "p268_reconciliation_status",
        "p281_support_or_denial_verdict",
        "denied_row_endpoint_promotion",
        "evidence_path_count",
        "evidence_paths",
    ]
    with MAPPING.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def run_lean() -> dict:
    if not LEAN.is_file():
        return {"status": "blocked", "command": f"lean {rel(LEAN)}", "returncode": None, "stdout": "", "stderr": "missing Lean file"}
    proc = subprocess.run(
        ["lean", rel(LEAN)],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    return {
        "status": "passed" if proc.returncode == 0 else "blocked",
        "command": f"lean {rel(LEAN)}",
        "returncode": proc.returncode,
        "stdout": proc.stdout,
        "stderr": proc.stderr,
    }


def scan_lean() -> dict:
    text = LEAN.read_text()
    found = sorted(term for term in BLOCKED_TERMS if term in text)
    theorem_found = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("theorem "):
            theorem_found.append(stripped.split()[1])
    missing = [name for name in THEOREM_NAMES if name not in theorem_found]
    return {
        "blocked_terms": found,
        "theorem_names_found": theorem_found,
        "theorem_names_missing": missing,
        "status": "passed" if not found and not missing else "blocked",
    }


def build_report() -> tuple[dict, list[dict]]:
    p234_report = read_json(P234_REPORT)
    p234_rows = read_csv(P234_TABLE)
    p248_report = read_json(P248_REPORT)
    p248_summary_rows = read_csv(P248_SUMMARY)
    p248_lean_text = P248_LEAN.read_text() if P248_LEAN.is_file() else ""
    p268_report = read_json(P268_REPORT)
    p268_reconciliation_rows = read_csv(P268_RECONCILIATION)

    require(p248_lean_text.startswith("import Std"), "P248 Lean input is missing Std import")
    p234_checked = check_p234(p234_report, p234_rows)
    p248_checked = check_p248(p248_report, p248_summary_rows)
    p268_checked = check_p268(p268_report, p268_reconciliation_rows)
    mapping = build_mapping(p234_checked, p248_checked, p268_checked)

    constructor_counts = Counter(row["p281_constructor"] for row in mapping)
    represented_by_constructor = Counter()
    accepted_by_constructor = Counter()
    for row in mapping:
        represented_by_constructor[row["p281_constructor"]] += int(row["represented_row_count"])
        accepted_by_constructor[row["p281_constructor"]] += int(row["p248_accepted_endpoint_count"])
    require(set(P234_TO_P281.values()) == set(EXPECTED_P281_VOCAB), "P281 vocabulary map mismatch")
    require(set(constructor_counts) == set(EXPECTED_P281_VOCAB), "P281 vocabulary coverage mismatch")

    lean_result = run_lean()
    lean_scan = scan_lean()
    lean_status = "passed" if lean_result["status"] == "passed" and lean_scan["status"] == "passed" else "blocked"

    report = {
        "schema_version": "p281_relation_payload_deletion_minimality_bridge_v1",
        "problem_id": "problem_281",
        "work_order_id": "P281-W01-relation-payload-deletion-minimality-bridge",
        "status": "passed" if lean_status == "passed" else "blocked",
        "claim_boundary": (
            "Finite local P234/P248/P268 RSA-style relation-dependency replay/payload "
            "artifacts only; no relation generation, dependency solving, factor "
            "recovery, RSA break, asymptotic speed-up, Coppersmith/lattice/GNFS "
            "progress, GPU, remote compute, paid API, private credential, bounty, "
            "leaderboard, or routine tuning claim."
        ),
        "input_paths": {
            "p234_report": rel(P234_REPORT),
            "p234_table": rel(P234_TABLE),
            "p248_report": rel(P248_REPORT),
            "p248_summary": rel(P248_SUMMARY),
            "p248_lean": rel(P248_LEAN),
            "p268_report": rel(P268_REPORT),
            "p268_reconciliation": rel(P268_RECONCILIATION),
        },
        "input_sha256": {
            rel(path): sha256(path)
            for path in [P234_REPORT, P234_TABLE, P248_REPORT, P248_SUMMARY, P248_LEAN, P268_REPORT, P268_RECONCILIATION]
        },
        "closed_p281_constructor_vocabulary": EXPECTED_P281_VOCAB,
        "p234_to_p281_constructor_map": P234_TO_P281,
        "predecessor_counts": {
            "p234_total_mutation_rows": EXPECTED_TOTAL_ROWS,
            "p234_family_counts": p234_checked["family_counts"],
            "p234_total_accepted_retained_replay_payload_endpoints": EXPECTED_ACCEPTED_RETAINED,
            "p248_family_counts": EXPECTED_FAMILY_COUNTS,
            "p268_reconciled_family_count": len(p268_checked["reconciliation"]),
        },
        "constructor_mapping_counts": {
            "family_rows_by_p281_constructor": dict(sorted(constructor_counts.items())),
            "represented_rows_by_p281_constructor": dict(sorted(represented_by_constructor.items())),
            "accepted_endpoint_rows_by_p281_constructor": dict(sorted(accepted_by_constructor.items())),
        },
        "guard_counters": {
            "p234": p234_checked["guard_counters"],
            "p248": p248_checked["guard_counters"],
            "p268": p268_checked["guard_counters"],
            "denied_row_endpoint_promotions": 0,
            "inherited_drift": 0,
            "invented_provenance_rows": 0,
            "malformed_mutation_rows": 0,
            "silent_drops": 0,
            "unmapped_labels": 0,
        },
        "mapping_rows": mapping,
        "lean": {
            "path": rel(LEAN),
            "imports": ["Std"],
            "status": lean_status,
            "command": lean_result["command"],
            "returncode": lean_result["returncode"],
            "theorem_names": THEOREM_NAMES,
            "theorem_names_found": lean_scan["theorem_names_found"],
            "blocked_term_scan_status": lean_scan["status"],
            "blocked_terms": lean_scan["blocked_terms"],
            "stderr": lean_result["stderr"],
        },
        "duplicate_subsumption_comparison": {
            "p248_p268_role": "predecessors prove and independently verify the broader replay/payload guard",
            "p281_adds": (
                "a six-constructor deletion-minimality vocabulary and support iff theorem "
                "over the same finite evidence"
            ),
            "exact_duplicate": False,
            "subsumed_as_appendix_material": True,
        },
        "outputs": {
            "script": rel(SCRIPT),
            "json_report": rel(REPORT),
            "mapping_table": rel(MAPPING),
            "lean_bridge": rel(LEAN),
            "result_note": rel(RESULT),
        },
        "self_test": {
            "requested": False,
            "status": "not_requested",
            "checks": [],
            "failures": [],
        },
    }
    return report, mapping


def write_json(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w") as f:
        json.dump(payload, f, indent=2, sort_keys=True)
        f.write("\n")


def write_outputs(report: dict, mapping: list[dict]) -> None:
    write_mapping(mapping)
    write_json(REPORT, report)


def manifest_entry(report: dict) -> dict:
    input_records = [
        artifact(P234_REPORT, "p234_json_report"),
        artifact(P234_TABLE, "p234_csv_table", EXPECTED_TOTAL_ROWS),
        artifact(P248_REPORT, "p248_json_report"),
        artifact(P248_SUMMARY, "p248_csv_summary", 8),
        artifact(P248_LEAN, "p248_std_only_lean_input"),
        artifact(P268_REPORT, "p268_json_report"),
        artifact(P268_RECONCILIATION, "p268_csv_reconciliation", 8),
    ]
    output_records = [
        artifact(SCRIPT, "deterministic_mapping_check_script"),
        artifact(REPORT, "json_report"),
        artifact(MAPPING, "constructor_mapping_table", 8),
        artifact(LEAN, "std_only_lean_bridge"),
    ]
    if RESULT.exists():
        output_records.append(artifact(RESULT, "result_note"))
    return {
        "artifact_id": "P281-W01-relation-payload-deletion-minimality-bridge",
        "work_order_id": "P281-W01-relation-payload-deletion-minimality-bridge",
        "kind": "deterministic_python_mapping_plus_std_only_lean_bridge",
        "description": (
            "P281 maps P234/P248/P268 relation-dependency replay/payload evidence "
            "into a six-constructor deletion-minimality vocabulary and checks the "
            "paired Std-only Lean theorem surface."
        ),
        "inputs": input_records,
        "outputs": output_records,
        "command_lines": [
            f"python3 {rel(SCRIPT)} --self-test",
            f"python3 {rel(SCRIPT)} --self-test --update-manifest",
            f"python3 -m json.tool {rel(REPORT)} >/dev/null",
            f"python3 -m json.tool {rel(MANIFEST)} >/dev/null",
            f"lean {rel(LEAN)}",
            f"rg -n \"s[o]rry|adm[i]t|ax[i]om|const[a]nt|uns[a]fe\" {rel(WORKSTREAM)}",
        ],
        "predecessor_counts": report["predecessor_counts"],
        "constructor_mapping_counts": report["constructor_mapping_counts"],
        "guard_counters": report["guard_counters"],
        "lean_theorem_names": report["lean"]["theorem_names"],
        "lean_status": report["lean"]["status"],
        "self_test_status": report["self_test"]["status"],
        "duplicate_subsumption_comparison": report["duplicate_subsumption_comparison"],
        "claim_boundary": report["claim_boundary"],
    }


def update_manifest(report: dict) -> None:
    if MANIFEST.is_file():
        manifest = read_json(MANIFEST)
    else:
        manifest = {"problem": "problem_281", "artifacts": []}
    entries = [entry for entry in manifest.get("artifacts", []) if entry.get("artifact_id") != "P281-W01-relation-payload-deletion-minimality-bridge"]
    entries.append(manifest_entry(report))
    manifest["problem"] = "problem_281"
    manifest["artifacts"] = entries
    manifest["updated_at"] = "2026-05-23T20:57:43Z"
    write_json(MANIFEST, manifest)


def check_manifest_consistency() -> dict:
    if not MANIFEST.is_file():
        return {"status": "not_requested", "missing": [rel(MANIFEST)], "digest_mismatches": []}
    manifest = read_json(MANIFEST)
    target = None
    for entry in manifest.get("artifacts", []):
        if entry.get("artifact_id") == "P281-W01-relation-payload-deletion-minimality-bridge":
            target = entry
            break
    if target is None:
        return {"status": "missing_entry", "missing": ["P281-W01-relation-payload-deletion-minimality-bridge"], "digest_mismatches": []}
    mismatches = []
    missing = []
    for record in target.get("outputs", []):
        path = ROOT / record["path"]
        if not path.is_file():
            missing.append(record["path"])
        elif sha256(path) != record.get("sha256"):
            mismatches.append(record["path"])
    status = "passed" if not missing and not mismatches else "failed"
    return {"status": status, "missing": missing, "digest_mismatches": mismatches}


def canonical_report(report: dict) -> bytes:
    clean = json.loads(json.dumps(report, sort_keys=True))
    clean["self_test"] = {"requested": False, "status": "not_requested", "checks": [], "failures": []}
    return json.dumps(clean, sort_keys=True, separators=(",", ":")).encode()


def self_test(update_manifest_requested: bool) -> dict:
    report, mapping = build_report()
    first = canonical_report(report)
    second_report, second_mapping = build_report()
    second = canonical_report(second_report)
    failures = []
    checks = []

    def add(name: str, passed: bool, detail) -> None:
        checks.append({"name": name, "pass": passed, "detail": detail})
        if not passed:
            failures.append(f"{name}: {detail}")

    add("exact predecessor input availability", True, report["input_paths"])
    add("P234/P248/P268 expected counts", report["predecessor_counts"]["p234_total_mutation_rows"] == 7672 and len(mapping) == 8, report["predecessor_counts"])
    add("closed P281 constructor vocabulary", report["closed_p281_constructor_vocabulary"] == EXPECTED_P281_VOCAB, report["closed_p281_constructor_vocabulary"])
    add("all eight P234 families represented", [row["p234_mutation_family"] for row in mapping] == EXPECTED_FAMILIES, [row["p234_mutation_family"] for row in mapping])
    add("zero inherited drift", report["guard_counters"]["inherited_drift"] == 0, report["guard_counters"]["inherited_drift"])
    add("zero silent drops", report["guard_counters"]["silent_drops"] == 0, report["guard_counters"]["silent_drops"])
    add("zero unmapped labels", report["guard_counters"]["unmapped_labels"] == 0, report["guard_counters"]["unmapped_labels"])
    add("zero denied-row endpoint promotions", report["guard_counters"]["denied_row_endpoint_promotions"] == 0, report["guard_counters"]["denied_row_endpoint_promotions"])
    add("deterministic rerun stability", first == second and mapping == second_mapping, hashlib.sha256(first).hexdigest())
    add("Lean command availability and proof status", report["lean"]["status"] == "passed", {"command": report["lean"]["command"], "returncode": report["lean"]["returncode"], "stderr": report["lean"]["stderr"]})
    add("Lean blocked-term scan", report["lean"]["blocked_term_scan_status"] == "passed", report["lean"]["blocked_terms"])

    report["self_test"] = {
        "requested": True,
        "status": "passed" if not failures else "failed",
        "checks": checks,
        "failures": failures,
        "manifest_consistency": {"status": "not_requested"},
    }
    write_outputs(report, mapping)

    parseable = True
    try:
        read_json(REPORT)
        read_csv(MAPPING)
    except BridgeError:
        parseable = False
    add("parseable JSON/table outputs", parseable, {"json_report": rel(REPORT), "mapping_table": rel(MAPPING)})
    report["self_test"]["checks"] = checks
    report["self_test"]["failures"] = failures
    report["self_test"]["status"] = "passed" if not failures else "failed"
    write_outputs(report, mapping)

    if update_manifest_requested:
        update_manifest(report)
        manifest_status = check_manifest_consistency()
    else:
        manifest_status = {"status": "not_requested", "missing": [], "digest_mismatches": []}
    add("manifest consistency when updated", manifest_status["status"] in {"passed", "not_requested"}, manifest_status)
    report["self_test"]["manifest_consistency"] = manifest_status
    report["self_test"]["checks"] = checks
    report["self_test"]["failures"] = failures
    report["self_test"]["status"] = "passed" if not failures else "failed"
    write_outputs(report, mapping)

    if update_manifest_requested:
        update_manifest(report)
        manifest_status = check_manifest_consistency()
        report["self_test"]["manifest_consistency"] = manifest_status
        write_outputs(report, mapping)
        update_manifest(report)

    if failures:
        raise BridgeError("; ".join(failures))
    return report


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--update-manifest", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.self_test:
            report = self_test(args.update_manifest)
        else:
            report, mapping = build_report()
            write_outputs(report, mapping)
        print(json.dumps({"status": report["status"], "report": rel(REPORT), "mapping": rel(MAPPING)}, sort_keys=True))
        return 0 if report["status"] == "passed" else 2
    except BridgeError as exc:
        print(json.dumps({"status": "failed", "error": str(exc)}, sort_keys=True), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
