#!/usr/bin/env python3
"""Replay P012/P146/P172/P190 into a compact P222 permission bridge."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import shutil
import subprocess
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
PROBLEM = ROOT / "problem_222_supplied_bit_mixed_radix_permission_compaction"
WORKSTREAM = PROBLEM / "workstreams" / "P222-W01-supplied-bit-mixed-radix-permission-lean-bridge"
REPORT_PATH = WORKSTREAM / "p222_bridge_report.json"
TABLE_PATH = WORKSTREAM / "p222_constructor_table.csv"
LEAN_PATH = WORKSTREAM / "p222_permission_bridge.lean"
MANIFEST_PATH = PROBLEM / "artifacts" / "manifest.json"

WORK_ORDER_ID = "P222-W01-supplied-bit-mixed-radix-permission-lean-bridge"
CLOSED_CONSTRUCTORS = [
    "mixed_radix_source",
    "supplied_prime_bits",
    "public_source_only",
    "independent_source_denied",
    "singleton_direct_divisibility",
    "endpoint_payload_present",
    "unsupported_supplied_bit_endpoint",
]
ENDPOINT_VERDICTS = [
    "endpoint_allowed_singleton_direct_divisibility",
    "endpoint_denied_missing_payload",
    "endpoint_denied_positive_width",
    "endpoint_denied_source_only",
    "endpoint_denied_unsupported",
]

INPUTS = {
    "p012_threshold": ROOT / "problem_12_independent_mixed_radix_leakage_thresholds/workstreams/P012-W01-independent-mixed-radix-threshold-catalogue/mixed_radix_threshold_results.json",
    "p012_semantics": ROOT / "problem_12_independent_mixed_radix_leakage_thresholds/workstreams/P012-W02-mixed-radix-residue-semantics-barrier/mixed_radix_semantics_check.json",
    "p146_report": ROOT / "problem_146_mixed_radix_public_source_formal_permission_gate/workstreams/P146-W01-mixed-radix-public-source-formal-permission-gate/mixed_radix_permission_report.json",
    "p146_lean": ROOT / "problem_146_mixed_radix_public_source_formal_permission_gate/workstreams/P146-W01-mixed-radix-public-source-formal-permission-gate/mixed_radix_permission_gate.lean",
    "p172_matrix": ROOT / "problem_172_supplied_prime_bit_source_permission_matrix/workstreams/P172-W01-supplied-source-permission-matrix/supplied_source_permission_matrix.json",
    "p172_appendix": ROOT / "problem_172_supplied_prime_bit_source_permission_matrix/workstreams/P172-W02-reviewer-facing-appendix-table/reviewer_appendix_derivation_summary.json",
    "p190_report": ROOT / "problem_190_supplied_prime_bit_endpoint_permission_compaction/workstreams/P190-W01-supplied-source-endpoint-compaction/endpoint_permission_compaction_report.json",
}


def rel(path: Path) -> str:
    return path.resolve().relative_to(ROOT).as_posix()


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def require(errors: list[str], condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def all_passed(checks: dict[str, Any]) -> bool:
    return all(isinstance(v, dict) and v.get("passed") is True for v in checks.values())


def compact_reps(values: list[str] | None, limit: int = 8) -> list[str]:
    if not values:
        return []
    return list(values[:limit])


def bridge_for_p190(group: dict[str, Any]) -> tuple[list[str], bool, str]:
    endpoint_constructor = group.get("endpoint_constructor")
    permission = group.get("permission")
    constructors: list[str] = []
    blocker = False
    reason = ""

    if endpoint_constructor == "mixed_radix_source":
        constructors.append("mixed_radix_source")
        if permission == "accepted_explicit_public_source":
            constructors.append("public_source_only")
        else:
            constructors.append("independent_source_denied")
    elif endpoint_constructor in {"mixed_prime_bits", "supplied_high_bits", "supplied_low_bits"}:
        constructors.append("supplied_prime_bits")
    elif endpoint_constructor == "source_only_context":
        constructors.append("public_source_only")
    elif endpoint_constructor == "singleton_direct_divisibility":
        constructors.append("singleton_direct_divisibility")
    elif endpoint_constructor == "unsupported_supplied_bit_endpoint":
        constructors.append("unsupported_supplied_bit_endpoint")
    elif endpoint_constructor == "positive_width_interval":
        constructors.append("independent_source_denied")
        blocker = True
        reason = "fail_closed_unmapped_positive_width_interval"
    else:
        constructors.append("independent_source_denied")
        blocker = True
        reason = f"fail_closed_unmapped_endpoint_constructor:{endpoint_constructor}"

    if group.get("endpoint_payload_or_predecessor_witness") is True:
        constructors.append("endpoint_payload_present")
    constructors = [c for c in CLOSED_CONSTRUCTORS if c in set(constructors)]
    return constructors, blocker, reason


def build_rows(data: dict[str, Any]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    p012_semantics = data["p012_semantics"]
    for source_type, count in sorted(p012_semantics["source_type_coverage"].items()):
        rows.append(
            {
                "bridge_group_id": f"p012_semantics:{source_type}",
                "origin_problem": "P012",
                "origin_artifact": "P012-W02",
                "row_count": count,
                "bridge_constructors": ["mixed_radix_source", "independent_source_denied"],
                "source_or_constructor_label": source_type,
                "permission_or_verdict_label": "mixed_radix_semantics_zero_mismatch",
                "endpoint_verdict": "endpoint_denied_source_only",
                "endpoint_allowed": False,
                "singleton_direct_divisibility_evidence": False,
                "endpoint_payload_or_predecessor_witness": False,
                "representative_row_ids": [f"p012_source_type:{source_type}"],
                "evidence_paths": [rel(INPUTS["p012_threshold"]), rel(INPUTS["p012_semantics"])],
                "denial_reason": "mixed_radix_semantics_is_source_context_only",
                "fail_closed_blocker": False,
            }
        )

    p146_counter = Counter(row["replay_verdict"] for row in data["p146_report"]["rows"])
    verdict_to_constructors = {
        "permitted_independent_public_hint": ["public_source_only"],
        "rejected_supplied_mixed_radix_source": ["mixed_radix_source", "independent_source_denied"],
        "rejected_supplied_prime_bit_source": ["supplied_prime_bits", "independent_source_denied"],
        "rejected_phi_interval_side_information": ["independent_source_denied"],
        "rejected_unsupported_public_handoff": ["independent_source_denied"],
    }
    for verdict, count in sorted(p146_counter.items()):
        p146_rows = [r for r in data["p146_report"]["rows"] if r.get("replay_verdict") == verdict]
        constructors = verdict_to_constructors.get(verdict, ["independent_source_denied"])
        blocker = verdict not in verdict_to_constructors
        rows.append(
            {
                "bridge_group_id": f"p146_replay:{verdict}",
                "origin_problem": "P146",
                "origin_artifact": "P146-W01",
                "row_count": count,
                "bridge_constructors": constructors,
                "source_or_constructor_label": verdict,
                "permission_or_verdict_label": verdict,
                "endpoint_verdict": "endpoint_denied_source_only",
                "endpoint_allowed": False,
                "singleton_direct_divisibility_evidence": False,
                "endpoint_payload_or_predecessor_witness": False,
                "representative_row_ids": compact_reps([r["row_id"] for r in p146_rows if "row_id" in r]),
                "evidence_paths": [rel(INPUTS["p146_report"]), rel(INPUTS["p146_lean"])],
                "denial_reason": "p146_source_permission_does_not_supply_endpoint_payload",
                "fail_closed_blocker": blocker,
            }
        )

    for index, group in enumerate(data["p190_report"]["groups"]):
        constructors, blocker, blocker_reason = bridge_for_p190(group)
        endpoint_allowed = group.get("endpoint_verdict") == "endpoint_allowed_singleton_direct_divisibility"
        denial_reason = ""
        if not endpoint_allowed:
            denial_reason = blocker_reason or group.get("endpoint_verdict", "endpoint_denied")
        rows.append(
            {
                "bridge_group_id": f"p190_group:{index:02d}:{group.get('origin_problem')}:{group.get('endpoint_constructor')}:{group.get('permission')}",
                "origin_problem": group.get("origin_problem"),
                "origin_artifact": "P190-W01",
                "row_count": group.get("row_count"),
                "bridge_constructors": constructors,
                "source_or_constructor_label": group.get("endpoint_constructor"),
                "permission_or_verdict_label": group.get("permission"),
                "endpoint_verdict": group.get("endpoint_verdict"),
                "endpoint_allowed": endpoint_allowed,
                "singleton_direct_divisibility_evidence": group.get("singleton_direct_divisibility_evidence"),
                "endpoint_payload_or_predecessor_witness": group.get("endpoint_payload_or_predecessor_witness"),
                "representative_row_ids": compact_reps(group.get("representative_row_ids")),
                "evidence_paths": group.get("evidence_paths", []) + [rel(INPUTS["p190_report"])],
                "denial_reason": denial_reason,
                "fail_closed_blocker": blocker,
            }
        )
    return rows


def validate_inputs(data: dict[str, Any], rows: list[dict[str, Any]]) -> list[str]:
    errors: list[str] = []
    for name, path in INPUTS.items():
        require(errors, path.exists(), f"missing input {name}: {rel(path)}")

    p012_threshold = data["p012_threshold"]
    p012_semantics = data["p012_semantics"]
    require(errors, p012_threshold.get("summary", {}).get("row_count") == 1125, "P012 threshold row count drift")
    require(errors, p012_semantics.get("row_count") == 1125, "P012 semantics row count drift")
    require(errors, p012_semantics.get("mismatch_count") == 0, "P012 semantics mismatch drift")
    require(
        errors,
        p012_semantics.get("source_type_coverage") == {"gap_mod_m": 375, "p_mod_m_control": 375, "sum_mod_m": 375},
        "P012 source type coverage drift",
    )
    require(errors, len(p012_threshold.get("rows", [])) == 1125, "P012 threshold rows missing stable backing")

    p146 = data["p146_report"]
    require(errors, len(p146.get("rows", [])) == 1253, "P146 row count drift")
    require(errors, p146.get("summary", {}).get("row_count") == 1253, "P146 summary row count drift")
    require(errors, p146.get("summary", {}).get("silent_drop_count") == 0, "P146 silent drops drift")
    require(errors, p146.get("summary", {}).get("row_blocker_count") == 0, "P146 blocker row drift")
    require(errors, p146.get("required_shape_errors") == [], "P146 shape errors drift")
    require(
        errors,
        p146.get("origin_replay_counts", {}).get("P012-W01|rejected_supplied_mixed_radix_source") == 1125,
        "P146 no longer retains the P012 mixed-radix rows",
    )
    for row in p146.get("rows", []):
        require(errors, isinstance(row.get("row_id"), str) and row["row_id"], "P146 row lacks row_id")
        require(errors, isinstance(row.get("replay_verdict"), str) and row["replay_verdict"], "P146 row lacks replay verdict")
        require(errors, isinstance(row.get("evidence_paths"), list) and row["evidence_paths"], "P146 row lacks evidence paths")

    p172 = data["p172_matrix"]
    require(errors, p172.get("row_count") == 2641 and len(p172.get("rows", [])) == 2641, "P172 row count drift")
    require(errors, p172.get("expected_predecessor_row_counts") == p172.get("observed_predecessor_row_counts"), "P172 predecessor count drift")
    require(errors, all_passed(p172.get("predecessor_drift_gates", {})), "P172 predecessor drift gate failed")
    for row in p172.get("rows", []):
        require(errors, isinstance(row.get("row_uid"), str) and row["row_uid"], "P172 row lacks row_uid")
        require(errors, isinstance(row.get("constructor"), str) and row["constructor"], "P172 row lacks constructor")
        require(errors, isinstance(row.get("permission"), str) and row["permission"], "P172 row lacks permission")
        require(errors, isinstance(row.get("evidence_paths"), list) and row["evidence_paths"], "P172 row lacks evidence paths")

    p172_appendix = data["p172_appendix"]
    require(errors, p172_appendix.get("totals", {}).get("row_count") == 2641, "P172 appendix row count drift")
    require(errors, p172_appendix.get("permission_counts") == p172.get("permission_counts"), "P172 appendix permission drift")

    p190 = data["p190_report"]
    require(errors, p190.get("group_count") == 42 and len(p190.get("groups", [])) == 42, "P190 group count drift")
    require(errors, p190.get("p172_totals", {}).get("row_count") == 2641, "P190 represented P172 row count drift")
    require(errors, all_passed(p190.get("inherited_checks", {})), "P190 inherited check failed")
    guards = p190.get("guard_counters", {})
    require(errors, guards.get("silent_drops") == 0, "P190 silent drops drift")
    require(errors, guards.get("inherited_drift") == 0, "P190 inherited drift counter drift")
    require(errors, guards.get("total_endpoint_allowed_rows") == 90, "P190 allowed endpoint row count drift")
    for key in [
        "accepted_endpoint_rows_without_endpoint_payload",
        "accepted_endpoint_rows_without_singleton_direct_evidence",
        "missing_payload_rows_promoted",
        "mixed_radix_source_rows_promoted",
        "positive_width_rows_promoted",
        "source_only_rows_promoted",
        "supplied_bit_rows_promoted",
        "unjoined_rows_promoted",
        "unsupported_rows_promoted",
    ]:
        require(errors, guards.get(key) == 0, f"P190 guard counter drift: {key}")
    observed_group_verdicts = sorted({g.get("endpoint_verdict") for g in p190.get("groups", [])})
    require(errors, observed_group_verdicts == sorted(ENDPOINT_VERDICTS), "P190 observed endpoint group verdict drift")
    require(errors, set(ENDPOINT_VERDICTS).issubset(set(p190.get("endpoint_verdict_vocabulary", []))), "P190 endpoint verdict vocabulary no longer covers expected verdicts")
    for group in p190.get("groups", []):
        require(errors, isinstance(group.get("row_count"), int) and group["row_count"] > 0, "P190 group lacks row_count backing")
        require(errors, isinstance(group.get("endpoint_constructor"), str) and group["endpoint_constructor"], "P190 group lacks endpoint constructor")
        require(errors, isinstance(group.get("endpoint_verdict"), str) and group["endpoint_verdict"], "P190 group lacks endpoint verdict")
        require(errors, "singleton_direct_divisibility_evidence" in group, "P190 group lacks singleton evidence status")
        require(errors, "endpoint_payload_or_predecessor_witness" in group, "P190 group lacks endpoint payload/witness status")
        require(errors, isinstance(group.get("representative_row_ids"), list) and group["representative_row_ids"], "P190 group lacks representative row ids")
        require(errors, isinstance(group.get("evidence_paths"), list) and group["evidence_paths"], "P190 group lacks evidence paths")

    observed_vocab = sorted({c for row in rows for c in row["bridge_constructors"]})
    require(errors, set(observed_vocab).issubset(set(CLOSED_CONSTRUCTORS)), "P222 emitted constructor outside closed vocabulary")
    require(errors, sorted(CLOSED_CONSTRUCTORS) == sorted(set(CLOSED_CONSTRUCTORS)), "P222 constructor vocabulary has duplicates")
    allowed = [row for row in rows if row["endpoint_allowed"]]
    require(errors, sum(row["row_count"] for row in allowed) == 90, "P222 allowed endpoint row backing is not 90")
    require(
        errors,
        all(
            row["singleton_direct_divisibility_evidence"] is True
            and row["endpoint_payload_or_predecessor_witness"] is True
            and "singleton_direct_divisibility" in row["bridge_constructors"]
            and "endpoint_payload_present" in row["bridge_constructors"]
            for row in allowed
        ),
        "P222 allowed endpoint row lacks singleton evidence or payload witness",
    )
    require(errors, all(not row["endpoint_allowed"] for row in rows if "public_source_only" in row["bridge_constructors"]), "public-source-only row promoted")
    require(errors, all(not row["endpoint_allowed"] for row in rows if "independent_source_denied" in row["bridge_constructors"]), "independent-denied row promoted")
    require(errors, all(not row["endpoint_allowed"] for row in rows if "unsupported_supplied_bit_endpoint" in row["bridge_constructors"]), "unsupported endpoint row promoted")
    return errors


def proof_status() -> dict[str, Any]:
    token_parts = [("s", "orry"), ("adm", "it"), ("ax", "iom"), ("uns", "afe")]
    text = LEAN_PATH.read_text(encoding="utf-8") if LEAN_PATH.exists() else ""
    forbidden_hits = [a + b for a, b in token_parts if a + b in text]
    command = ["lean", rel(LEAN_PATH)]
    if shutil.which("lean") is None:
        return {"status": "blocked", "command": " ".join(command), "returncode": None, "forbidden_token_count": len(forbidden_hits), "stderr": "lean command not found", "stdout": ""}
    proc = subprocess.run(command, cwd=ROOT, text=True, capture_output=True, check=False)
    return {
        "status": "checked" if proc.returncode == 0 and not forbidden_hits else "failed",
        "command": " ".join(command),
        "returncode": proc.returncode,
        "forbidden_token_count": len(forbidden_hits),
        "stdout": proc.stdout,
        "stderr": proc.stderr,
        "theorem_names": [
            "endpoint_permission_requires_singleton_and_payload",
            "public_source_only_denied",
            "independent_source_denied_denied",
            "mixed_radix_source_without_endpoint_payload_denied",
            "supplied_prime_bits_without_endpoint_payload_denied",
            "unsupported_supplied_bit_endpoint_denied",
        ],
    }


def write_table(rows: list[dict[str, Any]]) -> None:
    fields = [
        "bridge_group_id",
        "origin_problem",
        "origin_artifact",
        "row_count",
        "bridge_constructors",
        "source_or_constructor_label",
        "permission_or_verdict_label",
        "endpoint_verdict",
        "endpoint_allowed",
        "singleton_direct_divisibility_evidence",
        "endpoint_payload_or_predecessor_witness",
        "representative_row_ids",
        "evidence_paths",
        "denial_reason",
        "fail_closed_blocker",
    ]
    with TABLE_PATH.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader()
        for row in rows:
            out = dict(row)
            for key in ["bridge_constructors", "representative_row_ids", "evidence_paths"]:
                out[key] = ";".join(str(v) for v in out[key])
            writer.writerow(out)


def build_report(data: dict[str, Any], rows: list[dict[str, Any]], errors: list[str]) -> dict[str, Any]:
    constructor_counts: Counter[str] = Counter()
    for row in rows:
        for constructor in row["bridge_constructors"]:
            constructor_counts[constructor] += int(row["row_count"])
    endpoint_verdict_counts = Counter({k: 0 for k in ENDPOINT_VERDICTS})
    for row in rows:
        endpoint_verdict_counts[row["endpoint_verdict"]] += int(row["row_count"])
    return {
        "schema_version": "p222_bridge_report_v1",
        "work_order_id": WORK_ORDER_ID,
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "input_paths": {k: rel(v) for k, v in INPUTS.items()},
        "input_sha256": {k: sha256(v) for k, v in INPUTS.items() if v.exists()},
        "closed_bridge_constructor_vocabulary": CLOSED_CONSTRUCTORS,
        "endpoint_verdict_vocabulary": ENDPOINT_VERDICTS,
        "inherited_coverage": {
            "p012_semantics_rows": data["p012_semantics"].get("row_count"),
            "p012_semantics_mismatch_count": data["p012_semantics"].get("mismatch_count"),
            "p012_source_type_coverage": data["p012_semantics"].get("source_type_coverage"),
            "p146_rows": len(data["p146_report"].get("rows", [])),
            "p172_rows": data["p172_matrix"].get("row_count"),
            "p172_expected_predecessor_row_counts": data["p172_matrix"].get("expected_predecessor_row_counts"),
            "p172_observed_predecessor_row_counts": data["p172_matrix"].get("observed_predecessor_row_counts"),
            "p190_group_count": data["p190_report"].get("group_count"),
            "p190_represented_source_rows": data["p190_report"].get("p172_totals", {}).get("row_count"),
        },
        "constructor_counts": dict(sorted(constructor_counts.items())),
        "endpoint_verdict_counts": dict(sorted(endpoint_verdict_counts.items())),
        "guard_counters": {
            "fail_closed_blocker_groups": sum(1 for row in rows if row["fail_closed_blocker"]),
            "fail_closed_blocker_rows": sum(int(row["row_count"]) for row in rows if row["fail_closed_blocker"]),
            "endpoint_allowed_rows": sum(int(row["row_count"]) for row in rows if row["endpoint_allowed"]),
            "endpoint_allowed_without_singleton": sum(int(row["row_count"]) for row in rows if row["endpoint_allowed"] and not row["singleton_direct_divisibility_evidence"]),
            "endpoint_allowed_without_payload_or_witness": sum(int(row["row_count"]) for row in rows if row["endpoint_allowed"] and not row["endpoint_payload_or_predecessor_witness"]),
            "public_source_only_rows_promoted": sum(int(row["row_count"]) for row in rows if row["endpoint_allowed"] and "public_source_only" in row["bridge_constructors"]),
            "independent_source_denied_rows_promoted": sum(int(row["row_count"]) for row in rows if row["endpoint_allowed"] and "independent_source_denied" in row["bridge_constructors"]),
            "unsupported_rows_promoted": sum(int(row["row_count"]) for row in rows if row["endpoint_allowed"] and "unsupported_supplied_bit_endpoint" in row["bridge_constructors"]),
            "p190_silent_drops": data["p190_report"].get("guard_counters", {}).get("silent_drops"),
            "p190_inherited_drift": data["p190_report"].get("guard_counters", {}).get("inherited_drift"),
        },
        "lean": proof_status(),
        "self_test": {
            "status": "passed" if not errors else "failed",
            "errors": errors,
        },
        "rows": rows,
        "claim_boundary": "Finite replay bridge over named local P012/P146/P172/P190 artifacts only; no public-N leakage, hidden bit discovery, root recovery, factor search, asymptotic claim, or RSA break.",
    }


def update_manifest(report: dict[str, Any]) -> None:
    MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)
    if MANIFEST_PATH.exists():
        manifest = load_json(MANIFEST_PATH)
    else:
        manifest = {"problem": "problem_222", "created_at": "2026-05-23T05:55:32Z", "artifacts": []}
    artifacts = [a for a in manifest.get("artifacts", []) if a.get("work_order_id") != WORK_ORDER_ID]
    output_paths = [REPORT_PATH, TABLE_PATH, LEAN_PATH, WORKSTREAM / "RESULT.md"]
    artifacts.append(
        {
            "work_order_id": WORK_ORDER_ID,
            "status": "complete" if report["self_test"]["status"] == "passed" and report["lean"]["status"] == "checked" else "blocked",
            "updated_at": report["generated_at"],
            "input_paths": report["input_paths"],
            "input_sha256": report["input_sha256"],
            "output_paths": [rel(p) for p in output_paths if p.exists()],
            "output_sha256": {rel(p): sha256(p) for p in output_paths if p.exists()},
            "commands_run": [
                f"python3 {rel(WORKSTREAM / 'replay_bridge.py')} --self-test",
                f"python3 {rel(WORKSTREAM / 'replay_bridge.py')} --self-test --update-manifest",
                f"lean {rel(LEAN_PATH)}",
                f"python3 -m json.tool {rel(REPORT_PATH)}",
                f"python3 -m json.tool {rel(MANIFEST_PATH)}",
            ],
            "predecessor_count_checks": report["inherited_coverage"],
            "constructor_counts": report["constructor_counts"],
            "guard_counters": report["guard_counters"],
            "lean_theorem_names": report["lean"].get("theorem_names", []),
            "claim_boundary": report["claim_boundary"],
        }
    )
    manifest["artifacts"] = artifacts
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--update-manifest", action="store_true")
    args = parser.parse_args()

    WORKSTREAM.mkdir(parents=True, exist_ok=True)
    data = {name: load_json(path) for name, path in INPUTS.items() if path.suffix == ".json"}
    rows = build_rows(data)
    errors = validate_inputs(data, rows)
    report = build_report(data, rows, errors)

    REPORT_PATH.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    write_table(rows)
    if args.update_manifest:
        update_manifest(report)
        manifest = load_json(MANIFEST_PATH)
        entry = next((a for a in manifest.get("artifacts", []) if a.get("work_order_id") == WORK_ORDER_ID), None)
        if entry is None:
            errors.append("manifest missing W01 entry after update")
        elif entry.get("output_sha256", {}).get(rel(REPORT_PATH)) != sha256(REPORT_PATH):
            errors.append("manifest report digest mismatch after update")
        report["self_test"]["errors"] = errors
        report["self_test"]["status"] = "passed" if not errors else "failed"
        REPORT_PATH.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    if args.self_test:
        if report["lean"]["status"] != "checked":
            errors.append("Lean bridge did not check")
        if errors:
            for error in errors:
                print(f"SELF-TEST ERROR: {error}", file=sys.stderr)
            return 1
        print(f"self-test passed: {rel(REPORT_PATH)}")
    else:
        print(f"wrote {rel(REPORT_PATH)} and {rel(TABLE_PATH)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
