#!/usr/bin/env python3
"""Independent verifier for the P187 W01 row/table endpoint audit."""

from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
PROBLEM = ROOT / "problem_187_fermat_rounding_policy_row_level_endpoint_audit"
WORKSTREAM = PROBLEM / "workstreams" / "P187-W02-row-table-independent-verifier"

W01_REPORT = PROBLEM / "workstreams" / "P187-W01-row-level-endpoint-audit" / "p187_w01_row_level_endpoint_audit_report.json"
W01_TABLE = PROBLEM / "workstreams" / "P187-W01-row-level-endpoint-audit" / "p187_w01_endpoint_audit_table.md"
MANIFEST = PROBLEM / "artifacts" / "manifest.json"
REPORT = WORKSTREAM / "p187_w02_verification_report.json"
RESULT = WORKSTREAM / "RESULT.md"
SCRIPT = WORKSTREAM / "p187_w02_independent_verifier.py"

P111_VARIANTS = ROOT / "problem_111_fermat_window_rounding_endpoint_policy_gate" / "workstreams" / "P111-W01-rounding-endpoint-policy-linter" / "rounding_endpoint_variant_specs.json"
P111_REPORT = ROOT / "problem_111_fermat_window_rounding_endpoint_policy_gate" / "workstreams" / "P111-W01-rounding-endpoint-policy-linter" / "rounding_endpoint_linter_report.json"
P174_REPORT = ROOT / "problem_174_fermat_window_endpoint_normal_form_kernel" / "workstreams" / "P174-W01-fermat-endpoint-normal-form-lean-bridge" / "fermat_endpoint_normal_form_report.json"
P179_REPORT = ROOT / "problem_179_square_gap_balance_source_endpoint_regression" / "workstreams" / "P179-W01-cross-source-endpoint-regression" / "p179_w01_endpoint_regression_report.json"

W02_ID = "P187-W02-row-table-independent-verifier"
W01_ID = "P187-W01-row-level-endpoint-audit"

ALLOWED_ENDPOINT_LABELS = {
    "exact_first_success_endpoint",
    "exact_square_witness_endpoint",
    "retained_factor_payload_endpoint",
}
DISALLOWED_ENDPOINT_LABELS = {
    "aggregate_cross_check",
    "balance_only",
    "public_window_only",
    "residue_density_only",
    "rounding_policy_only",
    "source_only",
    "unjoined_fail_closed",
    "unsupported_fermat_endpoint",
}
ZERO_GUARDS = [
    "p111_variants_silently_dropped",
    "p174_rows_silently_dropped",
    "p179_rows_silently_dropped",
    "aggregate_units_row_expanded_by_guess",
    "public_window_only_rows_promoted",
    "rounding_policy_only_rows_promoted",
    "balance_only_rows_promoted",
    "source_only_rows_promoted",
    "residue_density_only_rows_promoted",
    "unsupported_fermat_endpoint_rows_promoted",
    "inherited_drift",
]


def rel(path: Path) -> str:
    return path.resolve().relative_to(ROOT).as_posix()


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def find_artifact(manifest: dict[str, Any], artifact_id: str) -> dict[str, Any]:
    for artifact in manifest.get("artifacts", []):
        if artifact.get("artifact_id") == artifact_id:
            return artifact
    raise AssertionError(f"manifest missing artifact_id {artifact_id}")


def table_sections(path: Path) -> dict[str, list[dict[str, str]]]:
    sections: dict[str, list[dict[str, str]]] = {}
    current: str | None = None
    rows: list[list[str]] = []

    def flush() -> None:
        nonlocal rows
        if current and rows:
            header = rows[0]
            body = []
            for row in rows[2:]:
                if len(row) == len(header):
                    body.append(dict(zip(header, row)))
            sections[current] = body
        rows = []

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if line.startswith("## "):
            flush()
            current = line[3:].strip()
        elif current and line.startswith("|"):
            rows.append([cell.strip().replace(",", "") for cell in line.strip("|").split("|")])
    flush()
    return sections


def as_int(value: str) -> int:
    return int(value.replace(",", "").strip())


def compare_dict(name: str, actual: dict[str, Any], expected: dict[str, Any], failures: list[str]) -> None:
    if actual != expected:
        failures.append(f"{name} mismatch: actual={actual!r} expected={expected!r}")


def recompute_row_counters(rows: list[dict[str, Any]]) -> dict[str, Any]:
    label_counts = dict(sorted(Counter(row["endpoint_label"] for row in rows).items()))
    verdict_counts = {
        "endpoint_rows": sum(1 for row in rows if row.get("endpoint_permission") is True and not row.get("fail_closed")),
        "fail_closed_rows": sum(1 for row in rows if row.get("fail_closed") is True),
        "nonendpoint_rows": sum(1 for row in rows if row.get("endpoint_permission") is False and not row.get("fail_closed")),
    }
    p111_rows = [row for row in rows if row.get("source") == "P111"]
    p174_rows = [row for row in rows if row.get("source") == "P174"]
    p179_rows = [row for row in rows if row.get("source") == "P179"]
    return {
        "label_counts": label_counts,
        "verdict_counts": verdict_counts,
        "p111_source_class_counts": dict(sorted(Counter(row["source_class"] for row in p111_rows).items())),
        "p111_variant_family_counts": dict(sorted(Counter(row["variant_family"] for row in p111_rows).items())),
        "p174_final_verdict_counts": dict(sorted(Counter(row["final_verdict"] for row in p174_rows).items())),
        "p179_final_verdict_counts": dict(sorted(Counter(row["final_verdict"] for row in p179_rows).items())),
        "coverage": {
            "normalized_total_rows": len(rows),
            "p111_variant_rows": len(p111_rows),
            "p174_retained_rows": len(p174_rows),
            "p174_aggregate_cross_checks": sum(1 for row in p174_rows if row.get("endpoint_label") == "aggregate_cross_check"),
            "p174_p111_aggregate_multiplicity": sum(
                int(row.get("multiplicity", 0))
                for row in p174_rows
                if row.get("endpoint_label") == "aggregate_cross_check"
            ),
            "p179_retained_rows_or_aggregate_units": len(p179_rows),
            "p179_aggregate_only_units": sum(1 for row in p179_rows if row.get("aggregate_only") is True),
        },
    }


def verify_table(w01: dict[str, Any], row_counters: dict[str, Any], failures: list[str]) -> dict[str, Any]:
    sections = table_sections(W01_TABLE)
    table_check: dict[str, Any] = {}

    coverage_rows = sections.get("Coverage", [])
    expected_coverage = {
        "P111 variants": {
            "rows": str(w01["predecessor_coverage"]["p111_variant_rows"]),
            "aggregate_only_units": "0",
            "multiplicity_note": "one normalized row per stable variant_id",
        },
        "P174 retained rows": {
            "rows": str(w01["predecessor_coverage"]["p174_retained_rows"]),
            "aggregate_only_units": str(w01["predecessor_coverage"]["p174_aggregate_cross_checks"]),
            "multiplicity_note": "P111 aggregate cross-check multiplicity 405",
        },
        "P179 retained rows/units": {
            "rows": str(w01["predecessor_coverage"]["p179_retained_rows_or_aggregate_units"]),
            "aggregate_only_units": str(w01["predecessor_coverage"]["p179_aggregate_only_units"]),
            "multiplicity_note": "aggregate-only units retained not row-expanded",
        },
    }
    actual_coverage = {row["source"]: {key: row[key] for key in row if key != "source"} for row in coverage_rows}
    compare_dict("table coverage", actual_coverage, expected_coverage, failures)
    table_check["coverage"] = actual_coverage

    table_labels = {row["endpoint_label"]: as_int(row["count"]) for row in sections.get("Endpoint Labels", [])}
    compare_dict("table endpoint labels", dict(sorted(table_labels.items())), row_counters["label_counts"], failures)
    table_check["endpoint_labels"] = dict(sorted(table_labels.items()))

    table_verdicts = {row["verdict"]: as_int(row["count"]) for row in sections.get("Verdict Counts", [])}
    compare_dict("table verdict counts", dict(sorted(table_verdicts.items())), row_counters["verdict_counts"], failures)
    table_check["verdict_counts"] = dict(sorted(table_verdicts.items()))

    table_guards = {row["guard"]: as_int(row["value"]) for row in sections.get("Guard Counters", [])}
    expected_guards = {key: w01["guard_counters"][key] for key in ZERO_GUARDS}
    compare_dict("table guard counters", table_guards, expected_guards, failures)
    table_check["guard_counters"] = table_guards
    return table_check


def verify_hashes(w01: dict[str, Any], manifest: dict[str, Any], failures: list[str]) -> dict[str, Any]:
    artifact = find_artifact(manifest, W01_ID)
    manifest_sha = artifact.get("sha256", {})
    checked: dict[str, dict[str, str]] = {}
    for path_text in artifact.get("input_paths", []) + artifact.get("output_paths", []):
        path = ROOT / path_text
        actual = sha256(path)
        expected_manifest = manifest_sha.get(path_text)
        if expected_manifest != actual:
            failures.append(f"manifest sha mismatch for {path_text}: actual={actual} expected={expected_manifest}")
        item = {"actual_sha256": actual, "manifest_sha256": str(expected_manifest)}
        if path_text in w01.get("input_sha256", {}):
            expected_w01 = w01["input_sha256"][path_text]
            item["w01_report_sha256"] = expected_w01
            if expected_w01 != actual:
                failures.append(f"W01 report input sha mismatch for {path_text}: actual={actual} expected={expected_w01}")
        checked[path_text] = item
    return checked


def verify_predecessors(w01: dict[str, Any], failures: list[str]) -> dict[str, Any]:
    p111_variants = load_json(P111_VARIANTS)
    p111_report = load_json(P111_REPORT)
    p174 = load_json(P174_REPORT)
    p179 = load_json(P179_REPORT)

    variants = p111_variants["variants"]
    variant_ids = [variant["variant_id"] for variant in variants]
    p174_aggregate_rows = [
        row for row in p174["rows"]
        if row.get("final_verdict") == "deny_rounding_policy_only" and row.get("multiplicity") == 405
    ]

    facts = {
        "p111_unique_variant_ids": len(set(variant_ids)),
        "p111_variant_rows": len(variants),
        "p111_linter_generated_variant_count": p111_report["counts"]["generated_variant_count"],
        "p111_endpoint_source_mismatch_count": p111_report["counts"]["endpoint_source_mismatch_count"],
        "p111_public_strict_reduction_count": p111_report["counts"]["public_strict_reduction_count"],
        "p111_source_class_counts": dict(sorted(Counter(variant["source_class"] for variant in variants).items())),
        "p111_variant_family_counts": dict(sorted(Counter(variant["variant_family"] for variant in variants).items())),
        "p174_row_count": p174["row_count"],
        "p174_rows_length": len(p174["rows"]),
        "p174_p111_aggregate_rows": len(p174_aggregate_rows),
        "p174_p111_aggregate_multiplicity": sum(row["multiplicity"] for row in p174_aggregate_rows),
        "p174_inherited_drift_counters": p174["inherited_drift_counters"],
        "p179_rows_length": len(p179["rows"]),
        "p179_aggregate_only_units": sum(1 for row in p179["rows"] if row.get("aggregate_only") is True),
        "p179_aggregate_only_counts": p179["aggregate_only_counts"],
        "p179_guard_totals": p179["guard_totals"],
    }

    expected = {
        "p111_unique_variant_ids": 405,
        "p111_variant_rows": 405,
        "p111_linter_generated_variant_count": 405,
        "p111_endpoint_source_mismatch_count": 0,
        "p111_public_strict_reduction_count": 0,
        "p111_source_class_counts": w01["predecessor_expected_facts"]["p111_source_class_counts"],
        "p111_variant_family_counts": w01["p111_variant_family_counts"],
        "p174_row_count": 33,
        "p174_rows_length": 33,
        "p174_p111_aggregate_rows": 1,
        "p174_p111_aggregate_multiplicity": 405,
        "p174_inherited_drift_counters": {
            "p078_mismatch_count": 0,
            "p090_recurrence_mismatch_count": 0,
            "p111_endpoint_source_mismatch_count": 0,
        },
        "p179_rows_length": 2534,
        "p179_aggregate_only_units": 11,
        "p179_aggregate_only_counts": {"P129": 1, "P152": 1, "P171": 9},
        "p179_guard_totals": {key: 0 for key in p179["guard_totals"]},
    }
    compare_dict("predecessor stable facts", facts, expected, failures)
    if p179["final_verdict_counts"] != w01["p179_final_verdict_counts"]:
        failures.append("P179 final verdict counts do not match W01 inherited P179 counts")
    return {"facts": facts, "expected": expected}


def verify_endpoint_policy(rows: list[dict[str, Any]], failures: list[str]) -> dict[str, int]:
    counters = Counter()
    for row in rows:
        label = row.get("endpoint_label")
        permission = row.get("endpoint_permission")
        fail_closed = row.get("fail_closed")
        if label in ALLOWED_ENDPOINT_LABELS:
            if permission is not True or fail_closed:
                counters["allowed_label_without_endpoint_permission"] += 1
                failures.append(f"allowed endpoint label not endpoint-permitted: {row.get('audit_row_id')}")
        else:
            if permission is True:
                counters["non_endpoint_label_promoted"] += 1
                failures.append(f"non-endpoint label promoted: {row.get('audit_row_id')} label={label}")
        if label in DISALLOWED_ENDPOINT_LABELS and permission is True:
            counters[f"{label}_promoted"] += 1
        if row.get("aggregate_only") is True and permission is True:
            counters["aggregate_only_promoted"] += 1
            failures.append(f"aggregate-only row promoted: {row.get('audit_row_id')}")
        if label == "unjoined_fail_closed" and (permission is True or fail_closed is not True):
            counters["unjoined_not_fail_closed"] += 1
            failures.append(f"unjoined row did not fail closed: {row.get('audit_row_id')}")
    for label in DISALLOWED_ENDPOINT_LABELS:
        counters.setdefault(f"{label}_promoted", 0)
    counters.setdefault("allowed_label_without_endpoint_permission", 0)
    counters.setdefault("non_endpoint_label_promoted", 0)
    counters.setdefault("aggregate_only_promoted", 0)
    counters.setdefault("unjoined_not_fail_closed", 0)
    return dict(sorted(counters.items()))


def build_report() -> dict[str, Any]:
    failures: list[str] = []
    w01 = load_json(W01_REPORT)
    manifest = load_json(MANIFEST)
    rows = w01["rows"]

    row_counters = recompute_row_counters(rows)
    compare_dict("coverage", row_counters["coverage"], w01["predecessor_coverage"], failures)
    if len(rows) != w01["predecessor_coverage"]["normalized_total_rows"]:
        failures.append("rows length does not equal normalized_total_rows")
    compare_dict("endpoint label counts", row_counters["label_counts"], w01["endpoint_label_counts"], failures)
    compare_dict("endpoint verdict counts", row_counters["verdict_counts"], w01["endpoint_verdict_counts"], failures)
    compare_dict("P111 source-class counts", row_counters["p111_source_class_counts"], w01["p111_source_class_counts"], failures)
    compare_dict("P111 variant-family counts", row_counters["p111_variant_family_counts"], w01["p111_variant_family_counts"], failures)
    compare_dict("P174 final verdict counts", row_counters["p174_final_verdict_counts"], w01["p174_final_verdict_counts"], failures)
    compare_dict("P179 final verdict counts", row_counters["p179_final_verdict_counts"], w01["p179_final_verdict_counts"], failures)
    for guard in ZERO_GUARDS:
        if w01["guard_counters"].get(guard) != 0:
            failures.append(f"W01 guard counter {guard} is not zero")
    expected_family_counts = {
        label: row_counters["label_counts"][label]
        for label in ALLOWED_ENDPOINT_LABELS
    }
    compare_dict(
        "endpoint evidence family guard",
        dict(sorted(w01["guard_counters"]["total_endpoint_rows_by_endpoint_evidence_family"].items())),
        dict(sorted(expected_family_counts.items())),
        failures,
    )

    hashes = verify_hashes(w01, manifest, failures)
    table_check = verify_table(w01, row_counters, failures)
    predecessor_check = verify_predecessors(w01, failures)
    endpoint_policy = verify_endpoint_policy(rows, failures)

    report = {
        "artifact_id": W02_ID,
        "problem_id": "problem_187",
        "status": "passed" if not failures else "failed",
        "checks": {
            "w01_manifest_hashes": {"status": "passed", "checked_paths": hashes} if not [
                failure for failure in failures if "sha mismatch" in failure
            ] else {"status": "failed", "checked_paths": hashes},
            "w01_internal_consistency": {
                "row_counters": row_counters,
                "zero_guard_counters_checked": ZERO_GUARDS,
            },
            "w01_table_consistency": table_check,
            "predecessor_boundary_checks": predecessor_check,
            "endpoint_policy_checks": endpoint_policy,
        },
        "pass_fail_counters": {
            "failure_count": len(failures),
            "hash_paths_checked": len(hashes),
            "normalized_rows_checked": len(rows),
            "non_endpoint_label_promotions": endpoint_policy["non_endpoint_label_promoted"],
            "aggregate_only_promotions": endpoint_policy["aggregate_only_promoted"],
            "unjoined_fail_closed_policy_mismatches": endpoint_policy["unjoined_not_fail_closed"],
        },
        "claim_boundary": [
            "Verifier-only check over named local W01/P111/P174/P179 artifacts.",
            "No new Fermat search, close-prime scan, public-N factor recovery, practical RSA break, asymptotic speed-up, Coppersmith/lattice/GNFS improvement, GPU, remote compute, paid API, private credential, bounty, or leaderboard claim.",
        ],
        "failures": failures,
    }
    return report


def write_report(report: dict[str, Any]) -> None:
    REPORT.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def update_manifest(report: dict[str, Any]) -> None:
    manifest = load_json(MANIFEST)
    sha_paths = [
        W01_REPORT,
        W01_TABLE,
        P111_VARIANTS,
        P111_REPORT,
        P174_REPORT,
        P179_REPORT,
        SCRIPT,
        REPORT,
    ]
    if RESULT.exists():
        sha_paths.append(RESULT)
    entry = {
        "artifact_id": W02_ID,
        "created_at": "2026-05-23T03:46:20Z",
        "description": "Independent verifier for W01 row-level endpoint audit report, compact table, manifest digests, and predecessor count/digest assumptions.",
        "commands": [
            "python3 problem_187_fermat_rounding_policy_row_level_endpoint_audit/workstreams/P187-W02-row-table-independent-verifier/p187_w02_independent_verifier.py --self-test --update-manifest"
        ],
        "input_paths": [
            rel(W01_REPORT),
            rel(W01_TABLE),
            rel(P111_VARIANTS),
            rel(P111_REPORT),
            rel(P174_REPORT),
            rel(P179_REPORT),
        ],
        "output_paths": [
            rel(SCRIPT),
            rel(REPORT),
            rel(RESULT),
        ],
        "pass_fail_counters": report["pass_fail_counters"],
        "verification_status": report["status"],
        "sha256": {rel(path): sha256(path) for path in sha_paths if path.exists()},
        "self_referential_manifest_note": "The manifest file itself is parsed by the verifier but is not included in this artifact sha256 map to avoid a self-referential digest.",
    }
    artifacts = [artifact for artifact in manifest.get("artifacts", []) if artifact.get("artifact_id") != W02_ID]
    artifacts.append(entry)
    manifest["artifacts"] = artifacts
    MANIFEST.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="run verifier checks and write the JSON report")
    parser.add_argument("--update-manifest", action="store_true", help="update artifacts/manifest.json with this verifier artifact")
    args = parser.parse_args()
    if not args.self_test:
        parser.error("--self-test is required")
    report = build_report()
    write_report(report)
    if args.update_manifest:
        update_manifest(report)
    print(f"{W02_ID}: {report['status']} ({report['pass_fail_counters']['failure_count']} failures)")
    return 0 if report["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
