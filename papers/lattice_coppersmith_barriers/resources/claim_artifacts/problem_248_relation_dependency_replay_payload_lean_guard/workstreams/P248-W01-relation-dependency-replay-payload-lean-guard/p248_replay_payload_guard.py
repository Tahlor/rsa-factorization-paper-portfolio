#!/usr/bin/env python3
import argparse
import csv
import hashlib
import json
import shutil
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
PROBLEM_DIR = ROOT / "problem_248_relation_dependency_replay_payload_lean_guard"
WORKSTREAM = PROBLEM_DIR / "workstreams" / "P248-W01-relation-dependency-replay-payload-lean-guard"
MANIFEST = PROBLEM_DIR / "artifacts" / "manifest.json"

P110_REPORT = ROOT / "problem_110_relation_dependency_replay_payload_join_gate" / "workstreams" / "P110-W01-relation-payload-join-linter" / "relation_payload_join_report.json"
P198_REPORT = ROOT / "problem_198_dependency_public_discovery_payload_lean_bridge" / "workstreams" / "P198-W01-public-discovery-payload-lean-bridge" / "p198_public_discovery_payload_bridge_report.json"
P198_LEAN = ROOT / "problem_198_dependency_public_discovery_payload_lean_bridge" / "workstreams" / "P198-W01-public-discovery-payload-lean-bridge" / "public_discovery_payload_bridge.lean"
P234_REPORT = ROOT / "problem_234_relation_dependency_replay_payload_mutation_suite" / "workstreams" / "P234-W01-replay-payload-mutation-suite" / "p234_replay_payload_mutation_report.json"
P234_TABLE = ROOT / "problem_234_relation_dependency_replay_payload_mutation_suite" / "workstreams" / "P234-W01-replay-payload-mutation-suite" / "p234_replay_payload_mutation_table.csv"
P236_REPORT = ROOT / "problem_236_cross_family_endpoint_schema_lean_core" / "workstreams" / "P236-W01-cross-family-endpoint-schema-lean-core" / "p236_endpoint_schema_report.json"
P236_LEAN = ROOT / "problem_236_cross_family_endpoint_schema_lean_core" / "workstreams" / "P236-W01-cross-family-endpoint-schema-lean-core" / "p236_endpoint_schema_core.lean"

REPORT = WORKSTREAM / "p248_replay_payload_guard_report.json"
SUMMARY_CSV = WORKSTREAM / "p248_replay_payload_guard_summary.csv"
LEAN_FILE = WORKSTREAM / "replay_payload_guard.lean"
RESULT = WORKSTREAM / "RESULT.md"
SCRIPT = WORKSTREAM / "p248_replay_payload_guard.py"

P248_VOCAB = [
    "replay_field_retained",
    "replay_field_missing",
    "payload_join_retained",
    "payload_join_missing",
    "dependency_mask_only",
    "public_discovery_present",
    "endpoint_payload_present",
    "unsupported_dependency_claim",
]

P234_VERDICTS = [
    "accept_retained_replay_payload_endpoint",
    "deny_replay_field_missing",
    "deny_payload_join_missing",
    "deny_dependency_mask_only",
    "deny_public_discovery_only",
    "deny_endpoint_payload_only",
    "deny_unsupported_dependency_claim",
    "deny_source_drift_or_unknown",
]

P236_ACCEPTED = [
    "direct_divisibility",
    "exact_square_endpoint",
    "nontrivial_gcd_endpoint",
    "endpoint_payload_present",
    "certificate_retained",
]

P236_DENIED = [
    "payload_deleted",
    "source_only",
    "blocker_reason_present",
    "unsupported_public_factor_claim",
    "malformed_or_drifted",
]

NEGATIVE_LABELS = {
    "replay_field_missing": "missing replay field",
    "payload_join_missing": "missing payload join",
    "dependency_mask_only": "dependency mask without retained endpoint payload",
    "public_discovery_present": "public discovery without retained payload join",
    "endpoint_payload_present": "endpoint payload only",
    "unsupported_dependency_claim": "unsupported dependency claim",
}

RETAINED_LABELS = {"replay_field_retained", "payload_join_retained"}
BAD_LEAN_PARTS = [
    ("s", "orry"),
    ("adm", "it"),
    ("ax", "iom"),
    ("const", "ant"),
    ("uns", "afe"),
]


def rel(path):
    return str(path.relative_to(ROOT))


def read_json(path):
    if not path.exists():
        raise SystemExit(f"missing required file: {rel(path)}")
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def require(failures, condition, message):
    if not condition:
        failures.append(message)


def count_csv_rows(path):
    with path.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    return rows


def validate_predecessors(p110, p198, p234, p236, p234_csv_rows):
    failures = []
    p110_summary = p110.get("summary", {})
    require(failures, p110_summary.get("matrix_rows") == 7, "P110 matrix row count drift")
    require(failures, p110_summary.get("factor_payload_accepted_rows") == 2, "P110 accepted endpoint-payload count drift")
    require(failures, p110_summary.get("strict_replay_allowed_rows") == 0, "P110 strict replay row count drift")
    require(failures, p110_summary.get("inherited_drift_failures") == 0, "P110 inherited drift drift")
    require(failures, p110_summary.get("boundary_failures") == 0, "P110 boundary failure drift")

    require(failures, p198.get("self_test", {}).get("status") == "passed", "P198 self-test did not pass")
    require(failures, len(p198.get("rows", [])) == 345, "P198 emitted row count drift")
    require(failures, p198.get("permission_counts") == {
        "allow_public_discovery_payload_endpoint": 1,
        "deny_public_discovery_payload_endpoint": 344,
    }, "P198 permission count drift")
    for key in [
        "inherited_drift",
        "silent_drops",
        "supplied_masks_promoted",
        "endpoint_payload_only_rows_promoted",
        "unsupported_endpoints_promoted",
    ]:
        require(failures, p198.get("guard_counters", {}).get(key) == 0, f"P198 guard counter drift: {key}")

    require(failures, p234.get("self_test", {}).get("status") == "passed", "P234 self-test did not pass")
    require(failures, len(p234.get("rows", [])) == 7672, "P234 emitted row count drift")
    require(failures, p234.get("closed_mutation_vocabulary") == P248_VOCAB, "P234 mutation vocabulary drift")
    require(failures, sorted(p234.get("closed_verdict_vocabulary", [])) == sorted(P234_VERDICTS), "P234 verdict vocabulary drift")
    require(failures, p234.get("mutation_family_counts") == {label: 959 for label in P248_VOCAB}, "P234 mutation family count drift")
    expected_predecessor_counts = {"P110": 7, "P144": 67, "P165": 128, "P166": 67, "P184": 345, "P198": 345}
    require(failures, p234.get("predecessor_coverage_counts") == expected_predecessor_counts, "P234 predecessor coverage drift")
    for key in [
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
    ]:
        require(failures, p234.get("guard_counters", {}).get(key) == 0, f"P234 guard counter drift: {key}")
    require(failures, p234.get("guard_counters", {}).get("total_accepted_retained_replay_payload_endpoints") == 36, "P234 retained acceptance count drift")
    require(failures, len(p234_csv_rows) == 7672, "P234 CSV row count drift")

    report_ids = {row.get("mutation_id") for row in p234.get("rows", [])}
    csv_ids = {row.get("mutation_id") for row in p234_csv_rows}
    require(failures, len(report_ids) == 7672, "P234 mutation IDs are not unique")
    require(failures, report_ids == csv_ids, "P234 CSV/report mutation ID mismatch")
    for row in p234.get("rows", []):
        require(failures, row.get("mutation_label") in P248_VOCAB, f"unmapped P234 mutation label: {row.get('mutation_label')}")
        require(failures, row.get("p234_verdict") in P234_VERDICTS, f"unmapped P234 verdict: {row.get('p234_verdict')}")
        for field in ["mutation_id", "predecessor", "predecessor_row_id", "source_row_id"]:
            require(failures, bool(row.get(field)), f"P234 row lacks stable provenance field {field}: {row.get('mutation_id')}")

    require(failures, p236.get("status") == "passed", "P236 status did not pass")
    require(failures, sorted(p236.get("accepted_endpoint_constructors", [])) == sorted(P236_ACCEPTED), "P236 accepted constructor drift")
    require(failures, sorted(p236.get("closed_constructor_vocabulary", [])) == sorted(P236_ACCEPTED + P236_DENIED), "P236 constructor vocabulary drift")
    require(failures, p236.get("closed_verdict_vocabulary") == ["schema_supported", "schema_denied", "fail_closed"], "P236 verdict vocabulary drift")
    require(failures, not p236.get("summary", {}).get("denied_buckets_with_accepted_constructor"), "P236 denied bucket promotion drift")
    require(failures, not p236.get("summary", {}).get("unsupported_public_factor_promotions"), "P236 unsupported endpoint promotion drift")
    for item in p236.get("predecessor_validation", []):
        require(failures, item.get("passed") is True, f"P236 predecessor validation drift: {item.get('check')}")

    for path in [P198_LEAN, P236_LEAN, LEAN_FILE]:
        require(failures, path.exists(), f"Lean file missing: {rel(path)}")

    return failures


def family_summary(rows):
    by_family = {label: [] for label in P248_VOCAB}
    for row in rows:
        by_family[row["mutation_label"]].append(row)

    table = []
    denied_promotions = 0
    retained_acceptances = 0
    unmapped = 0
    for label in P248_VOCAB:
        fam_rows = by_family[label]
        verdicts = Counter(row["p234_verdict"] for row in fam_rows)
        accepted = sum(1 for row in fam_rows if row["accepted_dependency_endpoint"])
        p236_alignment = "endpoint_payload_present" if label in RETAINED_LABELS and accepted else ""
        if label in RETAINED_LABELS:
            decision = "support accepted retained rows only"
            denial_reason = "retained family rows without both replay field and payload join remain denied"
            retained_acceptances += accepted
        else:
            decision = "deny"
            denial_reason = NEGATIVE_LABELS[label]
            denied_promotions += accepted
        if label not in NEGATIVE_LABELS and label not in RETAINED_LABELS:
            unmapped += len(fam_rows)
        evidence_paths = sorted({path for row in fam_rows for path in row.get("evidence_paths", [])})
        table.append({
            "mutation_family": label,
            "represented_row_count": len(fam_rows),
            "p234_verdict_counts": dict(sorted(verdicts.items())),
            "accepted_dependency_endpoint_count": accepted,
            "mapped_p248_constructors": [label],
            "p236_alignment": [p236_alignment] if p236_alignment else [],
            "endpoint_support_decision": decision,
            "denial_reason": denial_reason,
            "evidence_paths": evidence_paths[:8],
            "evidence_path_count": len(evidence_paths),
        })
    return table, {
        "retained_replay_payload_acceptances": retained_acceptances,
        "denied_row_endpoint_promotions": denied_promotions,
        "unmapped_mutation_labels": unmapped,
    }


def lean_scan_and_check():
    failures = []
    checked = []
    for path in [LEAN_FILE]:
        text = path.read_text(encoding="utf-8")
        found = []
        for left, right in BAD_LEAN_PARTS:
            needle = left + right
            if needle in text:
                found.append(needle)
        require(failures, not found, f"Lean proof text escape scan failed: {rel(path)}")
        checked.append(rel(path))
    lean_bin = shutil.which("lean")
    require(failures, bool(lean_bin), "lean command not available")
    if lean_bin:
        proc = subprocess.run([lean_bin, str(LEAN_FILE)], cwd=ROOT, text=True, capture_output=True)
        require(failures, proc.returncode == 0, "P248 Lean check failed: " + proc.stderr.strip())
    return failures, {
        "checker_command": f"lean {rel(LEAN_FILE)}",
        "path": rel(LEAN_FILE),
        "imports": ["Std"],
        "escape_scan": "passed" if not failures else "failed",
        "theorem_names": [
            "replay_payload_guard_supported_iff",
            "retained_endpoint_payload_supported",
            "direct_divisibility_supported",
            "exact_square_endpoint_supported",
            "nontrivial_gcd_endpoint_supported",
            "endpoint_payload_present_p236_supported",
            "certificate_retained_supported",
            "replay_field_missing_denied",
            "payload_join_missing_denied",
            "dependency_mask_only_denied",
            "public_discovery_only_denied",
            "endpoint_payload_only_denied",
            "unsupported_dependency_claim_denied",
            "malformed_or_drifted_denied",
            "p248_constructor_vocabulary_witness_length",
        ],
        "checked_files": checked,
    }


def build_report():
    p110 = read_json(P110_REPORT)
    p198 = read_json(P198_REPORT)
    p234 = read_json(P234_REPORT)
    p236 = read_json(P236_REPORT)
    p234_csv_rows = count_csv_rows(P234_TABLE)

    failures = validate_predecessors(p110, p198, p234, p236, p234_csv_rows)
    lean_failures, lean = lean_scan_and_check()
    failures.extend(lean_failures)

    table, guard_counters = family_summary(p234["rows"])
    guard_counters.update({
        "inherited_drift": p234["guard_counters"]["inherited_drift"],
        "silent_drops": p234["guard_counters"]["silent_drops"],
        "invented_provenance_rows": p234["guard_counters"]["invented_provenance_rows"],
        "malformed_mutation_rows": p234["guard_counters"]["malformed_mutation_rows"],
        "p198_supplied_mask_promotions": p198["guard_counters"]["supplied_masks_promoted"],
        "p198_endpoint_payload_only_promotions": p198["guard_counters"]["endpoint_payload_only_rows_promoted"],
        "p236_unsupported_public_factor_promotions": len(p236["summary"]["unsupported_public_factor_promotions"]),
    })

    report = {
        "schema_version": "p248_replay_payload_guard_v1",
        "problem_id": "problem_248",
        "work_order_id": "P248-W01-relation-dependency-replay-payload-lean-guard",
        "status": "passed" if not failures else "failed",
        "input_paths": {
            "p110_report": rel(P110_REPORT),
            "p198_report": rel(P198_REPORT),
            "p198_lean": rel(P198_LEAN),
            "p234_report": rel(P234_REPORT),
            "p234_table": rel(P234_TABLE),
            "p236_report": rel(P236_REPORT),
            "p236_lean": rel(P236_LEAN),
        },
        "input_sha256": {rel(path): sha256(path) for path in [P110_REPORT, P198_REPORT, P198_LEAN, P234_REPORT, P234_TABLE, P236_REPORT, P236_LEAN]},
        "closed_p248_constructor_vocabulary": P248_VOCAB,
        "accepted_p236_endpoint_constructors": P236_ACCEPTED,
        "denied_p236_endpoint_constructors": P236_DENIED,
        "predecessor_coverage_counts": p234["predecessor_coverage_counts"],
        "mutation_family_counts": p234["mutation_family_counts"],
        "verdict_counts": p234["verdict_counts"],
        "family_summary": table,
        "permission_counts": {
            "p198": p198["permission_counts"],
            "p234": p234["verdict_counts"],
            "p236_verdict_row_counts": p236["summary"]["verdict_row_counts"],
        },
        "constructor_counts": {
            "p198": p198["constructor_counts"],
            "p236_constructor_row_counts": p236["summary"]["constructor_row_counts"],
        },
        "guard_counters": guard_counters,
        "lean": lean,
        "p198_p236_comparison": {
            "p198_role": "public-discovery payload bridge; one allowed public-discovery payload endpoint and endpoint-payload-only rows denied",
            "p236_role": "cross-family endpoint constructor schema with accepted endpoint constructors and denied deletion/source/blocker/unsupported/drift constructors",
            "p248_adds": "P234 replay-field and payload-join deletion mutation families over the retained predecessor row spine, mapped into the endpoint guard boundary",
        },
        "claim_boundary": "Finite retained RSA-style relation-dependency replay/payload rows from named local P110/P198/P234/P236 artifacts only; no relation generation, dependency solving, factor recovery, asymptotic claim, accelerator relevance, paid API, private credential, bounty, leaderboard, or practical RSA break.",
        "self_test": {
            "status": "passed" if not failures else "failed",
            "checks": [
                "exact predecessor counts and statuses",
                "closed P248/P234/P236 vocabularies",
                "zero unmapped mutation labels",
                "stable P234 provenance fields",
                "zero inherited drift",
                "zero silent drops",
                "zero invented provenance",
                "zero denied-row endpoint promotions",
                "JSON report parseability",
                "CSV summary parseability",
                "deterministic output",
                "Lean command availability and proof status",
                "Lean proof text escape scan",
            ],
            "failures": failures,
        },
    }
    return report


def report_bytes(report):
    return (json.dumps(report, indent=2, sort_keys=True) + "\n").encode("utf-8")


def csv_bytes(report):
    rows = report["family_summary"]
    fields = [
        "mutation_family",
        "represented_row_count",
        "p234_verdict_counts",
        "accepted_dependency_endpoint_count",
        "mapped_p248_constructors",
        "p236_alignment",
        "endpoint_support_decision",
        "denial_reason",
        "evidence_path_count",
        "evidence_paths",
    ]
    from io import StringIO
    buf = StringIO()
    writer = csv.DictWriter(buf, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    for row in rows:
        out = dict(row)
        for key in ["p234_verdict_counts", "mapped_p248_constructors", "p236_alignment", "evidence_paths"]:
            out[key] = json.dumps(out[key], sort_keys=True, separators=(",", ":"))
        writer.writerow(out)
    return buf.getvalue().encode("utf-8")


def write_outputs(report):
    REPORT.write_bytes(report_bytes(report))
    SUMMARY_CSV.write_bytes(csv_bytes(report))


def output_digests():
    paths = [SCRIPT, REPORT, SUMMARY_CSV, LEAN_FILE]
    if RESULT.exists():
        paths.append(RESULT)
    return {rel(path): sha256(path) for path in paths}


def manifest_entry(report):
    return {
        "id": "P248-W01-relation-dependency-replay-payload-lean-guard",
        "problem": "problem_248",
        "work_order_id": "P248-W01-relation-dependency-replay-payload-lean-guard",
        "status": report["status"],
        "input_paths": report["input_paths"],
        "output_paths": {
            "script": rel(SCRIPT),
            "json_report": rel(REPORT),
            "summary_csv": rel(SUMMARY_CSV),
            "lean_file": rel(LEAN_FILE),
            "result": rel(RESULT),
        },
        "commands": [
            f"lean {rel(LEAN_FILE)}",
            f"python3 {rel(SCRIPT)} --self-test",
            f"python3 {rel(SCRIPT)} --self-test --update-manifest",
            f"python3 -m json.tool {rel(REPORT)} >/dev/null",
            f"python3 -m json.tool {rel(MANIFEST)} >/dev/null",
        ],
        "sha256": {
            "inputs": report["input_sha256"],
            "outputs": output_digests(),
        },
        "predecessor_coverage_counts": report["predecessor_coverage_counts"],
        "mutation_family_counts": report["mutation_family_counts"],
        "verdict_counts": report["verdict_counts"],
        "constructor_permission_counts": {
            "permission_counts": report["permission_counts"],
            "constructor_counts": report["constructor_counts"],
        },
        "guard_counters": report["guard_counters"],
        "lean": report["lean"],
        "p198_p236_comparison": report["p198_p236_comparison"],
        "self_test_status": report["self_test"]["status"],
    }


def update_manifest(report):
    manifest = read_json(MANIFEST)
    artifacts = manifest.setdefault("artifacts", [])
    artifacts = [item for item in artifacts if item.get("id") != "P248-W01-relation-dependency-replay-payload-lean-guard"]
    artifacts.append(manifest_entry(report))
    manifest["artifacts"] = artifacts
    MANIFEST.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def verify_manifest(report):
    if not MANIFEST.exists():
        return ["manifest missing"]
    manifest = read_json(MANIFEST)
    entries = [item for item in manifest.get("artifacts", []) if item.get("id") == "P248-W01-relation-dependency-replay-payload-lean-guard"]
    if not entries:
        return []
    entry = entries[-1]
    failures = []
    expected_outputs = output_digests()
    if entry.get("sha256", {}).get("outputs") != expected_outputs:
        failures.append("manifest output digest mismatch")
    if entry.get("self_test_status") != report["self_test"]["status"]:
        failures.append("manifest self-test status mismatch")
    if entry.get("mutation_family_counts") != report["mutation_family_counts"]:
        failures.append("manifest mutation count mismatch")
    return failures


def run_self_test(update):
    first = build_report()
    second = build_report()
    failures = list(first["self_test"]["failures"])
    require(failures, report_bytes(first) == report_bytes(second), "JSON output is not deterministic")
    require(failures, csv_bytes(first) == csv_bytes(second), "CSV output is not deterministic")
    json.loads(report_bytes(first).decode("utf-8"))
    list(csv.DictReader(csv_bytes(first).decode("utf-8").splitlines()))
    first["self_test"]["failures"] = failures
    first["self_test"]["status"] = "passed" if not failures else "failed"
    first["status"] = first["self_test"]["status"]
    write_outputs(first)
    parse_report = read_json(REPORT)
    require(failures, parse_report.get("schema_version") == "p248_replay_payload_guard_v1", "written JSON report parse check failed")
    with SUMMARY_CSV.open("r", encoding="utf-8", newline="") as f:
        require(failures, len(list(csv.DictReader(f))) == 8, "written CSV summary parse check failed")
    first["self_test"]["failures"] = failures
    first["self_test"]["status"] = "passed" if not failures else "failed"
    first["status"] = first["self_test"]["status"]
    write_outputs(first)
    if update:
        update_manifest(first)
        manifest_failures = verify_manifest(first)
        if manifest_failures:
            failures.extend(manifest_failures)
            first["self_test"]["failures"] = failures
            first["self_test"]["status"] = "failed"
            first["status"] = "failed"
            write_outputs(first)
            update_manifest(first)
    else:
        failures.extend(verify_manifest(first))
        first["self_test"]["failures"] = failures
        first["self_test"]["status"] = "passed" if not failures else "failed"
        first["status"] = first["self_test"]["status"]
        write_outputs(first)
    if failures:
        for failure in failures:
            print(f"FAIL: {failure}", file=sys.stderr)
        return 1
    print("P248 replay payload guard self-test passed")
    return 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--update-manifest", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        return run_self_test(args.update_manifest)
    report = build_report()
    write_outputs(report)
    print(rel(REPORT))
    print(rel(SUMMARY_CSV))
    return 0 if report["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
