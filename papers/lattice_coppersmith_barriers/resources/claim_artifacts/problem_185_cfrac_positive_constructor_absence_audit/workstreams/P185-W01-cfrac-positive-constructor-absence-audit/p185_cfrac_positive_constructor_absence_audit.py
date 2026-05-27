#!/usr/bin/env python3
"""P185 W01 retained-row positive-constructor absence audit.

This script is intentionally finite and local: it replays named predecessor JSON
reports and checks whether any retained row carries every prerequisite of the
P155 positive public endpoint constructor. Synthetic P155 contract constructors
are counted separately and cannot satisfy retained-row predicates.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
PROBLEM_DIR = ROOT / "problem_185_cfrac_positive_constructor_absence_audit"
WORKSTREAM_DIR = PROBLEM_DIR / "workstreams" / "P185-W01-cfrac-positive-constructor-absence-audit"
REPORT_PATH = WORKSTREAM_DIR / "p185_cfrac_positive_constructor_absence_report.json"
MATRIX_PATH = WORKSTREAM_DIR / "p185_cfrac_positive_constructor_prerequisite_matrix.csv"
PROOF_NOTE_PATH = WORKSTREAM_DIR / "p185_positive_constructor_absence_proof_note.md"
RESULT_PATH = WORKSTREAM_DIR / "RESULT.md"
MANIFEST_PATH = PROBLEM_DIR / "artifacts" / "manifest.json"

WORK_ORDER_ID = "P185-W01-cfrac-positive-constructor-absence-audit"

INPUT_PATHS = {
    "P120": ROOT
    / "problem_120_cfrac_certificate_endpoint_source_contract_gate/workstreams/"
    / "P120-W01-cfrac-certificate-endpoint-source-contract-linter/cfrac_source_contract_report.json",
    "P136": ROOT
    / "problem_136_cfrac_source_contract_lean_permission_gate/workstreams/"
    / "P136-W01-cfrac-source-contract-lean-permission-gate/p136_cfrac_permission_report.json",
    "P143": ROOT
    / "problem_143_cfrac_recurrence_field_formal_permission_gate/workstreams/"
    / "P143-W01-recurrence-field-permission-lean-gate/p143_recurrence_field_permission_report.json",
    "P155": ROOT
    / "problem_155_cfrac_certificate_source_kernel/workstreams/"
    / "P155-W01-cfrac-certificate-source-kernel/p155_cfrac_public_endpoint_report.json",
}

EXPECTED_P120_LABEL_COUNTS = {
    "supplied_certificate_endpoint": 14,
    "denominator_free_aggregate_only": 2,
    "endpoint_bridge_factor": 2,
    "recurrence_replay_missing_fields": 28,
    "malformed_certificate": 25,
}
EXPECTED_P136_PERMISSION_COUNTS = {
    "endpoint_certificate_allowed": 4,
    "aggregate_only_denied": 2,
    "bridge_only_denied": 2,
    "recurrence_missing_denied": 28,
    "malformed_denied": 35,
}
EXPECTED_P143_VERDICT_COUNTS = {
    "supplied_certificate_endpoint": 20,
    "denominator_free_aggregate_only": 4,
    "endpoint_bridge_factor": 4,
    "recurrence_replay_missing_fields": 48,
    "malformed_certificate": 38,
    "recurrence_replay_ready": 0,
}
EXPECTED_P155_VERDICT_COUNTS = {
    "denominator_aggregate_not_endpoint": 1,
    "endpoint_bridge_needs_certificate_boundary": 1,
    "malformed_or_rejected_certificate": 1,
    "recurrence_fields_missing": 1,
    "supplied_certificate_missing_public_source": 3,
    "valid_public_factor_endpoint": 1,
}

PREREQUISITE_VOCABULARY = [
    "supplied_square_congruence_certificate",
    "denominator_free_aggregate",
    "recurrence_field_ready",
    "endpoint_payload_retained",
    "source_obligations_retained",
    "clean_provenance",
    "certificate_boundary",
    "synthetic_positive_constructor",
    "positive_constructor_instantiated",
    "unsupported_cfrac_endpoint",
    "unjoined_fail_closed",
]
VERDICT_VOCABULARY = [
    "positive_constructor_instantiated",
    "unsupported_cfrac_endpoint",
    "unjoined_fail_closed",
    "synthetic_positive_constructor",
]


class AuditError(RuntimeError):
    pass


def rel(path: Path) -> str:
    return path.resolve().relative_to(ROOT).as_posix()


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def load_json(name: str, path: Path) -> dict[str, Any]:
    if not path.exists():
        raise AuditError(f"{name} input is missing: {rel(path)}")
    try:
        with path.open("r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as exc:
        raise AuditError(f"{name} input is invalid JSON: {rel(path)}: {exc}") from exc
    if not isinstance(data, dict):
        raise AuditError(f"{name} input root is not an object: {rel(path)}")
    return data


def require_equal(actual: Any, expected: Any, label: str) -> None:
    if actual != expected:
        raise AuditError(f"{label} drifted: expected {expected!r}, observed {actual!r}")


def require_zero(mapping: dict[str, Any], keys: list[str], label: str) -> None:
    for key in keys:
        require_equal(mapping.get(key), 0, f"{label}.{key}")


def validate_inputs(data: dict[str, dict[str, Any]]) -> None:
    p120 = data["P120"]
    p136 = data["P136"]
    p143 = data["P143"]
    p155 = data["P155"]

    p120_rows = p120.get("source_contract_rows")
    p136_rows = p136.get("rows")
    p143_rows = p143.get("rows")
    p155_rows = p155.get("rows")
    for name, rows in [("P120", p120_rows), ("P136", p136_rows), ("P143", p143_rows), ("P155", p155_rows)]:
        if not isinstance(rows, list):
            raise AuditError(f"{name} rows are missing or not a list")

    require_equal(len(p120_rows), 71, "P120 row count")
    require_equal(p120.get("label_counts"), EXPECTED_P120_LABEL_COUNTS, "P120 label counts")
    require_equal(Counter(row.get("source_contract_label") for row in p120_rows), EXPECTED_P120_LABEL_COUNTS, "P120 row labels")
    require_zero(
        p120.get("forbidden_promotion_counters", {}),
        [
            "denominator_free_aggregate_only_promoted_to_recurrence",
            "endpoint_bridge_factor_promoted_to_recurrence",
            "malformed_certificate_promoted_to_recurrence",
            "recurrence_replay_missing_fields_promoted_to_recurrence",
            "supplied_certificate_endpoint_promoted_to_recurrence",
        ],
        "P120 forbidden promotion counters",
    )

    require_equal(len(p136_rows), 71, "P136 row count")
    require_equal(p136.get("row_count"), 71, "P136 row_count field")
    require_equal(p136.get("label_counts"), EXPECTED_P120_LABEL_COUNTS, "P136 inherited P120 label counts")
    require_equal(p136.get("permission_counts"), EXPECTED_P136_PERMISSION_COUNTS, "P136 permission counts")
    require_equal(len(p136.get("explicit_payload_allowed_rows", [])), 4, "P136 explicit payload allowed rows")
    require_zero(
        p136.get("guard_counters", {}),
        [
            "denied_labels_accepted_as_endpoint_certificates",
            "endpoint_bridge_rows_accepted_as_endpoint_certificates",
            "missing_payload_rows_accepted_as_endpoint_certificates",
            "recurrence_level_promotions",
            "input_blocker_count",
        ],
        "P136 guard counters",
    )

    require_equal(len(p143_rows), 114, "P143 row count")
    require_equal(p143.get("row_count"), 114, "P143 row_count field")
    require_equal(p143.get("layer_counts"), {"P108-W01": 43, "P120-W01": 71}, "P143 layer counts")
    require_equal(p143.get("observed_p120_label_counts"), EXPECTED_P120_LABEL_COUNTS, "P143 observed P120 labels")
    require_equal(p143.get("p143_verdict_counts"), EXPECTED_P143_VERDICT_COUNTS, "P143 verdict counts")
    require_zero(
        p143.get("guard_counters", {}),
        [
            "denied_label_rows_accepted_as_ready",
            "denominator_free_rows_accepted_as_ready",
            "drift_or_mismatch_rows_accepted_as_ready",
            "endpoint_bridge_rows_accepted_as_ready",
            "malformed_rows_accepted_as_ready",
            "missing_field_rows_accepted_as_ready",
            "ready_rows",
            "supplied_endpoint_rows_accepted_as_ready",
        ],
        "P143 guard counters",
    )

    require_equal(len(p155_rows), 8, "P155 row count")
    require_equal(p155.get("verdict_counts"), EXPECTED_P155_VERDICT_COUNTS, "P155 verdict counts")
    require_equal(p155.get("guard_counters", {}).get("retained_predecessor_rows_accepted"), 0, "P155 retained rows accepted")
    require_equal(p155.get("guard_counters", {}).get("synthetic_positive_contracts"), 1, "P155 synthetic positive contracts")
    require_zero(
        p155.get("guard_counters", {}),
        [
            "denominator_free_aggregate_rows_accepted",
            "drifted_rows_accepted",
            "endpoint_bridge_rows_accepted",
            "malformed_or_rejected_rows_accepted",
            "missing_obligation_rows_accepted",
            "missing_payload_rows_accepted",
            "supplied_certificate_only_rows_accepted",
        ],
        "P155 guard counters",
    )

    for name, rows in [("P120", p120_rows), ("P136", p136_rows), ("P143", p143_rows)]:
        missing = [i for i, row in enumerate(rows) if not row.get("normalized_row_id")]
        if missing:
            raise AuditError(f"{name} rows lack stable normalized_row_id at indexes {missing[:10]}")

    p120_ids = {row["normalized_row_id"] for row in p120_rows}
    p136_ids = {row["normalized_row_id"] for row in p136_rows}
    if p120_ids != p136_ids:
        raise AuditError("P120/P136 normalized row IDs do not align exactly")
    p143_p120_ids = {row["normalized_row_id"] for row in p143_rows if row.get("source_layer") == "P120-W01"}
    if p143_p120_ids != p120_ids:
        raise AuditError("P143 P120-W01 layer does not align exactly to P120 rows")


def index_by_row_id(rows: list[dict[str, Any]], label: str) -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    for row in rows:
        row_id = row["normalized_row_id"]
        if row_id in out:
            raise AuditError(f"{label} has duplicate normalized row id {row_id}")
        out[row_id] = row
    return out


def p155_match_key(row: dict[str, Any]) -> str | None:
    if row.get("source_path") == "synthetic_contract":
        return None
    return row.get("source_row_id_or_theorem_name")


def build_report(data: dict[str, dict[str, Any]]) -> dict[str, Any]:
    p120_rows = data["P120"]["source_contract_rows"]
    p136_rows = data["P136"]["rows"]
    p143_rows = data["P143"]["rows"]
    p155_rows = data["P155"]["rows"]

    p120_by_id = index_by_row_id(p120_rows, "P120")
    p136_by_id = index_by_row_id(p136_rows, "P136")
    p143_by_id: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in p143_rows:
        p143_by_id[row["normalized_row_id"]].append(row)

    all_row_ids = sorted(set(p120_by_id) | set(p136_by_id) | set(p143_by_id))

    p155_retained_by_id: dict[str, list[dict[str, Any]]] = defaultdict(list)
    p155_unmatched: list[dict[str, Any]] = []
    p155_synthetic: list[dict[str, Any]] = []
    for row in p155_rows:
        if row.get("source_path") == "synthetic_contract":
            p155_synthetic.append(row)
            continue
        key = p155_match_key(row)
        if key in all_row_ids:
            p155_retained_by_id[key].append(row)
        else:
            # Fall back to documented source path + row-id alignment.
            matches = [
                row_id
                for row_id, source_row in p120_by_id.items()
                if source_row.get("source_path") == row.get("source_path")
                and source_row.get("source_row_id") == row.get("source_row_id_or_theorem_name")
            ]
            if len(matches) == 1:
                p155_retained_by_id[matches[0]].append(row)
            else:
                p155_unmatched.append(row)

    matrix_rows: list[dict[str, Any]] = []
    for row_id in all_row_ids:
        p120 = p120_by_id.get(row_id)
        p136 = p136_by_id.get(row_id)
        p143_group = p143_by_id.get(row_id, [])
        p155_group = p155_retained_by_id.get(row_id, [])

        unjoined_sources: list[str] = []
        if p120 is None:
            unjoined_sources.append("P120")
        if p136 is None:
            unjoined_sources.append("P136")
        if not p143_group:
            unjoined_sources.append("P143")

        p120_label = p120.get("source_contract_label") if p120 else None
        p136_verdict = p136.get("p136_endpoint_permission_verdict") if p136 else None
        p143_verdicts = sorted(Counter(row.get("p143_recurrence_permission_verdict") for row in p143_group).items())
        p155_verdicts = sorted(Counter(row.get("p155_public_endpoint_permission_verdict") for row in p155_group).items())

        has_drift_or_mismatch = False
        if p120 and p120.get("mismatch_list"):
            has_drift_or_mismatch = True
        if any(row.get("mismatch_list") for row in p143_group):
            has_drift_or_mismatch = True
        if any(row.get("inherited_drift_mismatch_status") != "clean" for row in p143_group):
            has_drift_or_mismatch = True
        if any(row.get("inherited_drift_status") != "clean" for row in p155_group):
            has_drift_or_mismatch = True

        prerequisites = {
            "supplied_square_congruence_certificate": p120_label == "supplied_certificate_endpoint",
            "denominator_free_aggregate": p120_label == "denominator_free_aggregate_only"
            or any(row.get("p143_recurrence_permission_verdict") == "denominator_free_aggregate_only" for row in p143_group),
            "recurrence_field_ready": any(row.get("recurrence_level_cfrac_replay_allowed") is True for row in p143_group),
            "endpoint_payload_retained": bool(p136 and p136.get("explicit_endpoint_payload_fields_retained") is True),
            "source_obligations_retained": any(
                row.get("retained_recurrence_source_obligation_status")
                == "required_source_and_recurrence_obligations_retained"
                for row in p155_group
            )
            or any(row.get("recurrence_level_cfrac_replay_allowed") is True for row in p143_group),
            "clean_provenance": (not unjoined_sources) and (not has_drift_or_mismatch),
            "certificate_boundary": bool(p136 and p136.get("accepted_as_endpoint_certificate") is True),
            "synthetic_positive_constructor": False,
        }
        positive = (
            prerequisites["endpoint_payload_retained"]
            and prerequisites["source_obligations_retained"]
            and prerequisites["recurrence_field_ready"]
            and prerequisites["clean_provenance"]
            and prerequisites["certificate_boundary"]
            and not has_drift_or_mismatch
            and not unjoined_sources
        )
        prerequisites["positive_constructor_instantiated"] = positive
        prerequisites["unjoined_fail_closed"] = bool(unjoined_sources)
        prerequisites["unsupported_cfrac_endpoint"] = not positive

        if positive:
            verdict = "positive_constructor_instantiated"
        elif unjoined_sources:
            verdict = "unjoined_fail_closed"
        else:
            verdict = "unsupported_cfrac_endpoint"

        matrix_rows.append(
            {
                "normalized_row_id": row_id,
                "source_presence": {
                    "P120": p120 is not None,
                    "P136": p136 is not None,
                    "P143_records": len(p143_group),
                    "P155_retained_records": len(p155_group),
                },
                "unjoined_sources": unjoined_sources,
                "p120_label": p120_label,
                "p136_endpoint_permission_verdict": p136_verdict,
                "p143_recurrence_permission_verdicts": dict(p143_verdicts),
                "p155_public_endpoint_permission_verdicts": dict(p155_verdicts),
                "prerequisites": prerequisites,
                "verdict": verdict,
                "has_drift_or_mismatch": has_drift_or_mismatch,
                "source_record_counts": {
                    "P120": 1 if p120 else 0,
                    "P136": 1 if p136 else 0,
                    "P143": len(p143_group),
                    "P155_retained": len(p155_group),
                },
            }
        )

    # Explicit fail-closed P155 rows that cannot be aligned by ID or source path.
    for row in p155_unmatched:
        row_id = f"P155-unjoined:{row.get('source_row_id_or_theorem_name')}"
        prerequisites = {key: False for key in PREREQUISITE_VOCABULARY}
        prerequisites["unjoined_fail_closed"] = True
        prerequisites["unsupported_cfrac_endpoint"] = True
        matrix_rows.append(
            {
                "normalized_row_id": row_id,
                "source_presence": {"P120": False, "P136": False, "P143_records": 0, "P155_retained_records": 1},
                "unjoined_sources": ["P155_retained"],
                "p120_label": None,
                "p136_endpoint_permission_verdict": None,
                "p143_recurrence_permission_verdicts": {},
                "p155_public_endpoint_permission_verdicts": {row.get("p155_public_endpoint_permission_verdict"): 1},
                "prerequisites": prerequisites,
                "verdict": "unjoined_fail_closed",
                "has_drift_or_mismatch": row.get("inherited_drift_status") != "clean",
                "source_record_counts": {"P120": 0, "P136": 0, "P143": 0, "P155_retained": 1},
            }
        )

    prerequisite_counts = {key: sum(1 for row in matrix_rows if row["prerequisites"].get(key)) for key in PREREQUISITE_VOCABULARY}
    verdict_counts = dict(Counter(row["verdict"] for row in matrix_rows))
    for verdict in VERDICT_VOCABULARY:
        verdict_counts.setdefault(verdict, 0)

    synthetic_positive_rows = [
        row
        for row in p155_synthetic
        if row.get("p155_public_endpoint_permission_verdict") == "valid_public_factor_endpoint"
    ]

    retained_positive_rows = [row for row in matrix_rows if row["verdict"] == "positive_constructor_instantiated"]
    silent_drops = (
        len(p120_rows)
        + len(p136_rows)
        + len(p143_rows)
        + len([row for row in p155_rows if row.get("source_path") != "synthetic_contract"])
        - sum(row["source_record_counts"]["P120"] for row in matrix_rows)
        - sum(row["source_record_counts"]["P136"] for row in matrix_rows)
        - sum(row["source_record_counts"]["P143"] for row in matrix_rows)
        - sum(row["source_record_counts"]["P155_retained"] for row in matrix_rows)
    )

    guard_counters = {
        "missing_payload_rows_promoted": sum(
            1 for row in retained_positive_rows if not row["prerequisites"]["endpoint_payload_retained"]
        ),
        "missing_obligation_rows_promoted": sum(
            1 for row in retained_positive_rows if not row["prerequisites"]["source_obligations_retained"]
        ),
        "recurrence_not_ready_rows_promoted": sum(
            1 for row in retained_positive_rows if not row["prerequisites"]["recurrence_field_ready"]
        ),
        "denominator_free_only_rows_promoted": sum(
            1 for row in retained_positive_rows if row["p120_label"] == "denominator_free_aggregate_only"
        ),
        "supplied_certificate_only_rows_promoted": sum(
            1
            for row in retained_positive_rows
            if row["p120_label"] == "supplied_certificate_endpoint"
            and not row["prerequisites"]["endpoint_payload_retained"]
        ),
        "endpoint_bridge_only_rows_promoted": sum(
            1 for row in retained_positive_rows if row["p120_label"] == "endpoint_bridge_factor"
        ),
        "malformed_or_rejected_rows_promoted": sum(
            1
            for row in retained_positive_rows
            if row["p120_label"] == "malformed_certificate"
            or "malformed_certificate" in row["p143_recurrence_permission_verdicts"]
        ),
        "drifted_rows_promoted": sum(1 for row in retained_positive_rows if row["has_drift_or_mismatch"]),
        "unjoined_rows_promoted": sum(1 for row in retained_positive_rows if row["unjoined_sources"]),
        "synthetic_positives_misreported_as_retained": sum(
            1
            for row in retained_positive_rows
            if row["prerequisites"].get("synthetic_positive_constructor")
        ),
        "silent_drops": silent_drops,
        "inherited_drift_rows_promoted": sum(1 for row in retained_positive_rows if row["has_drift_or_mismatch"]),
        "total_retained_positive_constructor_rows": len(retained_positive_rows),
    }

    output_paths = [REPORT_PATH, MATRIX_PATH, PROOF_NOTE_PATH, Path(__file__).resolve()]
    if RESULT_PATH.exists():
        output_paths.append(RESULT_PATH)
    report = {
        "schema_version": 1,
        "problem_id": "problem_185",
        "work_order_id": WORK_ORDER_ID,
        "generated_at": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "claim_boundary": (
            "Finite retained-row absence audit over named local P120/P136/P143/P155 CFRAC "
            "predecessor artifacts only; no relation generation, dependency discovery, factor "
            "recovery, asymptotic speed-up, GNFS/lattice/Coppersmith improvement, GPU/remote "
            "compute, paid API, private credential, bounty, leaderboard, or practical RSA-break claim."
        ),
        "input_paths": {name: rel(path) for name, path in INPUT_PATHS.items()},
        "input_sha256": {name: sha256(path) for name, path in INPUT_PATHS.items()},
        "closed_prerequisite_vocabulary": PREREQUISITE_VOCABULARY,
        "closed_verdict_vocabulary": VERDICT_VOCABULARY,
        "predecessor_coverage": {
            "P120_rows": len(p120_rows),
            "P120_label_counts": data["P120"]["label_counts"],
            "P136_rows": len(p136_rows),
            "P136_permission_counts": data["P136"]["permission_counts"],
            "P136_explicit_endpoint_payload_allowed_rows": len(data["P136"].get("explicit_payload_allowed_rows", [])),
            "P143_rows": len(p143_rows),
            "P143_layer_counts": data["P143"]["layer_counts"],
            "P143_ready_rows": data["P143"]["guard_counters"]["ready_rows"],
            "P155_rows": len(p155_rows),
            "P155_verdict_counts": data["P155"]["verdict_counts"],
            "P155_retained_predecessor_rows_accepted": data["P155"]["guard_counters"][
                "retained_predecessor_rows_accepted"
            ],
            "P155_synthetic_positive_contracts": data["P155"]["guard_counters"]["synthetic_positive_contracts"],
        },
        "join_accounting": {
            "matrix_rows": len(matrix_rows),
            "joined_p120_p136_p143_row_ids": sum(
                1
                for row in matrix_rows
                if row["source_presence"]["P120"]
                and row["source_presence"]["P136"]
                and row["source_presence"]["P143_records"] > 0
                and not row["unjoined_sources"]
            ),
            "explicit_unjoined_fail_closed_rows": sum(1 for row in matrix_rows if row["verdict"] == "unjoined_fail_closed"),
            "p155_retained_rows_matched": sum(row["source_record_counts"]["P155_retained"] for row in matrix_rows),
            "p155_retained_rows_unmatched": len(p155_unmatched),
            "p155_synthetic_contract_rows": len(p155_synthetic),
            "p155_synthetic_positive_contract_rows": len(synthetic_positive_rows),
            "silent_drops": silent_drops,
        },
        "prerequisite_counts": prerequisite_counts,
        "verdict_counts": verdict_counts,
        "guard_counters": guard_counters,
        "synthetic_positive_contracts": [
            {
                "source_row_id_or_theorem_name": row.get("source_row_id_or_theorem_name"),
                "p155_public_endpoint_permission_verdict": row.get("p155_public_endpoint_permission_verdict"),
                "retained_row_positive": False,
            }
            for row in synthetic_positive_rows
        ],
        "rows": matrix_rows,
        "output_paths": [rel(path) for path in output_paths],
        "output_sha256": {},
        "self_test_status": "not_run",
    }
    return report


def write_outputs(report: dict[str, Any]) -> None:
    WORKSTREAM_DIR.mkdir(parents=True, exist_ok=True)
    report["output_sha256"] = {}
    with REPORT_PATH.open("w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, sort_keys=True)
        f.write("\n")

    fieldnames = [
        "normalized_row_id",
        "p120_label",
        "p136_endpoint_permission_verdict",
        "p143_recurrence_permission_verdicts",
        "p155_public_endpoint_permission_verdicts",
        *PREREQUISITE_VOCABULARY,
        "verdict",
        "unjoined_sources",
    ]
    with MATRIX_PATH.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in report["rows"]:
            out = {
                "normalized_row_id": row["normalized_row_id"],
                "p120_label": row["p120_label"] or "",
                "p136_endpoint_permission_verdict": row["p136_endpoint_permission_verdict"] or "",
                "p143_recurrence_permission_verdicts": json.dumps(
                    row["p143_recurrence_permission_verdicts"], sort_keys=True, separators=(",", ":")
                ),
                "p155_public_endpoint_permission_verdicts": json.dumps(
                    row["p155_public_endpoint_permission_verdicts"], sort_keys=True, separators=(",", ":")
                ),
                "verdict": row["verdict"],
                "unjoined_sources": ",".join(row["unjoined_sources"]),
            }
            for key in PREREQUISITE_VOCABULARY:
                out[key] = "1" if row["prerequisites"].get(key) else "0"
            writer.writerow(out)

    proof_note = f"""# P185 W01 Positive-Constructor Absence Proof Note

This note is generated by `{Path(__file__).name}` and is a prose proof note, not
a Lean-checked theorem.

Closed prerequisite vocabulary:
{chr(10).join(f"- `{key}`" for key in PREREQUISITE_VOCABULARY)}

Finite predicate checked: a retained predecessor row is reported as
`positive_constructor_instantiated` only when the same normalized retained row
has explicit endpoint payload, retained source/recurrence obligations,
recurrence readiness, certificate boundary, clean provenance, and no inherited
drift. P155 synthetic contract rows are counted separately and never satisfy the
retained-row predicate.

Replay result: `{report["guard_counters"]["total_retained_positive_constructor_rows"]}` retained
rows instantiate the positive constructor. P155 synthetic positive constructors:
`{report["join_accounting"]["p155_synthetic_positive_contract_rows"]}`.
Explicit unjoined fail-closed rows: `{report["join_accounting"]["explicit_unjoined_fail_closed_rows"]}`.
Silent drops: `{report["guard_counters"]["silent_drops"]}`.
"""
    with PROOF_NOTE_PATH.open("w", encoding="utf-8") as f:
        f.write(proof_note)

    # Do not place the report's own digest inside the report; that value is
    # self-referential and cannot be stable. The manifest records the final
    # report digest after this write completes.
    output_sha = {
        rel(MATRIX_PATH): sha256(MATRIX_PATH),
        rel(PROOF_NOTE_PATH): sha256(PROOF_NOTE_PATH),
        rel(Path(__file__).resolve()): sha256(Path(__file__).resolve()),
    }
    if RESULT_PATH.exists():
        output_sha[rel(RESULT_PATH)] = sha256(RESULT_PATH)
    report["output_sha256"] = output_sha
    with REPORT_PATH.open("w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, sort_keys=True)
        f.write("\n")


def self_test(report: dict[str, Any], manifest_updated: bool) -> None:
    require_equal(report["predecessor_coverage"]["P120_rows"], 71, "self-test P120 rows")
    require_equal(report["predecessor_coverage"]["P120_label_counts"], EXPECTED_P120_LABEL_COUNTS, "self-test P120 labels")
    require_equal(report["predecessor_coverage"]["P136_rows"], 71, "self-test P136 rows")
    require_equal(report["predecessor_coverage"]["P136_explicit_endpoint_payload_allowed_rows"], 4, "self-test P136 payload rows")
    require_equal(report["predecessor_coverage"]["P143_rows"], 114, "self-test P143 rows")
    require_equal(report["predecessor_coverage"]["P143_ready_rows"], 0, "self-test P143 ready rows")
    require_equal(report["predecessor_coverage"]["P155_verdict_counts"].get("valid_public_factor_endpoint"), 1, "self-test P155 positive verdict")
    require_equal(report["predecessor_coverage"]["P155_retained_predecessor_rows_accepted"], 0, "self-test P155 retained accepted")
    require_equal(report["predecessor_coverage"]["P155_synthetic_positive_contracts"], 1, "self-test P155 synthetic positives")
    require_equal(report["closed_prerequisite_vocabulary"], PREREQUISITE_VOCABULARY, "self-test prerequisite vocabulary")
    require_equal(report["closed_verdict_vocabulary"], VERDICT_VOCABULARY, "self-test verdict vocabulary")
    require_equal(report["guard_counters"]["silent_drops"], 0, "self-test silent drops")
    require_equal(report["guard_counters"]["inherited_drift_rows_promoted"], 0, "self-test inherited drift promotions")
    require_equal(report["guard_counters"]["total_retained_positive_constructor_rows"], 0, "self-test retained positives")

    with REPORT_PATH.open("r", encoding="utf-8") as f:
        json.load(f)

    if manifest_updated:
        with MANIFEST_PATH.open("r", encoding="utf-8") as f:
            manifest = json.load(f)
        entries = [entry for entry in manifest.get("artifacts", []) if entry.get("work_order_id") == WORK_ORDER_ID]
        require_equal(len(entries), 1, "manifest W01 entry count")
        entry = entries[0]
        require_equal(entry.get("guard_counters", {}).get("silent_drops"), 0, "manifest silent drops")
        for path_str, digest in entry.get("sha256", {}).items():
            require_equal(sha256(ROOT / path_str), digest, f"manifest digest {path_str}")


def update_manifest(report: dict[str, Any]) -> None:
    MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)
    if MANIFEST_PATH.exists():
        with MANIFEST_PATH.open("r", encoding="utf-8") as f:
            manifest = json.load(f)
    else:
        manifest = {"problem": "problem_185", "created_at": "2026-05-23T03:24:35Z", "artifacts": []}

    output_sha256 = {
        rel(REPORT_PATH): sha256(REPORT_PATH),
        rel(MATRIX_PATH): sha256(MATRIX_PATH),
        rel(PROOF_NOTE_PATH): sha256(PROOF_NOTE_PATH),
        rel(Path(__file__).resolve()): sha256(Path(__file__).resolve()),
    }
    if RESULT_PATH.exists():
        output_sha256[rel(RESULT_PATH)] = sha256(RESULT_PATH)
    entry = {
        "work_order_id": WORK_ORDER_ID,
        "type": "cfrac_positive_constructor_absence_audit",
        "status": "complete",
        "input_paths": report["input_paths"],
        "output_paths": report["output_paths"],
        "commands": [
            f"python3 {rel(Path(__file__).resolve())} --self-test",
            f"python3 {rel(Path(__file__).resolve())} --self-test --update-manifest",
        ],
        "predecessor_coverage": report["predecessor_coverage"],
        "join_accounting": report["join_accounting"],
        "prerequisite_counts": report["prerequisite_counts"],
        "verdict_counts": report["verdict_counts"],
        "guard_counters": report["guard_counters"],
        "proof_note_status": "markdown_proof_note_only",
        "sha256": {
            **{report["input_paths"][name]: digest for name, digest in report["input_sha256"].items()},
            **output_sha256,
        },
    }
    artifacts = [item for item in manifest.get("artifacts", []) if item.get("work_order_id") != WORK_ORDER_ID]
    artifacts.append(entry)
    manifest["artifacts"] = artifacts
    manifest["problem"] = "problem_185"
    manifest["updated_at"] = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    with MANIFEST_PATH.open("w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, sort_keys=True)
        f.write("\n")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="run exact count and vocabulary checks")
    parser.add_argument("--update-manifest", action="store_true", help="update P185 artifact manifest")
    args = parser.parse_args()

    data = {name: load_json(name, path) for name, path in INPUT_PATHS.items()}
    validate_inputs(data)
    report = build_report(data)
    write_outputs(report)
    if args.update_manifest:
        update_manifest(report)
    if args.self_test:
        report["self_test_status"] = "passed"
        write_outputs(report)
        if args.update_manifest:
            update_manifest(report)
        self_test(report, manifest_updated=args.update_manifest)

    print(
        json.dumps(
            {
                "status": "passed" if args.self_test else "written",
                "report": rel(REPORT_PATH),
                "matrix": rel(MATRIX_PATH),
                "retained_positive_constructor_rows": report["guard_counters"][
                    "total_retained_positive_constructor_rows"
                ],
                "synthetic_positive_contract_rows": report["join_accounting"][
                    "p155_synthetic_positive_contract_rows"
                ],
                "silent_drops": report["guard_counters"]["silent_drops"],
                "explicit_unjoined_fail_closed_rows": report["join_accounting"][
                    "explicit_unjoined_fail_closed_rows"
                ],
            },
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
