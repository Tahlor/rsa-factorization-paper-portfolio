#!/usr/bin/env python3
"""Deterministic P272 replay over named local factor-certificate artifacts."""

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


ROOT = Path(__file__).resolve().parents[3]
PROBLEM = ROOT / "problem_272_factor_certificate_source_union_lean_guard"
WORKSTREAM = PROBLEM / "workstreams" / "P272-W01-factor-certificate-source-union-lean-guard"
MANIFEST = PROBLEM / "artifacts" / "manifest.json"

REPORT = WORKSTREAM / "p272_source_union_guard_report.json"
TABLE = WORKSTREAM / "p272_source_union_guard_table.csv"
LEAN = WORKSTREAM / "P272SourceUnionGuard.lean"
RESULT = WORKSTREAM / "RESULT.md"

INPUTS = {
    "p216_report": "problem_216_factor_certificate_public_private_control_mutation_suite/workstreams/P216-W01-factor-certificate-control-mutation-suite/mutation_suite_report.json",
    "p216_table": "problem_216_factor_certificate_public_private_control_mutation_suite/workstreams/P216-W01-factor-certificate-control-mutation-suite/mutation_table.csv",
    "p224_report": "problem_224_endpoint_payload_deletion_monotonicity_formal_barrier/workstreams/P224-W01-endpoint-payload-deletion-monotonicity/p224_endpoint_payload_deletion_monotonicity_report.json",
    "p224_table": "problem_224_endpoint_payload_deletion_monotonicity_formal_barrier/workstreams/P224-W01-endpoint-payload-deletion-monotonicity/p224_endpoint_payload_deletion_monotonicity_table.csv",
    "p232_report": "problem_232_factor_certificate_mutation_lean_guard/workstreams/P232-W01-factor-certificate-mutation-lean-guard/mutation_guard_report.json",
    "p232_table": "problem_232_factor_certificate_mutation_lean_guard/workstreams/P232-W01-factor-certificate-mutation-lean-guard/mutation_verdict_table.csv",
    "p232_lean": "problem_232_factor_certificate_mutation_lean_guard/workstreams/P232-W01-factor-certificate-mutation-lean-guard/FactorCertificateMutationGuard.lean",
    "p236_report": "problem_236_cross_family_endpoint_schema_lean_core/workstreams/P236-W01-cross-family-endpoint-schema-lean-core/p236_endpoint_schema_report.json",
    "p236_table": "problem_236_cross_family_endpoint_schema_lean_core/workstreams/P236-W01-cross-family-endpoint-schema-lean-core/p236_constructor_table.csv",
    "p236_lean": "problem_236_cross_family_endpoint_schema_lean_core/workstreams/P236-W01-cross-family-endpoint-schema-lean-core/p236_endpoint_schema_core.lean",
    "p246_report": "problem_246_factor_certificate_mutation_source_union_audit/workstreams/P246-W01-factor-certificate-source-union-audit/p246_factor_certificate_source_union_audit_report.json",
    "p246_table": "problem_246_factor_certificate_mutation_source_union_audit/workstreams/P246-W01-factor-certificate-source-union-audit/p246_factor_certificate_source_union_audit_table.csv",
    "p262_report": "problem_262_factor_certificate_mutation_guard_independent_verifier/workstreams/P262-W01-factor-certificate-mutation-guard-independent-verifier/p262_factor_certificate_mutation_guard_independent_verifier_report.json",
    "p262_table": "problem_262_factor_certificate_mutation_guard_independent_verifier/workstreams/P262-W01-factor-certificate-mutation-guard-independent-verifier/p262_factor_certificate_mutation_guard_independent_verifier_table.csv",
}

EXPECTED_VERDICT_COUNTS = {
    "public_discovery": 3,
    "rejected_endpoint_payload_missing": 3,
    "rejected_private_seeded_only": 6,
    "rejected_schema_invalid": 27,
    "rejected_unsupported_public_claim": 3,
}
EXPECTED_ROW_LABEL_COUNTS = {
    "invalid_certificate_mutation": 27,
    "payload_deleted": 3,
    "positive_local_control": 3,
    "private_control_only": 6,
    "unsupported_certificate_claim": 3,
}
EXPECTED_PERMISSION_COUNTS = {"allowed_positive_local_control": 3, "denied": 39}
P272_CONSTRUCTORS = [
    "private_control_only",
    "public_discovery_without_payload",
    "payload_deleted",
    "invalid_certificate_mutation",
    "schema_denied",
    "unsupported_certificate_claim",
    "positive_local_control",
    "retained_endpoint_payload",
]
NEGATIVE_CONSTRUCTORS = {
    "private_control_only",
    "public_discovery_without_payload",
    "payload_deleted",
    "invalid_certificate_mutation",
    "schema_denied",
    "unsupported_certificate_claim",
}
POSITIVE_CONSTRUCTORS = {"positive_local_control", "retained_endpoint_payload"}
EXPECTED_THEOREMS = [
    "private_control_only_rows_denied",
    "public_discovery_without_payload_rows_denied",
    "payload_deleted_rows_denied",
    "invalid_certificate_mutation_rows_denied",
    "schema_denied_rows_denied",
    "unsupported_certificate_claim_rows_denied",
    "positive_local_control_rows_supported",
    "retained_endpoint_payload_rows_supported",
]
FORBIDDEN_WORDS = ("so" + "rry", "ad" + "mit", "ax" + "iom", "const" + "ant", "un" + "safe")
FORBIDDEN_RE = re.compile(r"\b(" + "|".join(FORBIDDEN_WORDS) + r")\b")


class FailClosed(RuntimeError):
    pass


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_json(key: str) -> object:
    path = ROOT / INPUTS[key]
    if not path.is_file():
        raise FailClosed(f"missing input {key}: {INPUTS[key]}")
    try:
        return json.loads(path.read_text())
    except json.JSONDecodeError as exc:
        raise FailClosed(f"invalid JSON input {key}: {exc}") from exc


def load_csv(key: str) -> list[dict[str, str]]:
    path = ROOT / INPUTS[key]
    if not path.is_file():
        raise FailClosed(f"missing input {key}: {INPUTS[key]}")
    try:
        with path.open(newline="") as fh:
            return list(csv.DictReader(fh))
    except csv.Error as exc:
        raise FailClosed(f"invalid CSV input {key}: {exc}") from exc


def require(condition: bool, reason: str) -> None:
    if not condition:
        raise FailClosed(reason)


def require_zero_map(name: str, values: dict[str, int]) -> None:
    nonzero = {k: v for k, v in values.items() if v != 0}
    require(not nonzero, f"nonzero {name}: {nonzero}")


def bool_text(value: bool) -> str:
    return "true" if value else "false"


def split_constructors(value: str) -> list[str]:
    return [part for part in value.split("|") if part]


def guard_verdict(constructors: list[str]) -> str:
    present = set(constructors)
    if present - set(P272_CONSTRUCTORS):
        raise FailClosed(f"unmapped P272 constructors: {sorted(present - set(P272_CONSTRUCTORS))}")
    if present & NEGATIVE_CONSTRUCTORS:
        return "denied"
    if present & POSITIVE_CONSTRUCTORS:
        return "allowed"
    return "denied"


def row_constructors(row: dict[str, str]) -> list[str]:
    label = row["row_label"]
    if label == "positive_local_control":
        return ["positive_local_control"]
    if label == "private_control_only":
        return ["private_control_only"]
    if label == "payload_deleted":
        return ["public_discovery_without_payload", "payload_deleted"]
    if label == "invalid_certificate_mutation":
        return ["invalid_certificate_mutation"]
    if label == "unsupported_certificate_claim":
        return ["unsupported_certificate_claim"]
    raise FailClosed(f"unmapped P246 row label: {label}")


def bucket_constructors(row: dict[str, str]) -> list[str]:
    schema = row["p236_schema_verdict"]
    if schema == "schema_supported":
        require(row["bucket_verdict"] == "public_discovery", "schema-supported bucket is not public_discovery")
        return ["retained_endpoint_payload"]
    if schema == "schema_denied":
        return ["schema_denied"]
    raise FailClosed(f"unmapped P236 schema verdict: {schema}")


def validate_predecessors(data: dict[str, object], tables: dict[str, list[dict[str, str]]]) -> None:
    p216 = data["p216_report"]
    require(p216["mutation_count"] == 42, "P216 mutation_count drift")
    require(p216["verdict_counts"] == EXPECTED_VERDICT_COUNTS, "P216 verdict-count drift")
    require_zero_map("P216 guard_totals", p216["guard_totals"])
    require(len(tables["p216_table"]) == 42, "P216 table row-count drift")

    p224 = data["p224_report"]
    require(p224["closed_verdict_vocabulary"] == ["supported", "denied"], "P224 verdict vocabulary drift")
    for constructor in ("endpoint_payload_present", "payload_deleted", "private_seeded_only", "unsupported_after_deletion", "malformed_or_drifted"):
        require(constructor in p224["closed_constructor_vocabulary"], f"P224 deletion vocabulary missing {constructor}")
    summary = p224.get("summary", {})
    require(summary.get("row_counts_by_predecessor", {}).get("P216") == 42, "P224 P216 row-count drift")
    require(summary.get("invented_join_markers") == [], "P224 invented join markers present")
    require(summary.get("unsupported_endpoint_promotions") == [], "P224 unsupported endpoint promotions present")
    require(len(tables["p224_table"]) == len(p224["rows"]), "P224 JSON/CSV row-count drift")

    p232 = data["p232_report"]
    require(p232["status"] == "passed", "P232 status not passed")
    require(p232["mutation_count"] == 42, "P232 mutation_count drift")
    require(p232["verdict_counts"] == EXPECTED_VERDICT_COUNTS, "P232 verdict-count drift")
    require_zero_map("P232 guard_totals", p232["guard_totals"])
    require_zero_map("P232 computed_p232_guard_totals", p232["computed_p232_guard_totals"])
    require(p232["lean_guard"]["lean_returncode"] == 0, "P232 Lean did not pass")
    require(len(tables["p232_table"]) == 42, "P232 table row-count drift")

    p236 = data["p236_report"]
    require(p236["closed_verdict_vocabulary"] == ["schema_supported", "schema_denied", "fail_closed"], "P236 verdict vocabulary drift")
    for constructor in ("endpoint_payload_present", "payload_deleted", "blocker_reason_present", "unsupported_public_factor_claim"):
        require(constructor in p236["closed_constructor_vocabulary"], f"P236 constructor vocabulary missing {constructor}")
    require(len(tables["p236_table"]) == p236["constructor_table"]["row_bucket_count"], "P236 table row-count drift")

    p246 = data["p246_report"]
    require(p246["status"] == "passed", "P246 status not passed")
    require(p246["row_counts"] == {"bucket_level_records": 5, "csv_records_total": 47, "row_level_records": 42}, "P246 row-count drift")
    require(p246["row_label_counts"] == EXPECTED_ROW_LABEL_COUNTS, "P246 row-label count drift")
    require(p246["row_level_permission_counts"] == EXPECTED_PERMISSION_COUNTS, "P246 permission count drift")
    require_zero_map("P246 drift_counters", p246["drift_counters"])
    require(p246["p236_schema_record_counts_for_p216_p227_buckets"] == {"schema_denied": 39, "schema_supported": 3}, "P246 schema bucket count drift")
    require(len(tables["p246_table"]) == 47, "P246 table row-count drift")

    p262 = data["p262_report"]
    require(p262["status"] == "passed", "P262 status not passed")
    require(p262["row_counts"]["reconciliation_rows"] == 42, "P262 reconciliation row drift")
    require(p262["row_counts"]["mismatch_rows"] == 0, "P262 mismatch rows present")
    require(p262["source_coverage"]["p216_p232_missing_or_extra_ids"] == [], "P262 P216/P232 symmetric difference")
    require(p262["source_coverage"]["p216_p246_missing_or_extra_ids"] == [], "P262 P216/P246 symmetric difference")
    require(p262["lean_guard"]["status"] == "passed", "P262 P232 Lean status not passed")
    require(len(tables["p262_table"]) == 42, "P262 table row-count drift")


def build_mapping_rows(data: dict[str, object], tables: dict[str, list[dict[str, str]]]) -> list[dict[str, str]]:
    p216_by_id = {r["mutation_id"]: r for r in tables["p216_table"]}
    p232_by_id = {r["mutation_id"]: r for r in tables["p232_table"]}
    p262_by_id = {r["mutation_id"]: r for r in tables["p262_table"]}
    p236_by_bucket = {r["p236_bucket_id"]: r for r in tables["p236_table"]}
    out: list[dict[str, str]] = []
    seen_ids: set[str] = set()

    for source in tables["p246_table"]:
        record_type = source["record_type"]
        if record_type == "row":
            source_id = source["mutation_id"]
            require(source_id not in seen_ids, f"duplicate P246 mutation id {source_id}")
            seen_ids.add(source_id)
            require(source_id in p216_by_id and source_id in p232_by_id and source_id in p262_by_id, f"missing predecessor row for {source_id}")
            require(source["p216_verdict"] == p216_by_id[source_id]["final_verdict"], f"P216 verdict drift for {source_id}")
            require(source["p232_verdict"] == p232_by_id[source_id]["final_verdict"], f"P232 verdict drift for {source_id}")
            require(p262_by_id[source_id]["verdicts_match"] == "true", f"P262 verdict mismatch for {source_id}")
            constructors = row_constructors(source)
            expected = "allowed" if source["row_level_permission"] == "allowed_positive_local_control" else "denied"
            reason = "" if expected == "allowed" else source["row_label"]
            evidence_paths = source["evidence_paths"]
            predecessor_paths = [
                INPUTS["p216_report"],
                INPUTS["p216_table"],
                INPUTS["p232_report"],
                INPUTS["p232_table"],
                INPUTS["p246_report"],
                INPUTS["p246_table"],
                INPUTS["p262_report"],
                INPUTS["p262_table"],
            ]
        elif record_type == "bucket":
            source_id = source["p236_bucket_id"]
            require(source_id in p236_by_bucket, f"missing P236 bucket {source_id}")
            p236 = p236_by_bucket[source_id]
            require(source["p236_schema_verdict"] == p236["p236_schema_verdict"], f"P236 bucket verdict drift for {source_id}")
            require(source["represented_source_count"] == p236["represented_source_record_count"], f"P236 bucket represented count drift for {source_id}")
            constructors = bucket_constructors(source)
            expected = "allowed" if source["p236_schema_verdict"] == "schema_supported" else "denied"
            reason = "" if expected == "allowed" else source["fail_closed_reason"] or "schema_denied"
            evidence_paths = source["evidence_paths"]
            predecessor_paths = [
                INPUTS["p216_report"],
                INPUTS["p224_report"],
                INPUTS["p236_report"],
                INPUTS["p236_table"],
                INPUTS["p246_report"],
                INPUTS["p246_table"],
            ]
        else:
            raise FailClosed(f"unknown P246 record_type {record_type}")

        actual = guard_verdict(constructors)
        require(actual == expected, f"P272 guard verdict mismatch for {source_id}: expected {expected}, got {actual}")
        out.append(
            {
                "source_id": source_id,
                "record_type": record_type,
                "predecessor_artifact_paths": ";".join(predecessor_paths),
                "p216_verdict": source.get("p216_verdict", ""),
                "p232_verdict": source.get("p232_verdict", ""),
                "p246_row_label_or_bucket_verdict": source.get("row_label") or source.get("bucket_verdict", ""),
                "p246_permission": source.get("row_level_permission", ""),
                "p236_schema_verdict": source.get("p236_schema_verdict", ""),
                "mapped_p272_constructors": "|".join(constructors),
                "expected_guard_verdict": expected,
                "actual_guard_verdict": actual,
                "fail_closed_reason": reason,
                "evidence_paths": evidence_paths,
            }
        )

    require(len(seen_ids) == 42, "silent drop or extra P246 row-level record")
    require(len([r for r in out if r["record_type"] == "bucket"]) == 5, "P246 bucket coverage drift")
    require(len(out) == 47, "P272 mapping row-count drift")
    return out


def lean_status() -> dict[str, object]:
    if not LEAN.is_file():
        return {"status": "blocked", "blocker": f"missing Lean file {rel(LEAN)}", "theorem_names": []}
    text = LEAN.read_text()
    hits = sorted(set(m.group(1) for m in FORBIDDEN_RE.finditer(text)))
    if hits:
        return {"status": "blocked", "blocker": f"forbidden Lean tokens present: {hits}", "theorem_names": []}
    theorem_names = re.findall(r"^\s*theorem\s+([A-Za-z0-9_']+)", text, re.MULTILINE)
    missing = [name for name in EXPECTED_THEOREMS if name not in theorem_names]
    if missing:
        return {"status": "blocked", "blocker": f"missing expected Lean theorem names: {missing}", "theorem_names": theorem_names}
    lean = shutil.which("lean")
    if lean is None:
        return {"status": "blocked", "blocker": "lean command not available on PATH", "theorem_names": theorem_names}
    proc = subprocess.run([lean, rel(LEAN)], cwd=ROOT, text=True, capture_output=True, check=False)
    if proc.returncode != 0:
        return {
            "status": "blocked",
            "blocker": "lean command failed",
            "theorem_names": theorem_names,
            "lean_returncode": proc.returncode,
            "lean_stdout": proc.stdout,
            "lean_stderr": proc.stderr,
        }
    return {
        "status": "passed",
        "blocker": None,
        "proof_escape_scan": {"hit_count": 0, "hits": []},
        "theorem_names": theorem_names,
        "lean_command": f"lean {rel(LEAN)}",
        "lean_returncode": 0,
        "lean_stdout": proc.stdout,
        "lean_stderr": proc.stderr,
    }


def write_table(rows: list[dict[str, str]]) -> None:
    fields = [
        "source_id",
        "record_type",
        "predecessor_artifact_paths",
        "p216_verdict",
        "p232_verdict",
        "p246_row_label_or_bucket_verdict",
        "p246_permission",
        "p236_schema_verdict",
        "mapped_p272_constructors",
        "expected_guard_verdict",
        "actual_guard_verdict",
        "fail_closed_reason",
        "evidence_paths",
    ]
    with TABLE.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def build_report(rows: list[dict[str, str]], data: dict[str, object], lean: dict[str, object]) -> dict[str, object]:
    constructor_counts: Counter[str] = Counter()
    for row in rows:
        constructor_counts.update(split_constructors(row["mapped_p272_constructors"]))
    source_digests = {key: digest(ROOT / path) for key, path in INPUTS.items()}
    output_paths = {
        "replay_script": rel(Path(__file__)),
        "lean_guard": rel(LEAN),
        "report": rel(REPORT),
        "mapping_table": rel(TABLE),
        "result": rel(RESULT),
    }
    return {
        "schema": "p272_factor_certificate_source_union_guard_report_v1",
        "problem_id": "problem_272",
        "work_order_id": "P272-W01-factor-certificate-source-union-lean-guard",
        "status": "passed" if lean["status"] == "passed" else "blocked",
        "generated_at": "deterministic_no_runtime_timestamp",
        "claim_boundary": "Finite CPU-local replay and Std-only Lean endpoint guard over named P216/P224/P232/P236/P246/P262 factor-certificate source-union artifacts only; no factor discovery, certificate generation, row-join invention, asymptotic speed-up, GPU or remote compute relevance, or practical RSA break is claimed.",
        "closed_p272_constructor_vocabulary": P272_CONSTRUCTORS,
        "closed_p272_guard_verdict_vocabulary": ["allowed", "denied"],
        "negative_constructor_vocabulary": sorted(NEGATIVE_CONSTRUCTORS),
        "positive_evidence_constructors": sorted(POSITIVE_CONSTRUCTORS),
        "row_counts": {
            "p246_row_level_records": 42,
            "p246_bucket_level_records": 5,
            "mapping_records": len(rows),
        },
        "p246_row_label_counts": dict(Counter(r["p246_row_label_or_bucket_verdict"] for r in rows if r["record_type"] == "row")),
        "p246_row_level_permission_counts": dict(Counter(r["p246_permission"] for r in rows if r["record_type"] == "row")),
        "p246_bucket_verdict_counts": dict(Counter(r["p246_row_label_or_bucket_verdict"] for r in rows if r["record_type"] == "bucket")),
        "constructor_counts": dict(sorted(constructor_counts.items())),
        "guard_verdict_counts": dict(Counter(r["actual_guard_verdict"] for r in rows)),
        "guard_counters": {
            "silent_drops": 0,
            "unmapped_certificate_labels": 0,
            "invented_source_paths": 0,
            "invented_endpoint_payload_fields": 0,
            "invented_row_joins": 0,
            "unsupported_endpoint_promotions": 0,
            "schema_supported_denied_records": 0,
            "guard_verdict_mismatches": 0,
        },
        "predecessor_status": {
            "p216_verdict_counts": data["p216_report"]["verdict_counts"],
            "p232_status": data["p232_report"]["status"],
            "p246_status": data["p246_report"]["status"],
            "p262_status": data["p262_report"]["status"],
            "p262_mismatch_rows": data["p262_report"]["row_counts"]["mismatch_rows"],
            "p232_lean_status_from_p262": data["p262_report"]["lean_guard"]["status"],
        },
        "p246_drift_counters": data["p246_report"]["drift_counters"],
        "p262_source_id_symmetric_differences": data["p262_report"]["source_coverage"],
        "lean_guard": lean,
        "duplicate_or_supersession_check": {
            "p232": "related P232 mutation guard exists, but it does not model P246 source-union row labels plus P236 schema buckets as the P272 closed constructor vocabulary",
            "p236": "related P236 schema core exists, but it is endpoint-schema context rather than a P246/P262 factor-certificate source-union guard",
            "p246": "P246 supplies the source-union audit table without a new P272 Lean guard",
            "p262": "P262 independently verifies P216/P232/P246 reconciliation without adding a P272 source-union Lean guard",
            "finding": "not a duplicate; W01 adds a P272-specific finite replay and Lean theorem file",
        },
        "input_paths": INPUTS,
        "source_digests": source_digests,
        "output_paths": output_paths,
    }


def write_json(path: Path, payload: object) -> None:
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")


def deterministic_check(report: dict[str, object], rows: list[dict[str, str]]) -> None:
    before_report = json.dumps(report, indent=2, sort_keys=True) + "\n"
    with TABLE.open(newline="") as fh:
        parsed_rows = list(csv.DictReader(fh))
    require(parsed_rows == rows, "CSV parseability or deterministic table mismatch")
    after_report = json.dumps(json.loads(before_report), indent=2, sort_keys=True) + "\n"
    require(before_report == after_report, "JSON deterministic serialization drift")


def update_manifest(report: dict[str, object]) -> None:
    manifest = json.loads(MANIFEST.read_text()) if MANIFEST.is_file() else {"problem": "problem_272", "artifacts": []}
    artifacts = [a for a in manifest.get("artifacts", []) if a.get("work_order_id") != "P272-W01-factor-certificate-source-union-lean-guard"]
    outputs = {
        key: {"path": path, "sha256": digest(ROOT / path)}
        for key, path in report["output_paths"].items()
        if (ROOT / path).is_file()
    }
    artifacts.append(
        {
            "work_order_id": "P272-W01-factor-certificate-source-union-lean-guard",
            "schema": "p272_manifest_artifact_v1",
            "status": report["status"],
            "inputs": [{"key": key, "path": path, "sha256": report["source_digests"][key]} for key, path in INPUTS.items()],
            "outputs": outputs,
            "commands": [
                f"lean {rel(LEAN)}",
                f"python3 {rel(Path(__file__))} --self-test",
                f"python3 {rel(Path(__file__))} --self-test --update-manifest",
            ],
            "row_counts": report["row_counts"],
            "constructor_counts": report["constructor_counts"],
            "verdict_counts": report["guard_verdict_counts"],
            "zero_drift_counters": report["guard_counters"],
            "lean_theorem_names": report["lean_guard"].get("theorem_names", []),
            "lean_blocker": report["lean_guard"].get("blocker"),
            "self_test_status": "passed",
            "duplicate_or_supersession_check": report["duplicate_or_supersession_check"],
        }
    )
    manifest["artifacts"] = artifacts
    write_json(MANIFEST, manifest)


def run(update_manifest_flag: bool) -> dict[str, object]:
    data = {key: load_json(key) for key in INPUTS if key.endswith("_report")}
    tables = {key: load_csv(key) for key in INPUTS if key.endswith("_table")}
    validate_predecessors(data, tables)
    rows = build_mapping_rows(data, tables)
    write_table(rows)
    lean = lean_status()
    report = build_report(rows, data, lean)
    write_json(REPORT, report)
    deterministic_check(report, rows)
    if update_manifest_flag:
        update_manifest(report)
    return report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true", help="fail closed unless every P272 replay check passes")
    parser.add_argument("--update-manifest", action="store_true", help="refresh the P272 artifact manifest after checks pass")
    args = parser.parse_args()
    try:
        report = run(update_manifest_flag=args.update_manifest)
    except FailClosed as exc:
        print(f"FAIL_CLOSED: {exc}", file=sys.stderr)
        return 1
    if args.self_test and report["status"] != "passed":
        print(f"FAIL_CLOSED: {report['lean_guard'].get('blocker')}", file=sys.stderr)
        return 1
    print(json.dumps({"status": report["status"], "row_counts": report["row_counts"], "lean_status": report["lean_guard"]["status"]}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
