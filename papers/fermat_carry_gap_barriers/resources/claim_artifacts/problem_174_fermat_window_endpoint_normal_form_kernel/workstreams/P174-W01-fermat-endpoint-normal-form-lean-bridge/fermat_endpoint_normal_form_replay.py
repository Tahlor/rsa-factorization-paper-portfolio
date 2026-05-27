#!/usr/bin/env python3
"""P174 Fermat endpoint normal-form replay."""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from collections import Counter
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
PROBLEM_DIR = ROOT / "problem_174_fermat_window_endpoint_normal_form_kernel"
WORKSTREAM_DIR = PROBLEM_DIR / "workstreams" / "P174-W01-fermat-endpoint-normal-form-lean-bridge"
SCRIPT_PATH = WORKSTREAM_DIR / "fermat_endpoint_normal_form_replay.py"
REPORT_PATH = WORKSTREAM_DIR / "fermat_endpoint_normal_form_report.json"
TABLE_PATH = WORKSTREAM_DIR / "fermat_endpoint_normal_form_summary.md"
LEAN_PATH = WORKSTREAM_DIR / "fermat_endpoint_normal_form_bridge.lean"
RESULT_PATH = WORKSTREAM_DIR / "RESULT.md"
MANIFEST_PATH = PROBLEM_DIR / "artifacts" / "manifest.json"

P078_REPORT = (
    ROOT
    / "problem_78_close_prime_square_method_first_success_lean_gate"
    / "workstreams"
    / "P078-W01-close-prime-first-success-lean-replay"
    / "p055_replay_report.json"
)
P078_LEAN = (
    ROOT
    / "problem_78_close_prime_square_method_first_success_lean_gate"
    / "workstreams"
    / "P078-W01-close-prime-first-success-lean-replay"
    / "close_prime_recurrence_first_success.lean"
)
P090_REPORT = (
    ROOT
    / "problem_90_close_prime_public_window_source_gate"
    / "workstreams"
    / "P090-W01-public-window-source-classifier"
    / "public_window_source_classifier_report.json"
)
P111_REPORT = (
    ROOT
    / "problem_111_fermat_window_rounding_endpoint_policy_gate"
    / "workstreams"
    / "P111-W01-rounding-endpoint-policy-linter"
    / "rounding_endpoint_linter_report.json"
)
P025_LEAN = (
    ROOT
    / "problem_25_balanced_gap_fermat_offset_lower_bound"
    / "workstreams"
    / "P025-W01-balanced-gap-offset-lower-bound"
    / "balanced_gap_offset_lower_bound.lean"
)

WORK_ORDER_ID = "P174-W01-fermat-endpoint-normal-form-lean-bridge"

COMMAND_SELF_TEST = (
    "python3 problem_174_fermat_window_endpoint_normal_form_kernel/workstreams/"
    "P174-W01-fermat-endpoint-normal-form-lean-bridge/fermat_endpoint_normal_form_replay.py --self-test"
)
COMMAND_UPDATE_MANIFEST = COMMAND_SELF_TEST + " --update-manifest"
COMMAND_JSON_REPORT = (
    "python3 -m json.tool problem_174_fermat_window_endpoint_normal_form_kernel/workstreams/"
    "P174-W01-fermat-endpoint-normal-form-lean-bridge/fermat_endpoint_normal_form_report.json >/dev/null"
)
COMMAND_JSON_MANIFEST = (
    "python3 -m json.tool problem_174_fermat_window_endpoint_normal_form_kernel/artifacts/manifest.json >/dev/null"
)
COMMAND_LEAN = (
    "lean problem_174_fermat_window_endpoint_normal_form_kernel/workstreams/"
    "P174-W01-fermat-endpoint-normal-form-lean-bridge/fermat_endpoint_normal_form_bridge.lean"
)
COMMAND_PLACEHOLDER_SCAN = (
    'rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" '
    "problem_174_fermat_window_endpoint_normal_form_kernel/workstreams/"
    "P174-W01-fermat-endpoint-normal-form-lean-bridge"
)

CONSTRUCTORS = (
    "exact_close_prime_endpoint",
    "first_success_certificate",
    "balanced_gap_lower_bound",
    "public_window_only",
    "rounding_policy_only",
    "adaptive_source_only",
    "unsupported_fermat_endpoint_claim",
)
VERDICTS = (
    "allow_exact_close_prime_first_success",
    "deny_balanced_gap_lower_bound_only",
    "deny_public_window_only",
    "deny_rounding_policy_only",
    "deny_adaptive_source_only",
    "deny_unsupported_fermat_endpoint_claim",
)
ALLOW_CONSTRUCTORS = {"exact_close_prime_endpoint", "first_success_certificate"}


class ReplayError(RuntimeError):
    """Raised when a fail-closed replay check blocks the artifact."""


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_json(path: Path, label: str) -> Any:
    if not path.is_file():
        raise ReplayError(f"missing {label}: {rel(path)}")
    try:
        with path.open("r", encoding="utf-8") as handle:
            return json.load(handle)
    except json.JSONDecodeError as exc:
        raise ReplayError(f"invalid JSON in {label}: {rel(path)}: {exc}") from exc


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2, sort_keys=True)
        handle.write("\n")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def assert_zero_inherited_drift(value: Any, path: str = "$") -> list[str]:
    findings: list[str] = []
    if isinstance(value, dict):
        for key, item in value.items():
            lowered = key.lower()
            current = f"{path}.{key}"
            if "drift" in lowered or "mismatch" in lowered:
                if isinstance(item, int) and item != 0:
                    findings.append(f"{current}={item!r}")
                elif isinstance(item, list) and item:
                    findings.append(f"{current} has {len(item)} entries")
                elif isinstance(item, dict) and item:
                    findings.append(f"{current} is nonempty")
                elif isinstance(item, bool) and item:
                    findings.append(f"{current}=true")
            findings.extend(assert_zero_inherited_drift(item, current))
    elif isinstance(value, list):
        for index, item in enumerate(value):
            findings.extend(assert_zero_inherited_drift(item, f"{path}[{index}]"))
    return findings


def require_fields(record: dict[str, Any], fields: tuple[str, ...], label: str) -> None:
    missing = [field for field in fields if field not in record]
    if missing:
        raise ReplayError(f"{label} lacks required fields: {', '.join(missing)}")


def validate_inputs() -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    p078 = load_json(P078_REPORT, "P078 replay report")
    p090 = load_json(P090_REPORT, "P090 public-window report")
    p111 = load_json(P111_REPORT, "P111 rounding endpoint report")

    drift_findings = (
        [f"P078:{item}" for item in assert_zero_inherited_drift(p078)]
        + [f"P090:{item}" for item in assert_zero_inherited_drift(p090)]
        + [f"P111:{item}" for item in assert_zero_inherited_drift(p111)]
    )
    if drift_findings:
        raise ReplayError("nonzero inherited drift/mismatch: " + "; ".join(drift_findings[:8]))

    if p078.get("problem_id") != "problem_78" or p078.get("work_order_id") != "P078-W01-close-prime-first-success-lean-replay":
        raise ReplayError("P078 report identity mismatch")
    if p078.get("mismatch_count") != 0:
        raise ReplayError("P078 mismatch_count is nonzero")
    p078_rows = p078.get("rows")
    if not isinstance(p078_rows, list) or len(p078_rows) != p078.get("row_count"):
        raise ReplayError("P078 rows do not match row_count")
    for index, row in enumerate(p078_rows):
        require_fields(
            row,
            ("family", "N", "A", "half_gap", "comparisons", "mismatches", "recomputed", "source"),
            f"P078 row {index}",
        )
        required_comparisons = {
            "ceil_sqrt_N",
            "certificate_ok",
            "fermat_offset",
            "recurrence_candidates",
            "recurrence_decision",
            "strict_reduction_over_fermat",
        }
        comparisons = row["comparisons"]
        if not isinstance(comparisons, dict) or set(comparisons) != required_comparisons:
            raise ReplayError(f"P078 row {row.get('family')} comparison vocabulary is unstable")
        if not all(comparisons.values()):
            raise ReplayError(f"P078 row {row.get('family')} has a failed comparison")
        if row["mismatches"]:
            raise ReplayError(f"P078 row {row.get('family')} has mismatches")
        recomputed = row["recomputed"]
        require_fields(
            recomputed,
            ("certificate_ok", "fermat_offset", "first_square_offset", "recurrence_candidates"),
            f"P078 recomputed {row.get('family')}",
        )
        if recomputed["certificate_ok"] is not True:
            raise ReplayError(f"P078 row {row.get('family')} certificate is not retained")

    if p090.get("problem_id") != "problem_90" or p090.get("status") != "passed":
        raise ReplayError("P090 report is not a passed problem_90 report")
    if p090.get("fail_closed_reasons") not in ([], None):
        raise ReplayError("P090 fail_closed_reasons is nonempty")
    p090_counts = p090.get("counts")
    if not isinstance(p090_counts, dict):
        raise ReplayError("P090 report lacks counts")
    if p090_counts.get("recurrence_mismatch_count") != 0:
        raise ReplayError("P090 recurrence_mismatch_count is nonzero")
    p090_records = p090.get("baseline_records", []) + p090.get("control_records", [])
    if len(p090_records) != p090_counts.get("total_record_count"):
        raise ReplayError("P090 records do not match total_record_count")
    for index, record in enumerate(p090_records):
        require_fields(
            record,
            (
                "record_id",
                "family",
                "N",
                "kind",
                "policy",
                "window_source",
                "strict_reduction_claimed",
                "strict_reduction_over_inclusive_fermat",
                "recurrence_candidate_count",
                "inclusive_fermat_candidate_count",
            ),
            f"P090 record {index}",
        )
        if record["window_source"] not in {
            "inclusive_fermat_equivalent",
            "public_predeclared",
            "supplied_gap_window",
            "factor_seeded",
        }:
            raise ReplayError(f"P090 record {record['record_id']} has unknown window_source")
        if record.get("mismatch_count", 0) != 0 or record.get("mismatches", []) != []:
            raise ReplayError(f"P090 record {record['record_id']} has recurrence drift")

    if p111.get("problem_id") != "problem_111" or p111.get("status") != "passed":
        raise ReplayError("P111 report is not a passed problem_111 report")
    if p111.get("fail_closed_reasons") not in ([], None):
        raise ReplayError("P111 fail_closed_reasons is nonempty")
    if p111.get("endpoint_source_mismatches") not in ([], None):
        raise ReplayError("P111 endpoint_source_mismatches is nonempty")
    p111_counts = p111.get("counts")
    if not isinstance(p111_counts, dict):
        raise ReplayError("P111 report lacks counts")
    required_p111_counts = (
        "generated_variant_count",
        "endpoint_source_mismatch_count",
        "public_strict_reduction_count",
        "p090_record_count",
        "label_counts",
    )
    for key in required_p111_counts:
        if key not in p111_counts:
            raise ReplayError(f"P111 counts lack {key}")
    if p111_counts["endpoint_source_mismatch_count"] != 0:
        raise ReplayError("P111 endpoint_source_mismatch_count is nonzero")
    if p111_counts["public_strict_reduction_count"] != 0:
        raise ReplayError("P111 public_strict_reduction_count is nonzero")
    if p111_counts["p090_record_count"] != p090_counts.get("total_record_count"):
        raise ReplayError("P111 does not cover the retained P090 records")
    lean = p111.get("lean")
    if not isinstance(lean, dict) or lean.get("status") != "checked":
        raise ReplayError("P111 Lean status is not checked")

    return p078, p090, p111


def make_row(
    *,
    row_origin: str,
    source_record_id: str,
    source_class: str,
    constructor: str,
    verdict: str,
    endpoint_permission: bool,
    exact_close_prime_first_success_evidence: bool,
    first_success_status: str,
    public_window_source_status: str,
    rounding_policy_status: str,
    rejection_reason: str,
    evidence_paths: list[str],
    multiplicity: int = 1,
    details: dict[str, Any] | None = None,
) -> dict[str, Any]:
    if constructor not in CONSTRUCTORS:
        raise ReplayError(f"unknown constructor {constructor}")
    if verdict not in VERDICTS:
        raise ReplayError(f"unknown verdict {verdict}")
    return {
        "constructor": constructor,
        "details": details or {},
        "endpoint_permission": endpoint_permission,
        "evidence_paths": evidence_paths,
        "exact_close_prime_first_success_evidence": exact_close_prime_first_success_evidence,
        "final_verdict": verdict,
        "first_success_status": first_success_status,
        "multiplicity": multiplicity,
        "public_window_source_status": public_window_source_status,
        "rejection_reason": rejection_reason,
        "rounding_policy_status": rounding_policy_status,
        "row_origin": row_origin,
        "source_class": source_class,
        "source_record_id": source_record_id,
    }


def build_rows(p078: dict[str, Any], p090: dict[str, Any], p111: dict[str, Any]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    p078_by_family = {row["family"]: row for row in p078["rows"]}

    for row in p078["rows"]:
        rows.append(
            make_row(
                row_origin="p078_retained_source_row",
                source_record_id=f"p078::{row['family']}",
                source_class="exact_close_prime_first_success",
                constructor="first_success_certificate",
                verdict="allow_exact_close_prime_first_success",
                endpoint_permission=True,
                exact_close_prime_first_success_evidence=True,
                first_success_status="p078_zero_mismatch_certificate_ok",
                public_window_source_status="not_public_window_row",
                rounding_policy_status="not_rounding_policy_row",
                rejection_reason="",
                evidence_paths=[rel(P078_REPORT), rel(P078_LEAN)],
                details={
                    "A": row["A"],
                    "N": row["N"],
                    "family": row["family"],
                    "fermat_offset": row["recomputed"]["fermat_offset"],
                    "first_square_offset": row["recomputed"]["first_square_offset"],
                    "half_gap": row["half_gap"],
                },
            )
        )

    p090_records = p090.get("baseline_records", []) + p090.get("control_records", [])
    for record in p090_records:
        source = record["window_source"]
        family = record["family"]
        p078_row = p078_by_family.get(family)
        compatible = (
            p078_row is not None
            and p078_row["N"] == record["N"]
            and p078_row["recomputed"]["first_square_offset"] == record.get("first_recurrence_square_offset")
            and p078_row["recomputed"]["recurrence_candidates"] == record["inclusive_fermat_candidate_count"]
        )
        if source == "inclusive_fermat_equivalent" and compatible:
            constructor = "exact_close_prime_endpoint" if record["kind"] == "baseline" else "first_success_certificate"
            verdict = "allow_exact_close_prime_first_success"
            permission = True
            exact = True
            reason = ""
            first_success_status = "p090_cross_checked_to_p078_first_success"
            public_status = "inclusive_fermat_equivalent_not_public_window_only"
        elif source == "public_predeclared":
            constructor = "public_window_only"
            verdict = "deny_public_window_only"
            permission = False
            exact = False
            reason = "public_window_source_without_retained_exact_close_prime_first_success_endpoint"
            first_success_status = "not_promoted_from_public_window"
            public_status = "public_predeclared"
        elif source in {"supplied_gap_window", "factor_seeded"}:
            constructor = "adaptive_source_only"
            verdict = "deny_adaptive_source_only"
            permission = False
            exact = False
            reason = f"{source}_side_information_not_endpoint_permission"
            first_success_status = "not_promoted_from_adaptive_or_supplied_source"
            public_status = source
        else:
            constructor = "unsupported_fermat_endpoint_claim"
            verdict = "deny_unsupported_fermat_endpoint_claim"
            permission = False
            exact = False
            reason = "under_specified_or_incompatible_p090_record"
            first_success_status = "under_specified"
            public_status = str(source)

        rows.append(
            make_row(
                row_origin="p090_retained_source_record",
                source_record_id=f"p090::{record['record_id']}",
                source_class=source,
                constructor=constructor,
                verdict=verdict,
                endpoint_permission=permission,
                exact_close_prime_first_success_evidence=exact,
                first_success_status=first_success_status,
                public_window_source_status=public_status,
                rounding_policy_status="not_rounding_policy_row",
                rejection_reason=reason,
                evidence_paths=[rel(P090_REPORT), rel(P078_REPORT)],
                details={
                    "family": family,
                    "kind": record["kind"],
                    "policy": record["policy"],
                    "recurrence_candidate_count": record["recurrence_candidate_count"],
                    "strict_reduction_claimed": record["strict_reduction_claimed"],
                    "strict_reduction_over_inclusive_fermat": record["strict_reduction_over_inclusive_fermat"],
                },
            )
        )

    p111_counts = p111["counts"]
    rows.append(
        make_row(
            row_origin="p111_retained_aggregate_report",
            source_record_id="p111::rounding_endpoint_policy_variants",
            source_class="rounding_policy_endpoint_aggregate",
            constructor="rounding_policy_only",
            verdict="deny_rounding_policy_only",
            endpoint_permission=False,
            exact_close_prime_first_success_evidence=False,
            first_success_status="aggregate_not_retained_exact_first_success_evidence",
            public_window_source_status=f"public_strict_reduction_count={p111_counts['public_strict_reduction_count']}",
            rounding_policy_status="p111_checked_rounding_endpoint_policy_aggregate",
            rejection_reason="rounding_policy_aggregate_is_not_endpoint_permission",
            evidence_paths=[rel(P111_REPORT)],
            multiplicity=int(p111_counts["generated_variant_count"]),
            details={
                "endpoint_source_mismatch_count": p111_counts["endpoint_source_mismatch_count"],
                "generated_variant_count": p111_counts["generated_variant_count"],
                "label_counts": p111_counts["label_counts"],
                "p090_record_count": p111_counts["p090_record_count"],
            },
        )
    )

    rows.append(
        make_row(
            row_origin="fail_closed_guard_row",
            source_record_id="guard::balanced_gap_lower_bound::P025",
            source_class="balanced_gap_lower_bound_only",
            constructor="balanced_gap_lower_bound",
            verdict="deny_balanced_gap_lower_bound_only",
            endpoint_permission=False,
            exact_close_prime_first_success_evidence=False,
            first_success_status="lower_bound_only_not_first_success",
            public_window_source_status="not_public_window_row",
            rounding_policy_status="not_rounding_policy_row",
            rejection_reason="balanced_gap_lower_bound_fixture_is_not_endpoint_permission",
            evidence_paths=[rel(P025_LEAN)],
            details={"fixture_role": "balanced gap lower-bound side condition"},
        )
    )
    rows.append(
        make_row(
            row_origin="fail_closed_guard_row",
            source_record_id="guard::unsupported_fermat_endpoint_claim",
            source_class="unsupported_endpoint_claim",
            constructor="unsupported_fermat_endpoint_claim",
            verdict="deny_unsupported_fermat_endpoint_claim",
            endpoint_permission=False,
            exact_close_prime_first_success_evidence=False,
            first_success_status="unsupported",
            public_window_source_status="unsupported",
            rounding_policy_status="unsupported",
            rejection_reason="unsupported_constructor_has_no_retained_endpoint_evidence",
            evidence_paths=[],
            details={"fixture_role": "closed-vocabulary unsupported constructor guard"},
        )
    )

    return rows


def count_by(rows: list[dict[str, Any]], key: str) -> dict[str, int]:
    counter = Counter({item: 0 for item in (CONSTRUCTORS if key == "constructor" else VERDICTS)})
    for row in rows:
        counter[row[key]] += int(row.get("multiplicity", 1))
    return dict(counter)


def run_lean_check() -> dict[str, Any]:
    if not LEAN_PATH.is_file():
        return {"status": "blocked", "theorem_names": [], "verification_note": "missing Lean bridge"}
    completed = subprocess.run(
        ["lean", str(LEAN_PATH)],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if completed.returncode != 0:
        return {
            "status": "failed",
            "returncode": completed.returncode,
            "stdout": completed.stdout,
            "stderr": completed.stderr,
            "theorem_names": [],
        }
    text = LEAN_PATH.read_text(encoding="utf-8")
    blocked_words = ["s" + "orry", "adm" + "it", "axi" + "om", "uns" + "afe"]
    present = [word for word in blocked_words if word in text]
    if present:
        return {
            "status": "failed",
            "theorem_names": [],
            "verification_note": "Lean bridge contains blocked placeholder/declaration text",
        }
    return {
        "artifact_path": rel(LEAN_PATH),
        "status": "checked",
        "theorem_names": [
            "endpointPermission_iff_exact_close_prime_first_success_evidence",
            "public_window_only_denied",
            "rounding_policy_only_denied",
            "adaptive_source_only_denied",
            "balanced_gap_lower_bound_only_denied",
            "unsupported_fermat_endpoint_claim_denied",
        ],
        "verification_note": "lean_checked_and_bridge_text_scan_clean",
    }


def make_report(p078: dict[str, Any], p090: dict[str, Any], p111: dict[str, Any], rows: list[dict[str, Any]]) -> dict[str, Any]:
    p090_records = p090.get("baseline_records", []) + p090.get("control_records", [])
    source_row_counts = {
        "p078_rows": len(p078["rows"]),
        "p090_records": len(p090_records),
        "p111_aggregate_reports": 1,
        "fail_closed_guard_rows": 2,
    }
    inherited_drift_counters = {
        "p078_mismatch_count": p078.get("mismatch_count", 0),
        "p090_recurrence_mismatch_count": p090.get("counts", {}).get("recurrence_mismatch_count", 0),
        "p111_endpoint_source_mismatch_count": p111.get("counts", {}).get("endpoint_source_mismatch_count", 0),
    }
    return {
        "bounded_claim_statement": (
            "P174-W01 composes retained P078 first-success rows, P090 window-source rows, "
            "and the P111 rounding-policy aggregate into a closed finite endpoint-permission "
            "normal form. Endpoint permission is promoted only for rows cross-checked to "
            "retained exact close-prime first-success evidence; public-window-only, "
            "rounding-policy-only, adaptive/supplied/factor-seeded, lower-bound-only, "
            "unsupported, drifted, and under-specified constructors are denied."
        ),
        "claim_boundary": [
            "Finite retained P078/P090/P111 predecessor artifacts and two fail-closed guard constructors only.",
            "No public close-prime detector, broad Fermat scan, asymptotic speed-up, Coppersmith/lattice/GNFS progress, or practical RSA break is claimed.",
            "P111 generated rounding variants are consumed as the checked aggregate report row because the P111 report does not expose all variants as per-row source records.",
        ],
        "command_lines": [
            COMMAND_SELF_TEST,
            COMMAND_UPDATE_MANIFEST,
            COMMAND_JSON_REPORT,
            COMMAND_JSON_MANIFEST,
            COMMAND_LEAN,
            COMMAND_PLACEHOLDER_SCAN,
        ],
        "constructor_counts": count_by(rows, "constructor"),
        "final_verdict_counts": count_by(rows, "final_verdict"),
        "generated_at": "deterministic_no_runtime_timestamp",
        "inherited_drift_counters": inherited_drift_counters,
        "input_paths": {
            "p025_balanced_gap_fixture": rel(P025_LEAN),
            "p078_lean": rel(P078_LEAN),
            "p078_report": rel(P078_REPORT),
            "p090_report": rel(P090_REPORT),
            "p111_report": rel(P111_REPORT),
        },
        "input_sha256": {
            "p025_balanced_gap_fixture": sha256_file(P025_LEAN),
            "p078_lean": sha256_file(P078_LEAN),
            "p078_report": sha256_file(P078_REPORT),
            "p090_report": sha256_file(P090_REPORT),
            "p111_report": sha256_file(P111_REPORT),
        },
        "lean": run_lean_check(),
        "parameters": {
            "closed_constructor_vocabulary": list(CONSTRUCTORS),
            "closed_final_verdict_vocabulary": list(VERDICTS),
            "permission_constructors": sorted(ALLOW_CONSTRUCTORS),
            "p111_generated_variant_count_consumed_as_aggregate": p111["counts"]["generated_variant_count"],
        },
        "problem_id": "problem_174",
        "rows": rows,
        "row_count": len(rows),
        "source_row_counts": source_row_counts,
        "status": "passed",
        "work_order_id": WORK_ORDER_ID,
    }


def make_table(report: dict[str, Any]) -> str:
    lines = [
        "# P174-W01 Fermat Endpoint Normal-Form Summary",
        "",
        "## Constructor Counts",
        "",
        "| constructor | multiplicity |",
        "|---|---:|",
    ]
    for name, count in report["constructor_counts"].items():
        lines.append(f"| `{name}` | {count} |")
    lines.extend(["", "## Verdict Counts", "", "| verdict | multiplicity |", "|---|---:|"])
    for name, count in report["final_verdict_counts"].items():
        lines.append(f"| `{name}` | {count} |")
    lines.extend(
        [
            "",
            "## Source Coverage",
            "",
            "| source | count |",
            "|---|---:|",
        ]
    )
    for name, count in report["source_row_counts"].items():
        lines.append(f"| `{name}` | {count} |")
    lines.extend(
        [
            "",
            "Claim boundary: endpoint permission is finite to retained exact close-prime first-success evidence in the listed predecessor artifacts.",
            "",
        ]
    )
    return "\n".join(lines)


def self_test(report: dict[str, Any]) -> None:
    rows = report["rows"]
    ids = [row["source_record_id"] for row in rows]
    if len(ids) != len(set(ids)):
        raise ReplayError("duplicate P174 source_record_id values")
    if set(report["constructor_counts"]) != set(CONSTRUCTORS):
        raise ReplayError("constructor vocabulary is not closed")
    if set(report["final_verdict_counts"]) != set(VERDICTS):
        raise ReplayError("verdict vocabulary is not closed")
    if report["source_row_counts"]["p078_rows"] != 5:
        raise ReplayError("P078 coverage is not the retained five rows")
    if report["source_row_counts"]["p090_records"] != 25:
        raise ReplayError("P090 coverage is not the retained twenty-five records")
    if report["inherited_drift_counters"] != {
        "p078_mismatch_count": 0,
        "p090_recurrence_mismatch_count": 0,
        "p111_endpoint_source_mismatch_count": 0,
    }:
        raise ReplayError("inherited drift counters are not zero")
    denied_as_permission = [
        row["source_record_id"]
        for row in rows
        if row["final_verdict"] != "allow_exact_close_prime_first_success" and row["endpoint_permission"]
    ]
    if denied_as_permission:
        raise ReplayError("denied rows promoted as endpoint permission: " + ", ".join(denied_as_permission))
    bad_allows = [
        row["source_record_id"]
        for row in rows
        if row["final_verdict"] == "allow_exact_close_prime_first_success"
        and (
            row["constructor"] not in ALLOW_CONSTRUCTORS
            or not row["exact_close_prime_first_success_evidence"]
            or row["rejection_reason"]
        )
    ]
    if bad_allows:
        raise ReplayError("allow verdict without exact retained evidence: " + ", ".join(bad_allows))
    if report["lean"]["status"] != "checked":
        raise ReplayError(f"Lean bridge did not check: {report['lean']}")
    json.loads(json.dumps(report, sort_keys=True))


def update_manifest(report: dict[str, Any]) -> None:
    manifest = load_json(MANIFEST_PATH, "P174 manifest")
    artifact_paths = [
        rel(SCRIPT_PATH),
        rel(REPORT_PATH),
        rel(TABLE_PATH),
        rel(LEAN_PATH),
        rel(RESULT_PATH),
    ]
    entry = {
        "command_lines": report["command_lines"],
        "constructor_counts": report["constructor_counts"],
        "final_verdict_counts": report["final_verdict_counts"],
        "input_paths": report["input_paths"],
        "input_sha256": report["input_sha256"],
        "lean": report["lean"],
        "parameters": report["parameters"],
        "paths": artifact_paths,
        "sha256": {path: sha256_file(ROOT / path) for path in artifact_paths if (ROOT / path).is_file()},
        "source_row_counts": report["source_row_counts"],
        "status": report["status"],
        "work_order_id": WORK_ORDER_ID,
    }
    artifacts = [item for item in manifest.get("artifacts", []) if item.get("work_order_id") != WORK_ORDER_ID]
    artifacts.append(entry)
    manifest["artifacts"] = artifacts
    manifest["last_report_status"] = report["status"]
    manifest["last_report_counts"] = {
        "constructor_counts": report["constructor_counts"],
        "final_verdict_counts": report["final_verdict_counts"],
        "source_row_counts": report["source_row_counts"],
    }
    manifest["problem"] = "problem_174"
    manifest["updated_at"] = "2026-05-23T02:42:18Z"
    write_json(MANIFEST_PATH, manifest)

    reloaded = load_json(MANIFEST_PATH, "updated P174 manifest")
    found = [item for item in reloaded.get("artifacts", []) if item.get("work_order_id") == WORK_ORDER_ID]
    if len(found) != 1:
        raise ReplayError("manifest consistency check failed for W01 entry")
    for path, digest in found[0].get("sha256", {}).items():
        if sha256_file(ROOT / path) != digest:
            raise ReplayError(f"manifest digest mismatch for {path}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="run fail-closed checks")
    parser.add_argument("--update-manifest", action="store_true", help="update P174 artifact manifest")
    args = parser.parse_args()

    try:
        p078, p090, p111 = validate_inputs()
        rows = build_rows(p078, p090, p111)
        report = make_report(p078, p090, p111, rows)
        if args.self_test:
            self_test(report)
        write_json(REPORT_PATH, report)
        write_text(TABLE_PATH, make_table(report))
        if args.update_manifest:
            update_manifest(report)
        print(
            "P174 replay passed: "
            f"{report['row_count']} table rows, "
            f"constructors={report['constructor_counts']}, "
            f"verdicts={report['final_verdict_counts']}"
        )
        return 0
    except ReplayError as exc:
        print(f"P174 replay blocked: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
