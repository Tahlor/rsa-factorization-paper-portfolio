#!/usr/bin/env python3
"""P099 lambda/cofactor reason-code replay.

This script is intentionally local and deterministic. It normalizes the P045
catalogue plus P030/P074/P088 controls into P099 reason codes and fails closed
on missing fields or replay mismatches.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
PROBLEM = "problem_99_lambda_cofactor_catalogue_reason_code_gate"
WORK_ORDER = "P099-W01-lambda-cofactor-reason-code-catalogue"
WORKSTREAM = ROOT / PROBLEM / "workstreams" / WORK_ORDER
REPORT_PATH = WORKSTREAM / "reason_code_report.json"
MANIFEST_PATH = ROOT / PROBLEM / "artifacts" / "manifest.json"

INPUTS = {
    "p045_catalogue": ROOT
    / "problem_45_bare_lambda_cofactor_ambiguity_gate"
    / "workstreams"
    / "P045-W01-bare-lambda-cofactor-catalogue"
    / "catalogue.json",
    "p030_results": ROOT
    / "problem_30_totient_carmichael_leak_certificate_boundary"
    / "workstreams"
    / "P030-W01-phi-lambda-bridge-certificate"
    / "results.json",
    "p074_report": ROOT
    / "problem_74_lambda_cofactor_divisor_set_formal_gate"
    / "workstreams"
    / "P074-W01-lambda-cofactor-divisor-set-formal-gate"
    / "replay_report.json",
    "p088_report": ROOT
    / "problem_88_phi_lambda_dual_source_consistency_gate"
    / "workstreams"
    / "P088-W01-dual-source-consistency-gate"
    / "replay_report.json",
}

OUTPUTS = {
    "script": WORKSTREAM / "p099_reason_code_catalogue.py",
    "report": REPORT_PATH,
    "schema_note": WORKSTREAM / "SCHEMA_NOTE.md",
    "lean": WORKSTREAM / "P099ReasonCodeGate.lean",
    "result": WORKSTREAM / "RESULT.md",
}

REQUIRED_P045_FIELDS = {
    "N",
    "candidate_cofactor_value",
    "candidate_source_class",
    "claim_limit",
    "discriminant_value",
    "lambda",
    "p",
    "p030_outcome",
    "parity_check",
    "phi",
    "product_check",
    "q",
    "reason_code",
    "recovered",
    "row_id",
    "row_type",
    "square_check",
    "true_cofactor",
}

SOURCE_REASON_TO_P099 = {
    "accepted": {"accept_exact_D_supplied_phi", "accept_exact_D_lambda_cofactor"},
    "bare_lambda_missing_cofactor": {"reject_missing_cofactor"},
    "discriminant_not_square": {"reject_discriminant_not_square"},
    "factor_side_condition_mismatch": {"reject_factor_side_condition_failure"},
}

P088_REASON_TO_P099 = {
    "accepted_dual_source_consistent": {"accept_exact_D_lambda_cofactor"},
    "reject_missing_cofactor": {"reject_missing_cofactor"},
    "reject_phi_lambda_cofactor_mismatch": {"reject_phi_lambda_cofactor_mismatch"},
    "reject_discriminant_not_square": {"reject_discriminant_not_square"},
    "reject_factor_side_condition_mismatch": {"reject_factor_side_condition_failure"},
}


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_json(path: Path) -> Any:
    if not path.exists():
        raise SystemExit(f"missing input: {rel(path)}")
    try:
        return json.loads(path.read_text())
    except json.JSONDecodeError as exc:
        raise SystemExit(f"invalid JSON in {rel(path)}: {exc}") from exc


def require(row: dict[str, Any], fields: set[str], label: str) -> list[str]:
    return [f"{label}:missing:{field}" for field in sorted(fields) if field not in row]


def accepted_from_reason(reason: str) -> bool:
    return reason == "accepted"


def exact_d(candidate_phi: int, row: dict[str, Any]) -> dict[str, Any]:
    n = row["N"]
    s = n - candidate_phi + 1
    d = s * s - 4 * n
    out: dict[str, Any] = {
        "s": s,
        "D": d,
        "discriminant_definition": d == row["discriminant_value"],
        "square_check": False,
        "parity_check": False,
        "half_check": False,
        "product_check": False,
        "factor_side_condition_check": None,
        "recovered": None,
    }
    if d < 0:
        return out
    g = math.isqrt(d)
    out["g"] = g
    out["square_check"] = g * g == d
    if not out["square_check"]:
        return out
    out["parity_check"] = (s + g) % 2 == 0 and (s - g) % 2 == 0
    if not out["parity_check"]:
        return out
    a = (s - g) // 2
    b = (s + g) // 2
    out["half_check"] = True
    out["recovered"] = {"p": a, "q": b}
    out["product_check"] = a * b == n
    side = row.get("supplied_factor_side_condition")
    if side is not None:
        out["factor_side_condition_check"] = side == out["recovered"]
    else:
        out["factor_side_condition_check"] = row.get("p") == a and row.get("q") == b
    return out


def supplied_phi(row: dict[str, Any]) -> tuple[int | None, str]:
    if row["row_type"] == "p030_replay" and row["candidate_source_class"] == "p030_fixture_phi":
        return row["phi"], "supplied_phi"
    cofactor = row["candidate_cofactor_value"]
    if cofactor is None:
        return None, "missing_cofactor"
    candidate_phi = row.get("candidate_phi")
    if candidate_phi is None:
        candidate_phi = row["lambda"] * cofactor
    return candidate_phi, "lambda_cofactor"


def classify_p045_row(row: dict[str, Any]) -> dict[str, Any]:
    blockers = require(row, REQUIRED_P045_FIELDS, row.get("row_id", "<unknown>"))
    if blockers:
        return {
            "row_id": row.get("row_id"),
            "source": "P045",
            "accepted": False,
            "p099_reason_code": "reject_source_field_blocker",
            "source_field_blockers": blockers,
        }

    row_id = row["row_id"]
    source_reason = row["reason_code"]
    candidate_phi, phi_source = supplied_phi(row)
    checks: dict[str, Any] = {
        "has_lambda": row.get("lambda") is not None,
        "has_phi": candidate_phi is not None,
        "has_cofactor": row["candidate_cofactor_value"] is not None,
        "phi_source": phi_source,
        "phi_lambda_cofactor": None,
        "missing_source_boundary": False,
    }
    computed: dict[str, Any] = {}
    if row["candidate_cofactor_value"] is not None and candidate_phi is not None:
        phi_from_lambda = row["lambda"] * row["candidate_cofactor_value"]
        checks["phi_lambda_cofactor"] = candidate_phi == phi_from_lambda
        computed["phi_from_lambda"] = phi_from_lambda
    if candidate_phi is None:
        checks["missing_source_boundary"] = True
        reason = "reject_missing_cofactor"
        accepted = False
    elif checks["phi_lambda_cofactor"] is False:
        reason = "reject_phi_lambda_cofactor_mismatch"
        accepted = False
    else:
        computed.update(exact_d(candidate_phi, row))
        if not computed["discriminant_definition"]:
            reason = "reject_discriminant_not_square"
            accepted = False
        elif not computed["square_check"] or not computed["parity_check"]:
            reason = "reject_discriminant_not_square"
            accepted = False
        elif not computed["product_check"] or not computed["factor_side_condition_check"]:
            reason = "reject_factor_side_condition_failure"
            accepted = False
        elif phi_source == "supplied_phi":
            reason = "accept_exact_D_supplied_phi"
            accepted = True
        else:
            reason = "accept_exact_D_lambda_cofactor"
            accepted = True

    return {
        "row_id": row_id,
        "source": "P045",
        "row_type": row["row_type"],
        "candidate_source_class": row["candidate_source_class"],
        "original_reason_code": source_reason,
        "original_outcome": row["p030_outcome"],
        "accepted": accepted,
        "p099_reason_code": reason,
        "checks": checks,
        "computed": computed,
        "claim_limit": row["claim_limit"],
        "source_field_blockers": [],
    }


def index_p045(rows: list[dict[str, Any]]) -> tuple[dict[str, dict[str, Any]], dict[str, dict[str, Any]]]:
    by_row_id = {}
    by_fixture_id = {}
    for row in rows:
        by_row_id[row["row_id"]] = row
        if row.get("fixture_id"):
            by_fixture_id[row["fixture_id"]] = row
    return by_row_id, by_fixture_id


def p030_controls(
    p030: dict[str, Any],
    p045_by_fixture: dict[str, dict[str, Any]],
    p045_classified: dict[str, dict[str, Any]],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[str]]:
    rows = p030.get("rows")
    if not isinstance(rows, list):
        return [], [], ["P030:missing:rows"]
    controls = []
    mismatches = []
    blockers = []
    for row in rows:
        missing = require(row, {"id", "accepted", "reason", "kind"}, f"P030:{row.get('id', '<unknown>')}")
        if missing:
            blockers.extend(missing)
            continue
        mapped = p045_by_fixture.get(row["id"])
        if mapped is None:
            blockers.append(f"P030:{row['id']}:unmappable_to_p045_fixture_id")
            continue
        classified = p045_classified[mapped["row_id"]]
        source_ok = classified["accepted"] == row["accepted"]
        reason_ok = classified["p099_reason_code"] in SOURCE_REASON_TO_P099.get(row["reason"], set())
        if not source_ok or not reason_ok:
            mismatches.append(
                {
                    "source": "P030",
                    "source_row_id": row["id"],
                    "p045_row_id": mapped["row_id"],
                    "p030_accepted": row["accepted"],
                    "p030_reason": row["reason"],
                    "p099_accepted": classified["accepted"],
                    "p099_reason_code": classified["p099_reason_code"],
                }
            )
        controls.append(
            {
                "source": "P030",
                "source_row_id": row["id"],
                "mapped_p045_row_id": mapped["row_id"],
                "source_reason_code": row["reason"],
                "p099_reason_code": classified["p099_reason_code"],
                "accepted": classified["accepted"],
                "mapping": "fixture_id",
            }
        )
    return controls, mismatches, blockers


def p074_controls(
    p074: dict[str, Any],
    p045_by_row_id: dict[str, dict[str, Any]],
    p045_classified: dict[str, dict[str, Any]],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[str]]:
    rows = p074.get("rows")
    if not isinstance(rows, list):
        return [], [], ["P074:missing:rows"]
    controls = []
    mismatches = []
    blockers = []
    for row in rows:
        missing = require(row, {"row_id", "status", "mismatches", "observed"}, f"P074:{row.get('row_id', '<unknown>')}")
        if missing:
            blockers.extend(missing)
            continue
        row_id = row["row_id"]
        mapped = p045_by_row_id.get(row_id)
        if mapped is None:
            blockers.append(f"P074:{row_id}:unmappable_to_p045_row_id")
            continue
        classified = p045_classified[row_id]
        observed_reason = row["observed"].get("reason_code")
        reason_ok = classified["p099_reason_code"] in SOURCE_REASON_TO_P099.get(observed_reason, set())
        if row["status"] != "ok" or row["mismatches"] or not reason_ok:
            mismatches.append(
                {
                    "source": "P074",
                    "source_row_id": row_id,
                    "status": row["status"],
                    "source_mismatches": row["mismatches"],
                    "observed_reason": observed_reason,
                    "p099_reason_code": classified["p099_reason_code"],
                }
            )
        controls.append(
            {
                "source": "P074",
                "source_row_id": row_id,
                "mapped_p045_row_id": row_id,
                "source_reason_code": observed_reason,
                "p099_reason_code": classified["p099_reason_code"],
                "accepted": classified["accepted"],
                "mapping": "row_id",
            }
        )
    return controls, mismatches, blockers


def classify_p088_control(row: dict[str, Any], p045_classified: dict[str, dict[str, Any]]) -> str | None:
    source_reason = row.get("reason_code")
    possible = P088_REASON_TO_P099.get(source_reason)
    if not possible:
        return None
    if len(possible) == 1:
        return next(iter(possible))
    source_row_id = row.get("source_row_id")
    if source_row_id in p045_classified:
        p099 = p045_classified[source_row_id]["p099_reason_code"]
        if p099 in possible:
            return p099
    return sorted(possible)[0]


def p088_controls(
    p088: dict[str, Any],
    p045_by_row_id: dict[str, dict[str, Any]],
    p045_by_fixture: dict[str, dict[str, Any]],
    p045_classified: dict[str, dict[str, Any]],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[str]]:
    rows = p088.get("rows")
    if not isinstance(rows, list):
        return [], [], ["P088:missing:rows"]
    controls = []
    mismatches = []
    blockers = []
    for row in rows:
        missing = require(
            row,
            {"row_id", "source", "source_row_id", "reason_code", "baseline_accepted", "baseline_reason"},
            f"P088:{row.get('row_id', '<unknown>')}",
        )
        if missing:
            blockers.extend(missing)
            continue
        source = row["source"]
        source_row_id = row["source_row_id"]
        mapped_p045 = None
        mapping = None
        if source == "P030":
            mapped_p045 = p045_by_fixture.get(source_row_id)
            mapping = "fixture_id"
        elif source in {"P074", "P045"}:
            mapped_p045 = p045_by_row_id.get(source_row_id)
            mapping = "row_id"
        if mapped_p045 is None:
            blockers.append(f"P088:{row['row_id']}:unmappable:{source}:{source_row_id}")
            continue
        p099_reason = classify_p088_control(row, p045_classified)
        if p099_reason is None:
            blockers.append(f"P088:{row['row_id']}:unknown_reason:{row['reason_code']}")
            continue
        accepted = p099_reason.startswith("accept_")
        reason_ok = p099_reason in P088_REASON_TO_P099.get(row["reason_code"], set())
        if accepted != row["baseline_accepted"] or not reason_ok:
            mismatches.append(
                {
                    "source": "P088",
                    "source_row_id": row["row_id"],
                    "p088_reason": row["reason_code"],
                    "baseline_accepted": row["baseline_accepted"],
                    "p099_accepted": accepted,
                    "p099_reason_code": p099_reason,
                }
            )
        controls.append(
            {
                "source": "P088",
                "source_row_id": row["row_id"],
                "mapped_p045_row_id": mapped_p045["row_id"],
                "source_reason_code": row["reason_code"],
                "source_profile": row.get("source_profile"),
                "p099_reason_code": p099_reason,
                "accepted": accepted,
                "mapping": mapping,
            }
        )
    return controls, mismatches, blockers


def counter_dict(counter: Counter[Any]) -> dict[str, int]:
    return {str(k): counter[k] for k in sorted(counter)}


def build_report() -> dict[str, Any]:
    p045 = load_json(INPUTS["p045_catalogue"])
    p030 = load_json(INPUTS["p030_results"])
    p074 = load_json(INPUTS["p074_report"])
    p088 = load_json(INPUTS["p088_report"])

    p045_rows = p045.get("rows")
    if not isinstance(p045_rows, list):
        raise SystemExit("P045 catalogue lacks list field: rows")
    p045_by_row_id, p045_by_fixture = index_p045(p045_rows)
    classified_rows = [classify_p045_row(row) for row in p045_rows]
    p045_classified = {row["row_id"]: row for row in classified_rows if row.get("row_id")}

    p030_control_rows, p030_mismatches, p030_blockers = p030_controls(p030, p045_by_fixture, p045_classified)
    p074_control_rows, p074_mismatches, p074_blockers = p074_controls(p074, p045_by_row_id, p045_classified)
    p088_control_rows, p088_mismatches, p088_blockers = p088_controls(
        p088, p045_by_row_id, p045_by_fixture, p045_classified
    )

    p045_mismatches = []
    source_field_blockers = []
    for row in classified_rows:
        source_field_blockers.extend(row.get("source_field_blockers", []))
        expected = SOURCE_REASON_TO_P099.get(row.get("original_reason_code"), set())
        reason_ok = row["p099_reason_code"] in expected
        outcome_ok = row["accepted"] == accepted_from_reason(row.get("original_reason_code"))
        if not reason_ok or not outcome_ok:
            p045_mismatches.append(
                {
                    "source": "P045",
                    "row_id": row["row_id"],
                    "original_reason_code": row.get("original_reason_code"),
                    "original_outcome": row.get("original_outcome"),
                    "p099_reason_code": row["p099_reason_code"],
                    "p099_accepted": row["accepted"],
                }
            )

    source_field_blockers.extend(p030_blockers)
    source_field_blockers.extend(p074_blockers)
    source_field_blockers.extend(p088_blockers)
    baseline_mismatches = p045_mismatches + p030_mismatches + p074_mismatches + p088_mismatches

    by_source_file: dict[str, Counter[str]] = defaultdict(Counter)
    for row in classified_rows:
        by_source_file["p045_catalogue"][row["p099_reason_code"]] += 1
    for row in p030_control_rows:
        by_source_file["p030_results"][row["p099_reason_code"]] += 1
    for row in p074_control_rows:
        by_source_file["p074_report"][row["p099_reason_code"]] += 1
    for row in p088_control_rows:
        by_source_file["p088_report"][row["p099_reason_code"]] += 1

    generated_rows = [row for row in classified_rows if row["row_type"] == "generated_candidate"]
    p030_replay_rows = [row for row in classified_rows if row["row_type"] == "p030_replay"]
    counts = {
        "p045_rows_total": len(classified_rows),
        "p045_generated_candidate_rows": len(generated_rows),
        "p045_p030_replay_rows": len(p030_replay_rows),
        "accepted_rows": sum(1 for row in classified_rows if row["accepted"]),
        "rejected_rows": sum(1 for row in classified_rows if not row["accepted"]),
        "control_rows": len(p030_control_rows) + len(p074_control_rows) + len(p088_control_rows),
        "baseline_mismatches": len(baseline_mismatches),
        "source_field_blockers": len(source_field_blockers),
        "by_row_type": counter_dict(Counter(row["row_type"] for row in classified_rows)),
        "by_candidate_source_class": counter_dict(Counter(row["candidate_source_class"] for row in classified_rows)),
        "by_original_reason_code": counter_dict(Counter(row["original_reason_code"] for row in classified_rows)),
        "by_p099_reason_code": counter_dict(Counter(row["p099_reason_code"] for row in classified_rows)),
        "by_source_file": {source: counter_dict(counter) for source, counter in sorted(by_source_file.items())},
    }

    status = "passed" if not baseline_mismatches and not source_field_blockers else "blocked"
    return {
        "schema": "p099_lambda_cofactor_reason_code_report_v1",
        "work_order": WORK_ORDER,
        "status": status,
        "claim_boundary": (
            "Finite supplied-certificate classification over named toy RSA-style rows only; "
            "no public-N, bare-lambda, private-key, large-N, or practical RSA-break claim."
        ),
        "inputs": {name: rel(path) for name, path in INPUTS.items()},
        "input_sha256": {name: sha256(path) for name, path in INPUTS.items()},
        "required_reason_codes": [
            "accept_exact_D_supplied_phi",
            "accept_exact_D_lambda_cofactor",
            "reject_missing_cofactor",
            "reject_phi_lambda_cofactor_mismatch",
            "reject_discriminant_not_square",
            "reject_factor_side_condition_failure",
        ],
        "summary": counts,
        "baseline_mismatches": baseline_mismatches,
        "source_field_blockers": source_field_blockers,
        "control_rows": p030_control_rows + p074_control_rows + p088_control_rows,
        "rows": classified_rows,
    }


def write_report(report: dict[str, Any]) -> None:
    REPORT_PATH.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")


def update_manifest() -> None:
    if not MANIFEST_PATH.exists():
        manifest = {"problem": "problem_99", "artifacts": []}
    else:
        manifest = load_json(MANIFEST_PATH)
    artifacts = []
    for kind, path in OUTPUTS.items():
        if not path.exists():
            continue
        artifacts.append({"path": rel(path), "sha256": sha256(path), "type": kind})
    manifest.update(
        {
            "problem": "problem_99",
            "work_order": WORK_ORDER,
            "updated_at": "2026-05-22T21:06:10Z",
            "inputs": [{"path": rel(path), "sha256": sha256(path)} for path in INPUTS.values()],
            "artifacts": artifacts,
            "commands": [
                f"python3 {rel(OUTPUTS['script'])} --self-test",
                f"lean {rel(OUTPUTS['lean'])}",
                f"rg -n \"s[o]rry|adm[i]t|ax[i]om|uns[a]fe\" {rel(WORKSTREAM)}",
                f"python3 -m json.tool {rel(REPORT_PATH)} >/dev/null",
                f"python3 -m json.tool {rel(MANIFEST_PATH)} >/dev/null",
            ],
            "parameters": {
                "expected_p045_generated_rows": 600,
                "expected_p045_p030_replay_rows": 4,
                "normalized_reason_codes": [
                    "accept_exact_D_supplied_phi",
                    "accept_exact_D_lambda_cofactor",
                    "reject_missing_cofactor",
                    "reject_phi_lambda_cofactor_mismatch",
                    "reject_discriminant_not_square",
                    "reject_factor_side_condition_failure",
                ],
            },
        }
    )
    MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")


def self_test(report: dict[str, Any]) -> None:
    summary = report["summary"]
    failures = []
    if report["status"] != "passed":
        failures.append(f"report status is {report['status']}")
    if summary["p045_generated_candidate_rows"] != 600:
        failures.append(f"generated rows={summary['p045_generated_candidate_rows']}")
    if summary["p045_p030_replay_rows"] != 4:
        failures.append(f"p030 replay rows={summary['p045_p030_replay_rows']}")
    if summary["baseline_mismatches"] != 0:
        failures.append(f"baseline mismatches={summary['baseline_mismatches']}")
    if summary["source_field_blockers"] != 0:
        failures.append(f"source blockers={summary['source_field_blockers']}")
    required = set(report["required_reason_codes"])
    represented = set(summary["by_p099_reason_code"]) | {
        row["p099_reason_code"] for row in report["control_rows"]
    }
    missing = sorted(required - represented)
    if missing:
        failures.append(f"missing required reason codes: {missing}")
    if failures:
        raise SystemExit("self-test failed: " + "; ".join(failures))
    print(
        "status=passed "
        f"p045_generated={summary['p045_generated_candidate_rows']} "
        f"p045_p030_replay={summary['p045_p030_replay_rows']} "
        f"baseline_mismatches={summary['baseline_mismatches']} "
        f"source_field_blockers={summary['source_field_blockers']}"
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--update-manifest", action="store_true")
    args = parser.parse_args()

    report = build_report()
    write_report(report)
    if args.self_test:
        self_test(report)
    if args.update_manifest:
        update_manifest()


if __name__ == "__main__":
    main()
