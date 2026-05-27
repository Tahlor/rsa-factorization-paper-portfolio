#!/usr/bin/env python3
"""P109 witness-payload gate for inherited Coppersmith readiness rows."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
PROBLEM = ROOT / "problem_109_coppersmith_readiness_witness_payload_gate"
WORKSTREAM = PROBLEM / "workstreams" / "P109-W01-witness-payload-linter"
REPORT_PATH = WORKSTREAM / "p109_witness_payload_report.json"
TABLE_PATH = WORKSTREAM / "p109_required_field_table.csv"
MANIFEST_PATH = PROBLEM / "artifacts" / "manifest.json"

INPUT_PATHS = {
    "p085": ROOT
    / "problem_85_coppersmith_template_support_readiness_gate"
    / "workstreams"
    / "P085-W01-coppersmith-template-readiness-linter"
    / "coppersmith_template_readiness_verdicts.json",
    "p097_fixture": ROOT
    / "problem_97_coppersmith_readiness_positive_control_fixture_gate"
    / "workstreams"
    / "P097-W01-positive-control-fixture-gate"
    / "p097_positive_control_fixture_report.json",
    "p079_replay": ROOT
    / "problem_79_coppersmith_sumset_support_lower_bound_formal_gate"
    / "workstreams"
    / "P079-W01-support-sumset-lower-bound-formal-gate"
    / "support_sumset_replay_result.json",
}

LEAN_PATH = (
    ROOT
    / "problem_79_coppersmith_sumset_support_lower_bound_formal_gate"
    / "workstreams"
    / "P079-W01-support-sumset-lower-bound-formal-gate"
    / "SupportSumsetLowerBound.lean"
)

EXPECTED_COUNTS = {"p085": 12, "p097_fixture": 7, "p079_replay": 7}
DECLARED_SOURCE_ONLY = {"control_declared_source_only"}
DIRECT_BASELINE_DOMINATED = {"direct_baseline_dominated"}

REQUIRED_FIELD_SPEC = [
    {
        "field": "source_label",
        "description": "Named source label or source class is present.",
        "missing_reason_code": "missing_source_label",
    },
    {
        "field": "support_duplicate_free",
        "description": "Finite monomial support is nonempty and duplicate-free.",
        "missing_reason_code": "missing_duplicate_free_support",
    },
    {
        "field": "sumset_metrics",
        "description": "Support size plus pair/triple sumset sizes are present, or a fixed inapplicability reason is present.",
        "missing_reason_code": "missing_sumset_metrics",
    },
    {
        "field": "formal_coverage_status",
        "description": "Formal or replay coverage status is explicit and not missing.",
        "missing_reason_code": "missing_formal_coverage_status",
    },
    {
        "field": "direct_baseline_comparison",
        "description": "Direct-baseline comparison label and reason code are explicit.",
        "missing_reason_code": "missing_direct_baseline_comparison",
    },
    {
        "field": "root_witness_source",
        "description": "An explicit source for the root witness payload is present.",
        "missing_reason_code": "missing_root_witness_source",
    },
    {
        "field": "endpoint_certificate",
        "description": "An explicit endpoint certificate for checking root recovery is present.",
        "missing_reason_code": "missing_endpoint_certificate",
    },
]

REASON_CODE_VOCABULARY = [
    "direct_baseline_control_only",
    "direct_baseline_dominated",
    "direct_baseline_missing",
    "direct_baseline_present_classification_only",
    "formal_p079_covered",
    "formal_p079_missing",
    "missing_direct_baseline_comparison",
    "missing_duplicate_free_support",
    "missing_endpoint_certificate",
    "missing_formal_coverage_status",
    "missing_root_witness_source",
    "missing_source_label",
    "missing_sumset_metrics",
    "source_declared_nonpublic",
    "source_missing_or_unknown",
    "source_public_product_rewrite",
    "source_redundant_or_overlapping_declared_leak",
    "support_duplicate_or_count_mismatch",
    "support_finite_nonempty_duplicate_free",
    "support_missing_or_empty",
]


def rel(path: Path) -> str:
    return str(path.resolve().relative_to(ROOT))


def read_json(path: Path, label: str) -> Any:
    if not path.exists():
        raise SystemExit(f"{label}: missing input {rel(path)}")
    try:
        with path.open("r", encoding="utf-8") as handle:
            return json.load(handle)
    except json.JSONDecodeError as exc:
        raise SystemExit(f"{label}: invalid JSON in {rel(path)}: {exc}") from exc


def require(row: dict[str, Any], fields: list[str], label: str) -> None:
    missing = [field for field in fields if field not in row]
    if missing:
        name = row.get("name", "<missing-name>")
        raise SystemExit(f"{label}: row {name!r} lacks required fields {missing}")


def as_bool(value: Any) -> bool:
    return bool(value)


def nonblank(value: Any) -> bool:
    return value is not None and value != "" and value != []


def has_sumset_metrics(row: dict[str, Any]) -> bool:
    fields = ("support_size", "pair_sumset_size", "triple_sumset_size")
    return all(isinstance(row.get(field), int) and row[field] >= 0 for field in fields)


def normalize_evidence_paths(value: Any) -> list[str]:
    paths: list[str] = []
    if isinstance(value, str):
        paths.append(value)
    elif isinstance(value, list):
        paths.extend(item for item in value if isinstance(item, str))
    elif isinstance(value, dict):
        for item in value.values():
            paths.extend(normalize_evidence_paths(item))
    return sorted(dict.fromkeys(paths))


def p079_direct_reason(label: str) -> str:
    if label == "allow_declared_source_control_only":
        return "direct_baseline_control_only"
    if label == "reject_direct_enumeration_dominated":
        return "direct_baseline_dominated"
    if label:
        return "direct_baseline_present_classification_only"
    return "direct_baseline_missing"


def p079_source_reason(source_class: str) -> str:
    if source_class == "public_product_rewrite":
        return "source_public_product_rewrite"
    if source_class == "overlapping_or_redundant_leak":
        return "source_redundant_or_overlapping_declared_leak"
    if source_class:
        return "source_declared_nonpublic"
    return "source_missing_or_unknown"


def p079_inherited_verdict(source_reason: str, direct_reason: str) -> str:
    if source_reason == "source_public_product_rewrite":
        return "reject_public_rewrite"
    if source_reason == "source_redundant_or_overlapping_declared_leak":
        return "reject_redundant_source"
    if direct_reason == "direct_baseline_dominated":
        return "reject_direct_baseline_dominated"
    if direct_reason == "direct_baseline_control_only":
        return "control_declared_source_only"
    if direct_reason == "direct_baseline_missing":
        return "reject_missing_direct_baseline"
    return "classification_only_from_p079_replay"


def required_status(row: dict[str, Any]) -> dict[str, bool]:
    return {
        "source_label": nonblank(row["source_label"]) and row["source_reason_code"] != "source_missing_or_unknown",
        "support_duplicate_free": row["support_duplicate_free"] is True and row["support_size"] > 0,
        "sumset_metrics": has_sumset_metrics(row),
        "formal_coverage_status": nonblank(row["formal_coverage_status"])
        and row["formal_coverage_status"] != "formal_p079_missing",
        "direct_baseline_comparison": nonblank(row["direct_baseline_label"])
        and row["direct_baseline_reason_code"] != "direct_baseline_missing",
        "root_witness_source": nonblank(row["root_witness_source"]),
        "endpoint_certificate": nonblank(row["endpoint_certificate"]),
    }


def apply_payload_gate(row: dict[str, Any]) -> dict[str, Any]:
    statuses = required_status(row)
    missing_codes = [
        spec["missing_reason_code"]
        for spec in REQUIRED_FIELD_SPEC
        if not statuses[spec["field"]]
    ]
    inherited = row["inherited_verdict"]
    inherited_reasons = set(row["inherited_reason_codes"])
    block_reasons = list(missing_codes)
    if inherited in DECLARED_SOURCE_ONLY:
        block_reasons.append("inherited_declared_source_only")
    if inherited_reasons & DIRECT_BASELINE_DOMINATED:
        block_reasons.append("inherited_direct_baseline_dominated")

    ready = not block_reasons
    if ready:
        verdict = "root_recovery_ready"
    elif "missing_root_witness_source" in missing_codes or "missing_endpoint_certificate" in missing_codes:
        verdict = "reject_missing_witness_payload"
    elif missing_codes:
        verdict = "reject_missing_required_fields"
    elif "inherited_direct_baseline_dominated" in block_reasons:
        verdict = "reject_direct_baseline_dominated"
    else:
        verdict = "control_declared_source_only"

    return {
        "required_field_status": statuses,
        "payload_field_status": {
            "root_witness_source_present": statuses["root_witness_source"],
            "endpoint_certificate_present": statuses["endpoint_certificate"],
            "all_payload_fields_present": statuses["root_witness_source"] and statuses["endpoint_certificate"],
        },
        "payload_gate_verdict": verdict,
        "payload_gate_reason_codes": block_reasons,
        "root_recovery_ready": ready,
    }


def normalize_p085(data: dict[str, Any]) -> list[dict[str, Any]]:
    rows = data.get("rows")
    if not isinstance(rows, list) or len(rows) != EXPECTED_COUNTS["p085"]:
        raise SystemExit(f"p085: expected {EXPECTED_COUNTS['p085']} rows, found {len(rows) if isinstance(rows, list) else 'non-list'}")
    required = [
        "name",
        "source_class",
        "source_reason_code",
        "support_duplicate_free",
        "support_size",
        "pair_sumset_size",
        "triple_sumset_size",
        "formal_coverage_reason_code",
        "direct_baseline_label",
        "direct_baseline_reason_code",
        "readiness_verdict",
        "reason_codes",
        "variables",
        "evidence_paths",
    ]
    normalized = []
    for row in rows:
        require(row, required, "p085")
        n = {
            "name": row["name"],
            "origin": "p085",
            "source_label": row.get("source_class_or_taxonomy") or row["source_class"],
            "source_class": row["source_class"],
            "variables": row["variables"],
            "support_size": row["support_size"],
            "pair_sumset_size": row["pair_sumset_size"],
            "triple_sumset_size": row["triple_sumset_size"],
            "support_duplicate_free": row["support_duplicate_free"],
            "formal_coverage_status": row["formal_coverage_reason_code"],
            "direct_baseline_label": row["direct_baseline_label"],
            "direct_baseline_reason_code": row["direct_baseline_reason_code"],
            "inherited_verdict": row["readiness_verdict"],
            "inherited_reason_codes": list(row["reason_codes"]),
            "source_reason_code": row["source_reason_code"],
            "support_reason_code": row["support_reason_code"],
            "root_witness_source": row.get("root_witness_source"),
            "endpoint_certificate": row.get("endpoint_certificate"),
            "evidence_paths": sorted(
                dict.fromkeys([rel(INPUT_PATHS["p085"]), *normalize_evidence_paths(row["evidence_paths"])])
            ),
        }
        normalized.append({**n, **apply_payload_gate(n)})
    return normalized


def normalize_p097(data: dict[str, Any]) -> list[dict[str, Any]]:
    rows = data.get("fixture_rows")
    if not isinstance(rows, list) or len(rows) != EXPECTED_COUNTS["p097_fixture"]:
        raise SystemExit(
            f"p097_fixture: expected {EXPECTED_COUNTS['p097_fixture']} rows, found {len(rows) if isinstance(rows, list) else 'non-list'}"
        )
    required = [
        "name",
        "source_class",
        "source_reason_code",
        "support_duplicate_free",
        "support_size",
        "pair_sumset_size",
        "triple_sumset_size",
        "formal_coverage_reason_code",
        "direct_baseline_label",
        "direct_baseline_reason_code",
        "observed_verdict",
        "reason_codes",
        "variables",
        "evidence_paths",
    ]
    normalized = []
    for row in rows:
        require(row, required, "p097_fixture")
        n = {
            "name": row["name"],
            "origin": "p097_fixture",
            "source_label": row["source_class"],
            "source_class": row["source_class"],
            "variables": row["variables"],
            "support_size": row["support_size"],
            "pair_sumset_size": row["pair_sumset_size"],
            "triple_sumset_size": row["triple_sumset_size"],
            "support_duplicate_free": row["support_duplicate_free"],
            "formal_coverage_status": row["formal_coverage_reason_code"],
            "direct_baseline_label": row["direct_baseline_label"],
            "direct_baseline_reason_code": row["direct_baseline_reason_code"],
            "inherited_verdict": row["observed_verdict"],
            "inherited_reason_codes": list(row["reason_codes"]),
            "source_reason_code": row["source_reason_code"],
            "support_reason_code": row["support_reason_code"],
            "root_witness_source": row.get("root_witness_source"),
            "endpoint_certificate": row.get("endpoint_certificate"),
            "evidence_paths": sorted(
                dict.fromkeys([rel(INPUT_PATHS["p097_fixture"]), *normalize_evidence_paths(row["evidence_paths"])])
            ),
        }
        normalized.append({**n, **apply_payload_gate(n)})
    return normalized


def normalize_p079(data: dict[str, Any]) -> list[dict[str, Any]]:
    rows = data.get("rows")
    if not isinstance(rows, list) or len(rows) != EXPECTED_COUNTS["p079_replay"]:
        raise SystemExit(
            f"p079_replay: expected {EXPECTED_COUNTS['p079_replay']} rows, found {len(rows) if isinstance(rows, list) else 'non-list'}"
        )
    required = [
        "name",
        "source_class",
        "duplicate_support",
        "nonempty_support",
        "support_size",
        "pair_sumset_size",
        "triple_sumset_size",
        "mismatch_status",
        "p057_decision_label",
        "variables",
    ]
    normalized = []
    for row in rows:
        require(row, required, "p079_replay")
        direct_reason = p079_direct_reason(row["p057_decision_label"])
        source_reason = p079_source_reason(row["source_class"])
        support_ok = row["nonempty_support"] is True and row["duplicate_support"] is False
        support_reason = "support_finite_nonempty_duplicate_free" if support_ok else "support_duplicate_or_count_mismatch"
        formal_reason = "formal_p079_covered" if row["mismatch_status"] == "pass" else "formal_p079_missing"
        inherited_reason_codes = [source_reason, support_reason, formal_reason, direct_reason]
        n = {
            "name": row["name"],
            "origin": "p079_replay",
            "source_label": row.get("taxonomy_class") or row["source_class"],
            "source_class": row["source_class"],
            "variables": row["variables"],
            "support_size": row["support_size"],
            "pair_sumset_size": row["pair_sumset_size"],
            "triple_sumset_size": row["triple_sumset_size"],
            "support_duplicate_free": support_ok,
            "formal_coverage_status": formal_reason,
            "direct_baseline_label": row["p057_decision_label"],
            "direct_baseline_reason_code": direct_reason,
            "inherited_verdict": p079_inherited_verdict(source_reason, direct_reason),
            "inherited_reason_codes": inherited_reason_codes,
            "source_reason_code": source_reason,
            "support_reason_code": support_reason,
            "root_witness_source": row.get("root_witness_source"),
            "endpoint_certificate": row.get("endpoint_certificate"),
            "evidence_paths": sorted(dict.fromkeys([rel(INPUT_PATHS["p079_replay"]), rel(LEAN_PATH)])),
        }
        normalized.append({**n, **apply_payload_gate(n)})
    return normalized


def count_by(rows: list[dict[str, Any]], key: str) -> dict[str, int]:
    return dict(sorted(Counter(str(row[key]) for row in rows).items()))


def count_reason_codes(rows: list[dict[str, Any]], key: str) -> dict[str, int]:
    counts: Counter[str] = Counter()
    for row in rows:
        counts.update(row[key])
    return dict(sorted(counts.items()))


def build_report() -> dict[str, Any]:
    p085 = read_json(INPUT_PATHS["p085"], "p085")
    p097 = read_json(INPUT_PATHS["p097_fixture"], "p097_fixture")
    p079 = read_json(INPUT_PATHS["p079_replay"], "p079_replay")

    rows = normalize_p085(p085) + normalize_p097(p097) + normalize_p079(p079)
    seen = set()
    for row in rows:
        key = (row["origin"], row["name"])
        if key in seen:
            raise SystemExit(f"duplicate normalized row identity {key}")
        seen.add(key)

    root_ready_rows = [row for row in rows if row["payload_gate_verdict"] == "root_recovery_ready"]
    declared_source_ready = [
        row["name"]
        for row in root_ready_rows
        if row["inherited_verdict"] in DECLARED_SOURCE_ONLY
    ]
    direct_dominated_ready = [
        row["name"]
        for row in root_ready_rows
        if set(row["inherited_reason_codes"]) & DIRECT_BASELINE_DOMINATED
    ]

    aggregate_required: Counter[str] = Counter()
    for row in rows:
        for field, present in row["required_field_status"].items():
            aggregate_required[f"{field}={'present' if present else 'missing'}"] += 1

    report = {
        "artifact": "P109-W01-witness-payload-linter",
        "problem_id": "problem_109",
        "work_order_id": "P109-W01-witness-payload-linter",
        "input_paths": {key: rel(path) for key, path in INPUT_PATHS.items()},
        "parameters": {
            "expected_counts": EXPECTED_COUNTS,
            "ready_verdict": "root_recovery_ready",
            "fail_closed_missing_payload_verdict": "reject_missing_witness_payload",
            "lean_check_requested": False,
        },
        "required_field_spec": REQUIRED_FIELD_SPEC,
        "reason_code_vocabulary": REASON_CODE_VOCABULARY,
        "row_counts": {
            "p085": sum(1 for row in rows if row["origin"] == "p085"),
            "p097_fixture": sum(1 for row in rows if row["origin"] == "p097_fixture"),
            "p079_replay": sum(1 for row in rows if row["origin"] == "p079_replay"),
            "total": len(rows),
        },
        "aggregate_counts": {
            "by_origin": count_by(rows, "origin"),
            "by_inherited_verdict": count_by(rows, "inherited_verdict"),
            "by_payload_gate_verdict": count_by(rows, "payload_gate_verdict"),
            "inherited_reason_codes": count_reason_codes(rows, "inherited_reason_codes"),
            "payload_gate_reason_codes": count_reason_codes(rows, "payload_gate_reason_codes"),
            "required_field_presence": dict(sorted(aggregate_required.items())),
            "missing_root_witness_source": sum(
                1 for row in rows if not row["required_field_status"]["root_witness_source"]
            ),
            "missing_endpoint_certificate": sum(
                1 for row in rows if not row["required_field_status"]["endpoint_certificate"]
            ),
            "root_recovery_ready_rows": len(root_ready_rows),
        },
        "fail_closed_checks": {
            "zero_declared_source_only_root_recovery_ready": len(declared_source_ready) == 0,
            "zero_direct_baseline_dominated_root_recovery_ready": len(direct_dominated_ready) == 0,
            "declared_source_only_root_recovery_ready_rows": declared_source_ready,
            "direct_baseline_dominated_root_recovery_ready_rows": direct_dominated_ready,
            "pass": len(declared_source_ready) == 0 and len(direct_dominated_ready) == 0,
        },
        "claim_boundary": (
            "Finite witness-payload classification for named P085/P097/P079 Coppersmith-readiness rows only; "
            "no lattice reduction, Coppersmith root recovery, endpoint factorization, ordinary-RSA leakage, "
            "or practical RSA break is claimed."
        ),
        "rows": rows,
    }
    return report


def write_report(report: dict[str, Any]) -> None:
    WORKSTREAM.mkdir(parents=True, exist_ok=True)
    with REPORT_PATH.open("w", encoding="utf-8") as handle:
        json.dump(report, handle, indent=2, sort_keys=True)
        handle.write("\n")
    fieldnames = [
        "origin",
        "name",
        "source_label",
        "support_duplicate_free",
        "sumset_metrics",
        "formal_coverage_status",
        "direct_baseline_comparison",
        "root_witness_source",
        "endpoint_certificate",
        "payload_gate_verdict",
        "payload_gate_reason_codes",
    ]
    with TABLE_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in report["rows"]:
            statuses = row["required_field_status"]
            writer.writerow(
                {
                    "origin": row["origin"],
                    "name": row["name"],
                    "source_label": statuses["source_label"],
                    "support_duplicate_free": statuses["support_duplicate_free"],
                    "sumset_metrics": statuses["sumset_metrics"],
                    "formal_coverage_status": statuses["formal_coverage_status"],
                    "direct_baseline_comparison": statuses["direct_baseline_comparison"],
                    "root_witness_source": statuses["root_witness_source"],
                    "endpoint_certificate": statuses["endpoint_certificate"],
                    "payload_gate_verdict": row["payload_gate_verdict"],
                    "payload_gate_reason_codes": ";".join(row["payload_gate_reason_codes"]),
                }
            )


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def update_manifest() -> None:
    manifest = read_json(MANIFEST_PATH, "manifest")
    artifacts = [entry for entry in manifest.get("artifacts", []) if entry.get("work_order_id") != "P109-W01-witness-payload-linter"]
    outputs = [Path(__file__), REPORT_PATH, TABLE_PATH, WORKSTREAM / "RESULT.md"]
    entry = {
        "work_order_id": "P109-W01-witness-payload-linter",
        "artifact": "witness_payload_linter",
        "created_by": "problem_109_worker_1",
        "input_paths": {key: rel(path) for key, path in INPUT_PATHS.items()},
        "output_paths": [rel(path) for path in outputs if path.exists()],
        "command_lines": [
            f"python3 {rel(Path(__file__))} --self-test",
            f"python3 {rel(Path(__file__))} --update-manifest",
        ],
        "parameters": {
            "expected_row_counts": EXPECTED_COUNTS,
            "required_fields": [item["field"] for item in REQUIRED_FIELD_SPEC],
            "ready_verdict": "root_recovery_ready",
            "fail_closed_missing_payload_verdict": "reject_missing_witness_payload",
        },
        "sha256": {rel(path): sha256(path) for path in [*INPUT_PATHS.values(), *outputs] if path.exists()},
    }
    manifest["artifacts"] = artifacts + [entry]
    MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)
    with MANIFEST_PATH.open("w", encoding="utf-8") as handle:
        json.dump(manifest, handle, indent=2, sort_keys=True)
        handle.write("\n")


def self_test(report: dict[str, Any]) -> None:
    counts = report["row_counts"]
    for origin, expected in EXPECTED_COUNTS.items():
        if counts[origin] != expected:
            raise SystemExit(f"self-test failed: {origin} count {counts[origin]} != {expected}")
    if counts["total"] != sum(EXPECTED_COUNTS.values()):
        raise SystemExit("self-test failed: total normalized row count mismatch")
    if report["aggregate_counts"]["root_recovery_ready_rows"] != 0:
        raise SystemExit("self-test failed: expected zero root_recovery_ready rows")
    checks = report["fail_closed_checks"]
    if not checks["pass"]:
        raise SystemExit("self-test failed: fail-closed checks did not pass")
    for row in report["rows"]:
        missing_payload = (
            not row["required_field_status"]["root_witness_source"]
            or not row["required_field_status"]["endpoint_certificate"]
        )
        if missing_payload and row["payload_gate_verdict"] != "reject_missing_witness_payload":
            raise SystemExit(f"self-test failed: row {row['origin']}:{row['name']} did not fail on missing payload")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true", help="write outputs and run deterministic invariants")
    parser.add_argument("--update-manifest", action="store_true", help="write outputs and refresh artifacts/manifest.json")
    args = parser.parse_args()

    report = build_report()
    write_report(report)
    if args.self_test:
        self_test(report)
    if args.update_manifest:
        update_manifest()
    print(
        json.dumps(
            {
                "status": "pass",
                "report": rel(REPORT_PATH),
                "required_field_table": rel(TABLE_PATH),
                "row_counts": report["row_counts"],
                "payload_gate_verdicts": report["aggregate_counts"]["by_payload_gate_verdict"],
                "root_recovery_ready_rows": report["aggregate_counts"]["root_recovery_ready_rows"],
                "fail_closed_checks": report["fail_closed_checks"],
            },
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
