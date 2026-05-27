#!/usr/bin/env python3
"""P092 endpoint-policy normal-form gate for close-prime Fermat windows."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
PROBLEM_DIR = ROOT / "problem_92_public_fermat_window_policy_normal_form_gate"
WORKSTREAM_DIR = PROBLEM_DIR / "workstreams" / "P092-W01-policy-normal-form-gate"
REPORT_PATH = WORKSTREAM_DIR / "policy_normal_form_replay_report.json"
POLICY_SPEC_PATH = WORKSTREAM_DIR / "policy_specs.json"
LEAN_PATH = WORKSTREAM_DIR / "policy_normal_form.lean"
RESULT_PATH = WORKSTREAM_DIR / "RESULT.md"
MANIFEST_PATH = PROBLEM_DIR / "artifacts" / "manifest.json"

P090_REPORT = (
    ROOT
    / "problem_90_close_prime_public_window_source_gate"
    / "workstreams"
    / "P090-W01-public-window-source-classifier"
    / "public_window_source_classifier_report.json"
)
P055_REPORT = (
    ROOT
    / "problem_55_close_prime_square_method_fermat_gate"
    / "workstreams"
    / "P055-W01-close-prime-square-method-fermat-gate"
    / "close_prime_square_gate_report.json"
)
P078_REPLAY = (
    ROOT
    / "problem_78_close_prime_square_method_first_success_lean_gate"
    / "workstreams"
    / "P078-W01-close-prime-first-success-lean-replay"
    / "p055_replay_report.json"
)

COMMAND_SELF_TEST = (
    "python3 problem_92_public_fermat_window_policy_normal_form_gate/workstreams/"
    "P092-W01-policy-normal-form-gate/policy_normal_form_gate.py --self-test"
)
COMMAND_UPDATE_MANIFEST = COMMAND_SELF_TEST + " --update-manifest"
COMMAND_JSON_TOOL_REPORT = (
    "python3 -m json.tool "
    "problem_92_public_fermat_window_policy_normal_form_gate/workstreams/"
    "P092-W01-policy-normal-form-gate/policy_normal_form_replay_report.json >/dev/null"
)
COMMAND_JSON_TOOL_SPECS = (
    "python3 -m json.tool "
    "problem_92_public_fermat_window_policy_normal_form_gate/workstreams/"
    "P092-W01-policy-normal-form-gate/policy_specs.json >/dev/null"
)
COMMAND_JSON_TOOL_MANIFEST = (
    "python3 -m json.tool "
    "problem_92_public_fermat_window_policy_normal_form_gate/artifacts/manifest.json >/dev/null"
)
COMMAND_LEAN = (
    "lean problem_92_public_fermat_window_policy_normal_form_gate/workstreams/"
    "P092-W01-policy-normal-form-gate/policy_normal_form.lean"
)
COMMAND_PLACEHOLDER_SCAN = (
    'rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" '
    "problem_92_public_fermat_window_policy_normal_form_gate/workstreams/"
    "P092-W01-policy-normal-form-gate"
)

SOURCE_CLASSES = {
    "public_predeclared",
    "inclusive_fermat_equivalent",
    "supplied_gap_window",
    "factor_seeded",
}
FACTOR_INPUTS = {"p", "q", "A", "factor_midpoint", "hidden_factor_interval"}
SUPPLIED_INPUTS = {"supplied_half_gap", "supplied_window", "supplied_offset"}
INCLUSIVE_INPUTS = {"inclusive_fermat_replay_accounting", "first_square_offset"}
PUBLIC_INPUTS = {"N", "bits", "family", "ceil_sqrt_N", "predeclared_cap", "constant_0"}

REQUIRED_COUNTS = {
    "baseline_record_count",
    "control_record_count",
    "total_record_count",
    "label_counts",
    "public_strict_reduction_count",
    "recurrence_mismatch_count",
    "factor_seeded_rejection_count",
}
REQUIRED_RECORD_FIELDS = {
    "record_id",
    "family",
    "N",
    "window_source",
    "policy",
    "first_recurrence_square_offset",
    "recurrence_candidate_count",
    "inclusive_fermat_candidate_count",
    "strict_reduction_over_inclusive_fermat",
}


class PolicyReplayError(RuntimeError):
    """Raised when the policy replay cannot support a checked claim."""


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_json(path: Path, description: str) -> Any:
    if not path.is_file():
        raise PolicyReplayError(f"missing {description}: {rel(path)}")
    try:
        with path.open("r", encoding="utf-8") as handle:
            return json.load(handle)
    except json.JSONDecodeError as exc:
        raise PolicyReplayError(f"invalid JSON in {description}: {rel(path)}: {exc}") from exc


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2, sort_keys=True)
        handle.write("\n")


def require_fields(mapping: dict[str, Any], fields: set[str], context: str) -> None:
    missing = sorted(field for field in fields if field not in mapping)
    if missing:
        raise PolicyReplayError(f"{context} lacks required fields: {', '.join(missing)}")


def endpoint_source_from_inputs(inputs: list[str]) -> str:
    input_set = set(inputs)
    unknown = input_set - FACTOR_INPUTS - SUPPLIED_INPUTS - INCLUSIVE_INPUTS - PUBLIC_INPUTS
    if unknown:
        raise PolicyReplayError(f"unknown endpoint inputs: {', '.join(sorted(unknown))}")
    if input_set & FACTOR_INPUTS:
        return "factor_seeded"
    if input_set & SUPPLIED_INPUTS:
        return "supplied_gap_window"
    if input_set & INCLUSIVE_INPUTS:
        return "inclusive_fermat_equivalent"
    return "public_predeclared"


def public_cap_for_record(record: dict[str, Any]) -> int:
    family = str(record["family"])
    if family in {"constant_half_gap", "logarithmic_half_gap"}:
        return 4096
    if family in {
        "power_of_two_half_gap",
        "square_root_scale_toy_half_gap",
        "fixed_bit_window_half_gap",
    }:
        return 131072
    return max(int(record["inclusive_fermat_candidate_count"]) - 1, 0)


def validate_p090_report(report: dict[str, Any]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    if report.get("status") != "passed":
        raise PolicyReplayError("P090 report status is not passed")
    counts = report.get("counts")
    if not isinstance(counts, dict):
        raise PolicyReplayError("P090 report lacks counts object")
    require_fields(counts, REQUIRED_COUNTS, "P090 counts")
    baseline_records = report.get("baseline_records")
    control_records = report.get("control_records")
    if not isinstance(baseline_records, list) or not isinstance(control_records, list):
        raise PolicyReplayError("P090 report lacks baseline_records/control_records arrays")
    if counts["baseline_record_count"] != 5 or len(baseline_records) != 5:
        raise PolicyReplayError("P090 baseline coverage is not exactly five rows")
    if counts["control_record_count"] != 20 or len(control_records) != 20:
        raise PolicyReplayError("P090 control coverage is not exactly twenty rows")
    if counts["total_record_count"] != 25 or len(baseline_records) + len(control_records) != 25:
        raise PolicyReplayError("P090 total coverage is not exactly twenty-five records")
    if counts["recurrence_mismatch_count"] != 0:
        raise PolicyReplayError("P090 recurrence mismatch count is nonzero")
    if counts["public_strict_reduction_count"] != 0:
        raise PolicyReplayError("P090 public strict-reduction count is nonzero")
    for index, record in enumerate(baseline_records + control_records):
        if not isinstance(record, dict):
            raise PolicyReplayError(f"P090 record {index} is not an object")
        require_fields(record, REQUIRED_RECORD_FIELDS, f"P090 record {index}")
        if record["window_source"] not in SOURCE_CLASSES:
            raise PolicyReplayError(f"P090 record {record['record_id']} has unknown source label")
    return baseline_records, control_records


def spec_from_p090(record: dict[str, Any]) -> dict[str, Any]:
    source = str(record["window_source"])
    offset = int(record["first_recurrence_square_offset"])
    start = int(record.get("window_start_k", 0))
    stop = int(record.get("window_end_k", offset))

    if source == "public_predeclared":
        endpoint_inputs = ["N", "bits", "family", "predeclared_cap"]
        endpoint_expressions = {
            "start_k": "0",
            "end_k": "predeclared_family_cap(N, family, bits)",
        }
        reason_code = "public_predeclared_cap_no_public_strict_reduction"
    elif source == "supplied_gap_window":
        endpoint_inputs = ["N", "supplied_half_gap", "supplied_window"]
        endpoint_expressions = {
            "start_k": "supplied_window.start_k",
            "end_k": "supplied_window.end_k",
        }
        reason_code = "supplied_side_information_not_public_recovery"
    elif source == "factor_seeded":
        endpoint_inputs = ["p", "q", "factor_midpoint"]
        endpoint_expressions = {
            "start_k": "factor_seeded_midpoint_offset(p, q, N)",
            "end_k": "factor_seeded_midpoint_offset(p, q, N)",
        }
        reason_code = "factor_seeded_rejected_from_supported_public_claims"
    else:
        endpoint_inputs = ["N", "ceil_sqrt_N", "inclusive_fermat_replay_accounting", "first_square_offset"]
        endpoint_expressions = {
            "start_k": "0",
            "end_k": "first_square_offset_from_inclusive_fermat_replay(N)",
        }
        reason_code = "inclusive_fermat_equivalent_no_strict_reduction"

    return make_policy_spec(
        policy_id=f"p090::{record['record_id']}",
        origin="p090_replay",
        source_record_id=str(record["record_id"]),
        family=str(record["family"]),
        n=int(record["N"]),
        source_class=source,
        endpoint_inputs=endpoint_inputs,
        endpoint_expressions=endpoint_expressions,
        start_k=start,
        end_k=stop,
        claimed_candidate_count=int(record["recurrence_candidate_count"]),
        inclusive_fermat_candidate_count=int(record["inclusive_fermat_candidate_count"]),
        reason_code=reason_code,
        supported_public_claim=source in {"public_predeclared", "inclusive_fermat_equivalent"},
        rejected_from_supported_claims=source == "factor_seeded",
    )


def make_policy_spec(
    *,
    policy_id: str,
    origin: str,
    source_record_id: str,
    family: str,
    n: int,
    source_class: str,
    endpoint_inputs: list[str],
    endpoint_expressions: dict[str, str],
    start_k: int,
    end_k: int,
    claimed_candidate_count: int,
    inclusive_fermat_candidate_count: int,
    reason_code: str,
    supported_public_claim: bool,
    rejected_from_supported_claims: bool,
) -> dict[str, Any]:
    if source_class not in SOURCE_CLASSES:
        raise PolicyReplayError(f"{policy_id} has invalid source class {source_class}")
    if claimed_candidate_count < 0 or inclusive_fermat_candidate_count < 0:
        raise PolicyReplayError(f"{policy_id} has negative candidate count")
    inferred = endpoint_source_from_inputs(endpoint_inputs)
    forbidden_hidden_inputs = sorted((FACTOR_INPUTS | SUPPLIED_INPUTS) - set(endpoint_inputs))
    if source_class == "factor_seeded":
        forbidden_hidden_inputs = []
    return {
        "policy_id": policy_id,
        "origin": origin,
        "source_record_id": source_record_id,
        "family": family,
        "N": n,
        "source_class": source_class,
        "inferred_endpoint_source_class": inferred,
        "endpoint_source_mismatch": inferred != source_class,
        "endpoint_expressions": endpoint_expressions,
        "allowed_inputs": sorted(endpoint_inputs),
        "forbidden_hidden_inputs": forbidden_hidden_inputs,
        "inclusive": True,
        "window_start_k": start_k,
        "window_end_k": end_k,
        "claimed_candidate_count": claimed_candidate_count,
        "inclusive_fermat_candidate_count": inclusive_fermat_candidate_count,
        "strict_reduction_flag": claimed_candidate_count < inclusive_fermat_candidate_count,
        "supported_public_claim": supported_public_claim,
        "rejected_from_supported_claims": rejected_from_supported_claims,
        "reason_code": reason_code,
    }


def generated_specs_from_baseline(record: dict[str, Any]) -> list[dict[str, Any]]:
    family = str(record["family"])
    n = int(record["N"])
    offset = int(record["first_recurrence_square_offset"])
    inclusive_count = int(record["inclusive_fermat_candidate_count"])
    cap = public_cap_for_record(record)
    return [
        make_policy_spec(
            policy_id=f"generated::{family}::public_cap_v2",
            origin="generated_policy_spec",
            source_record_id=str(record["record_id"]),
            family=family,
            n=n,
            source_class="public_predeclared",
            endpoint_inputs=["N", "bits", "family", "predeclared_cap"],
            endpoint_expressions={"start_k": "0", "end_k": "predeclared_family_cap_v2(N, family, bits)"},
            start_k=0,
            end_k=cap,
            claimed_candidate_count=inclusive_count,
            inclusive_fermat_candidate_count=inclusive_count,
            reason_code="public_cap_contains_inclusive_success_no_strict_claim",
            supported_public_claim=True,
            rejected_from_supported_claims=False,
        ),
        make_policy_spec(
            policy_id=f"generated::{family}::inclusive_prefix",
            origin="generated_policy_spec",
            source_record_id=str(record["record_id"]),
            family=family,
            n=n,
            source_class="inclusive_fermat_equivalent",
            endpoint_inputs=["N", "ceil_sqrt_N", "inclusive_fermat_replay_accounting", "first_square_offset"],
            endpoint_expressions={"start_k": "0", "end_k": "first_square_offset_from_inclusive_fermat_replay(N)"},
            start_k=0,
            end_k=offset,
            claimed_candidate_count=inclusive_count,
            inclusive_fermat_candidate_count=inclusive_count,
            reason_code="generated_inclusive_fermat_equivalent",
            supported_public_claim=True,
            rejected_from_supported_claims=False,
        ),
        make_policy_spec(
            policy_id=f"generated::{family}::supplied_offset_singleton",
            origin="generated_policy_spec",
            source_record_id=str(record["record_id"]),
            family=family,
            n=n,
            source_class="supplied_gap_window",
            endpoint_inputs=["N", "supplied_offset", "supplied_window"],
            endpoint_expressions={"start_k": "supplied_offset", "end_k": "supplied_offset"},
            start_k=offset,
            end_k=offset,
            claimed_candidate_count=1,
            inclusive_fermat_candidate_count=inclusive_count,
            reason_code="supplied_singleton_side_information",
            supported_public_claim=False,
            rejected_from_supported_claims=False,
        ),
        make_policy_spec(
            policy_id=f"generated::{family}::factor_midpoint_reject",
            origin="generated_policy_spec",
            source_record_id=str(record["record_id"]),
            family=family,
            n=n,
            source_class="factor_seeded",
            endpoint_inputs=["p", "q", "factor_midpoint"],
            endpoint_expressions={
                "start_k": "factor_seeded_midpoint_offset(p, q, N)",
                "end_k": "factor_seeded_midpoint_offset(p, q, N)",
            },
            start_k=offset,
            end_k=offset,
            claimed_candidate_count=1,
            inclusive_fermat_candidate_count=inclusive_count,
            reason_code="factor_seeded_reject_control",
            supported_public_claim=False,
            rejected_from_supported_claims=True,
        ),
    ]


def count_by(items: list[dict[str, Any]], key: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for item in items:
        value = str(item[key])
        counts[value] = counts.get(value, 0) + 1
    return dict(sorted(counts.items()))


def build_policy_payload() -> tuple[dict[str, Any], dict[str, Any]]:
    p090 = load_json(P090_REPORT, "P090 report")
    baseline_records, control_records = validate_p090_report(p090)

    p090_specs = [spec_from_p090(record) for record in baseline_records + control_records]
    generated_specs: list[dict[str, Any]] = []
    for record in baseline_records:
        generated_specs.extend(generated_specs_from_baseline(record))
    all_specs = p090_specs + generated_specs

    mismatches = [spec for spec in all_specs if spec["endpoint_source_mismatch"]]
    public_strict = [
        spec
        for spec in all_specs
        if spec["source_class"] == "public_predeclared" and spec["strict_reduction_flag"]
    ]
    supplied_strict = [
        spec
        for spec in all_specs
        if spec["source_class"] == "supplied_gap_window" and spec["strict_reduction_flag"]
    ]
    factor_seeded = [spec for spec in all_specs if spec["source_class"] == "factor_seeded"]
    factor_supported = [
        spec for spec in factor_seeded if spec["supported_public_claim"] or not spec["rejected_from_supported_claims"]
    ]
    supplied_public_recovery = [
        spec for spec in all_specs if spec["source_class"] == "supplied_gap_window" and spec["supported_public_claim"]
    ]

    fail_closed_reasons = []
    if len(p090_specs) != 25:
        fail_closed_reasons.append("P090 replay did not cover all 25 records")
    if len(generated_specs) < 12:
        fail_closed_reasons.append("fewer than 12 generated policy specs")
    if mismatches:
        fail_closed_reasons.append("endpoint-source mismatches were recorded")
    if public_strict:
        fail_closed_reasons.append("public-only policy claimed strict reduction over inclusive Fermat")
    if factor_supported:
        fail_closed_reasons.append("factor-seeded policy was treated as a supported public claim")
    if supplied_public_recovery:
        fail_closed_reasons.append("supplied-gap policy was treated as public recovery from N")

    status = "passed" if not fail_closed_reasons else "failed_closed"
    bounded_claim = (
        "P092-W01 normalizes all 25 P090 records plus 20 generated policy specs "
        "into endpoint-policy fields with zero endpoint-source mismatches and "
        "zero public-only strict-reduction flags. Supplied-window reductions are "
        "side-information records, and factor-seeded policies are rejected from "
        "supported public claims. The result is finite to these records and specs."
        if status == "passed"
        else "No P092 claim is promoted because the endpoint-policy gate failed closed."
    )

    policy_payload = {
        "problem_id": "problem_92",
        "work_order_id": "P092-W01-policy-normal-form-gate",
        "schema_name": "p092_endpoint_policy_normal_form_v1",
        "generated_at": "deterministic_no_runtime_timestamp",
        "field_definitions": {
            "policy_id": "Stable policy identifier.",
            "source_class": "Declared endpoint source class.",
            "endpoint_expressions": "Symbolic start/end expressions in k-offset coordinates.",
            "allowed_inputs": "Inputs the endpoint expression may use.",
            "forbidden_hidden_inputs": "Hidden inputs disallowed for the declared policy.",
            "inclusive": "Whether the interval endpoints are inclusive.",
            "claimed_candidate_count": "Candidate count charged by the policy.",
            "inclusive_fermat_candidate_count": "Fermat replay count through the first square.",
            "strict_reduction_flag": "True only when claimed_candidate_count is smaller.",
            "reason_code": "Bounded reason for the source classification.",
        },
        "source_class_definitions": {
            "public_predeclared": "Endpoints use only N, public row metadata, and a fixed policy rule.",
            "inclusive_fermat_equivalent": "Endpoints are inclusive Fermat replay accounting through the first square.",
            "supplied_gap_window": "Endpoints require an explicitly supplied gap/window/offset input.",
            "factor_seeded": "Endpoints require p, q, midpoint, or equivalent factor data.",
        },
        "policies": all_specs,
    }

    report = {
        "problem_id": "problem_92",
        "work_order_id": "P092-W01-policy-normal-form-gate",
        "generated_at": "deterministic_no_runtime_timestamp",
        "status": status,
        "fail_closed_reasons": fail_closed_reasons,
        "input_paths": {
            "p090_report": rel(P090_REPORT),
            "p055_report": rel(P055_REPORT),
            "p078_replay": rel(P078_REPLAY),
        },
        "input_sha256": {
            "p090_report": sha256_file(P090_REPORT),
            "p055_report": sha256_file(P055_REPORT),
            "p078_replay": sha256_file(P078_REPLAY),
        },
        "policy_spec_path": rel(POLICY_SPEC_PATH),
        "lean_artifact_path": rel(LEAN_PATH),
        "counts": {
            "p090_record_count": len(p090_specs),
            "p090_baseline_record_count": len(baseline_records),
            "p090_control_record_count": len(control_records),
            "generated_policy_spec_count": len(generated_specs),
            "total_policy_spec_count": len(all_specs),
            "p090_label_counts": count_by(p090_specs, "source_class"),
            "generated_label_counts": count_by(generated_specs, "source_class"),
            "total_label_counts": count_by(all_specs, "source_class"),
            "endpoint_source_mismatch_count": len(mismatches),
            "public_strict_reduction_count": len(public_strict),
            "supplied_strict_reduction_count": len(supplied_strict),
            "factor_seeded_policy_count": len(factor_seeded),
            "factor_seeded_rejection_count": sum(
                1 for spec in factor_seeded if spec["rejected_from_supported_claims"]
            ),
            "factor_seeded_supported_public_claim_count": len(factor_supported),
            "supplied_public_recovery_count": len(supplied_public_recovery),
        },
        "endpoint_source_mismatches": [
            {
                "policy_id": spec["policy_id"],
                "source_class": spec["source_class"],
                "inferred_endpoint_source_class": spec["inferred_endpoint_source_class"],
            }
            for spec in mismatches
        ],
        "command_lines": [
            COMMAND_SELF_TEST,
            COMMAND_UPDATE_MANIFEST,
            COMMAND_JSON_TOOL_SPECS,
            COMMAND_JSON_TOOL_REPORT,
            COMMAND_JSON_TOOL_MANIFEST,
            COMMAND_LEAN,
            COMMAND_PLACEHOLDER_SCAN,
        ],
        "bounded_claim_statement": bounded_claim,
        "claim_boundary": [
            "Finite replay over the 25 P090 records plus 20 deterministic generated policy specs only.",
            "No practical RSA break, public close-prime detector, average-case RSA claim, asymptotic speed-up, GNFS/Coppersmith/lattice claim, GPU claim, or remote-compute claim.",
            "Supplied-gap/window endpoint reductions are side-information records, not public recovery from N.",
            "Factor-seeded endpoint policies are rejected from supported public claims.",
            "The Lean lemma is only a local interval-count normal-form lemma for inclusive Fermat prefixes.",
        ],
    }
    return policy_payload, report


def write_policy_artifacts() -> dict[str, Any]:
    policy_payload, report = build_policy_payload()
    write_json(POLICY_SPEC_PATH, policy_payload)
    report["policy_spec_sha256"] = sha256_file(POLICY_SPEC_PATH)
    write_json(REPORT_PATH, report)
    return report


def manifest_entry(path: Path, type_name: str, description: str, commands: list[str]) -> dict[str, Any]:
    inputs = [
        {"path": rel(P090_REPORT), "sha256": sha256_file(P090_REPORT), "role": "P090 baseline report"},
        {"path": rel(P055_REPORT), "sha256": sha256_file(P055_REPORT), "role": "P055 source report"},
        {"path": rel(P078_REPLAY), "sha256": sha256_file(P078_REPLAY), "role": "P078 replay report"},
    ]
    return {
        "path": rel(path),
        "sha256": sha256_file(path),
        "type": type_name,
        "description": description,
        "commands": commands,
        "inputs": inputs,
        "parameters": {
            "p090_records": 25,
            "generated_policy_specs": 20,
            "source_classes": sorted(SOURCE_CLASSES),
            "lean_theorem": "inclusive_fermat_prefix_not_strict_reduction",
        },
    }


def update_manifest(report: dict[str, Any]) -> None:
    manifest = load_json(MANIFEST_PATH, "P092 artifact manifest")
    if not isinstance(manifest, dict):
        raise PolicyReplayError("P092 artifact manifest is not an object")
    artifacts = manifest.setdefault("artifacts", [])
    if not isinstance(artifacts, list):
        raise PolicyReplayError("P092 artifact manifest artifacts field is not an array")

    entries = [
        manifest_entry(
            Path(__file__).resolve(),
            "policy_replay_script",
            "Deterministic CPU-local endpoint-policy normal-form replay script.",
            [COMMAND_SELF_TEST],
        ),
        manifest_entry(
            POLICY_SPEC_PATH,
            "policy_spec_json",
            "Endpoint-policy normal-form specs for P090 replay records and generated controls.",
            [COMMAND_SELF_TEST, COMMAND_JSON_TOOL_SPECS],
        ),
        manifest_entry(
            REPORT_PATH,
            "json_report",
            "Compact P092 replay report with coverage, label, mismatch, and strict-reduction counts.",
            [COMMAND_SELF_TEST, COMMAND_JSON_TOOL_REPORT],
        ),
        manifest_entry(
            LEAN_PATH,
            "lean_proof",
            "Standalone local interval-count normal-form lemma for inclusive Fermat prefixes.",
            [COMMAND_LEAN, COMMAND_PLACEHOLDER_SCAN],
        ),
    ]
    if RESULT_PATH.is_file():
        entries.append(
            manifest_entry(
                RESULT_PATH,
                "result_note",
                "P092-W01 result note with commands, counts, claim boundary, and paper effect.",
                [],
            )
        )

    existing_by_path = {entry.get("path"): entry for entry in artifacts if isinstance(entry, dict)}
    for entry in entries:
        existing_by_path[entry["path"]] = entry
    manifest["artifacts"] = [existing_by_path[path] for path in sorted(existing_by_path)]
    manifest["problem"] = "problem_92"
    manifest["updated_at"] = "2026-05-22T16:51:29Z"
    manifest["last_report_status"] = report["status"]
    manifest["last_report_counts"] = report["counts"]
    write_json(MANIFEST_PATH, manifest)


def self_test(update_manifest_flag: bool) -> dict[str, Any]:
    report = write_policy_artifacts()
    if update_manifest_flag:
        update_manifest(report)
    if report["status"] != "passed":
        raise PolicyReplayError("; ".join(report["fail_closed_reasons"]))
    counts = report["counts"]
    if counts["p090_record_count"] != 25:
        raise PolicyReplayError("expected exactly 25 P090 policy specs")
    if counts["generated_policy_spec_count"] < 12:
        raise PolicyReplayError("expected at least 12 generated policy specs")
    if counts["endpoint_source_mismatch_count"] != 0:
        raise PolicyReplayError("expected zero endpoint-source mismatches")
    if counts["public_strict_reduction_count"] != 0:
        raise PolicyReplayError("expected zero public strict-reduction flags")
    if counts["factor_seeded_supported_public_claim_count"] != 0:
        raise PolicyReplayError("expected zero supported public claims from factor-seeded specs")
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="write artifacts and verify pass criteria")
    parser.add_argument("--update-manifest", action="store_true", help="update artifacts/manifest.json")
    args = parser.parse_args()

    try:
        if args.self_test:
            report = self_test(update_manifest_flag=args.update_manifest)
        else:
            report = write_policy_artifacts()
            if args.update_manifest:
                update_manifest(report)
        print(
            json.dumps(
                {
                    "status": report["status"],
                    "report": rel(REPORT_PATH),
                    "policy_specs": rel(POLICY_SPEC_PATH),
                    "counts": report["counts"],
                },
                sort_keys=True,
            )
        )
        return 0
    except PolicyReplayError as exc:
        print(f"FAIL_CLOSED: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

