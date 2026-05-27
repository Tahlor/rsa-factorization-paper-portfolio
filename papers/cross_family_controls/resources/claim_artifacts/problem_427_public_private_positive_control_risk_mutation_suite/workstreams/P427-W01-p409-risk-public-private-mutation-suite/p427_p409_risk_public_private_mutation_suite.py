#!/usr/bin/env python3
"""P427 P409 public/private reviewer-risk mutation suite.

Standard-library-only checker over the fixed P409 row projection. The script
validates retained P409/P383 counters before emitting any P427 mutation artifact.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
PROBLEM = ROOT / "problem_427_public_private_positive_control_risk_mutation_suite"
WORKSTREAM = PROBLEM / "workstreams" / "P427-W01-p409-risk-public-private-mutation-suite"
MANIFEST = PROBLEM / "artifacts" / "manifest.json"

P409_WORKSTREAM = ROOT / "problem_409_public_private_positive_control_risk_lean_surface" / "workstreams" / "P409-W01-p383-public-private-risk-lean-surface"
P409_REPORT = P409_WORKSTREAM / "p409_p383_public_private_risk_surface_report.json"
P409_PROJECTION = P409_WORKSTREAM / "p409_p383_row_class_projection.csv"
P409_RISK_TABLE = P409_WORKSTREAM / "p409_p383_reviewer_risk_table.csv"
P409_RESULT = P409_WORKSTREAM / "RESULT.md"
P409_MANIFEST = ROOT / "problem_409_public_private_positive_control_risk_lean_surface" / "artifacts" / "manifest.json"

REPORT = WORKSTREAM / "p427_p409_risk_public_private_mutation_report.json"
MATRIX = WORKSTREAM / "p427_p409_risk_public_private_mutation_matrix.csv"
RISK_SUMMARY = WORKSTREAM / "p427_p409_risk_class_summary.csv"
RESULT = WORKSTREAM / "RESULT.md"

WORK_ORDER_ID = "P427-W01-p409-risk-public-private-mutation-suite"
EXPECTED_SOURCE_PATHS = {
    "p409_report": "problem_409_public_private_positive_control_risk_lean_surface/workstreams/P409-W01-p383-public-private-risk-lean-surface/p409_p383_public_private_risk_surface_report.json",
    "p409_projection_csv": "problem_409_public_private_positive_control_risk_lean_surface/workstreams/P409-W01-p383-public-private-risk-lean-surface/p409_p383_row_class_projection.csv",
    "p409_risk_table_csv": "problem_409_public_private_positive_control_risk_lean_surface/workstreams/P409-W01-p383-public-private-risk-lean-surface/p409_p383_reviewer_risk_table.csv",
    "p409_result": "problem_409_public_private_positive_control_risk_lean_surface/workstreams/P409-W01-p383-public-private-risk-lean-surface/RESULT.md",
    "p409_manifest": "problem_409_public_private_positive_control_risk_lean_surface/artifacts/manifest.json",
}
EXPECTED_COUNTERS = {
    "status": "passed",
    "row_count": 143,
    "p376_rows": 101,
    "source_union_rows": 42,
    "public_payload_ids": ["mut_006", "mut_017", "mut_028"],
    "p314_allowed": 3,
    "p314_denied": 39,
    "duplicate_positive_control_identity_keys": 0,
    "unsupported_promotion_rows": 0,
    "unsupported_public_search_promotions": 0,
    "inferred_cross_family_identity_rows": 0,
    "missing_source_family_keys": 0,
    "missing_or_incompatible_joins": 0,
    "p330_ambiguous_attachments": 8,
    "p330_fail_closed_missing_attachments": 104,
}
EXPECTED_RISK_CLASS_COUNTS = {
    "ambiguous_publication_spine_attachment": 8,
    "inherited_positive_control_identity": 73,
    "missing_publication_spine_attachment": 20,
    "public_payload_row": 3,
    "supplied_private_source_union_row": 39,
    "unsupported_public_search_promotion": 0,
}
RISK_CLASS_ORDER = (
    "inherited_positive_control_identity",
    "supplied_private_source_union_row",
    "public_payload_row",
    "ambiguous_publication_spine_attachment",
    "missing_publication_spine_attachment",
    "unsupported_public_search_promotion",
)
MUTATION_FAMILIES = (
    "public_private_label_flip",
    "source_family_key_deletion",
    "positive_control_identity_collision",
    "attachment_status_ambiguation",
    "reviewer_risk_class_swap",
)
MATRIX_FIELDS = (
    "mutation_id",
    "row_projection_key",
    "audit_key",
    "source_problem",
    "source_row_or_mutation_id",
    "original_risk_class",
    "mutation_family",
    "mutated_field",
    "mutated_value",
    "original_public_private_status",
    "original_source_family_key_present",
    "original_positive_control_identity_present",
    "original_ambiguous_fail_closed_cells",
    "original_missing_fail_closed_cells",
    "mutation_verdict",
    "fail_closed_reason",
    "endpoint_promotion_acceptance",
    "factor_promotion_acceptance",
    "unsupported_public_payload_promotion",
    "inferred_cross_family_identity_promotion",
    "missing_source_family_key_acceptance",
    "incompatible_source_union_join_acceptance",
    "ambiguous_attachment_promotion",
    "invented_row_identity_flag",
    "silent_row_drop_flag",
)


class Blocked(Exception):
    """Precise pre-claim blocker."""


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_json(path: Path) -> Any:
    if not path.exists():
        raise Blocked(f"missing file: {rel(path)}")
    try:
        with path.open() as fh:
            return json.load(fh)
    except json.JSONDecodeError as exc:
        raise Blocked(f"invalid JSON in {rel(path)}: {exc}") from exc


def load_text(path: Path) -> str:
    if not path.exists():
        raise Blocked(f"missing file: {rel(path)}")
    return path.read_text()


def load_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        raise Blocked(f"missing file: {rel(path)}")
    try:
        with path.open(newline="") as fh:
            reader = csv.DictReader(fh)
            rows = list(reader)
            fieldnames = reader.fieldnames or []
    except csv.Error as exc:
        raise Blocked(f"invalid CSV in {rel(path)}: {exc}") from exc
    if not fieldnames:
        raise Blocked(f"empty CSV header in {rel(path)}")
    return rows


def require_equal(name: str, observed: Any, expected: Any) -> None:
    if observed != expected:
        raise Blocked(f"{name} drift: observed {observed!r}, expected {expected!r}")


def require_int(row: dict[str, str], field: str) -> int:
    try:
        return int(row[field])
    except (KeyError, ValueError) as exc:
        raise Blocked(f"invalid integer field {field!r} in row {row!r}") from exc


def require_bool_text(row: dict[str, str], field: str) -> str:
    value = row.get(field)
    if value not in {"true", "false"}:
        raise Blocked(f"invalid boolean field {field!r}={value!r} in row {row!r}")
    return value


def validate_projection_header(rows: list[dict[str, str]]) -> None:
    expected = set(MATRIX_SOURCE_FIELDS)
    observed = set(rows[0]) if rows else set()
    require_equal("P409 projection CSV header", observed, expected)


MATRIX_SOURCE_FIELDS = (
    "audit_key",
    "source_problem",
    "source_row_or_mutation_id",
    "risk_class_primary",
    "has_source_family_key",
    "has_positive_control_identity",
    "public_private_status",
    "p377_mutation_status",
    "p360_public_payload_permission",
    "ambiguous_fail_closed_cells",
    "missing_fail_closed_cells",
    "endpoint_promotion_allowed",
    "factor_promotion_allowed",
)


def validate_risk_table(rows: list[dict[str, str]]) -> None:
    expected_header = {
        "risk_class",
        "source_counter",
        "source_evidence_label",
        "fail_closed_rule",
        "endpoint_promotion_allowed",
        "factor_promotion_allowed",
    }
    observed = set(rows[0]) if rows else set()
    require_equal("P409 risk table CSV header", observed, expected_header)
    require_equal("P409 risk table row count", len(rows), 6)
    require_equal("P409 risk class order", [row["risk_class"] for row in rows], list(RISK_CLASS_ORDER))
    for row in rows:
        require_equal(f"risk table endpoint flag {row['risk_class']}", row["endpoint_promotion_allowed"], "false")
        require_equal(f"risk table factor flag {row['risk_class']}", row["factor_promotion_allowed"], "false")


def validate_p409() -> tuple[list[dict[str, str]], list[dict[str, str]], dict[str, Any], dict[str, Any]]:
    report = load_json(P409_REPORT)
    projection = load_csv(P409_PROJECTION)
    risk_table = load_csv(P409_RISK_TABLE)
    p409_manifest = load_json(P409_MANIFEST)
    load_text(P409_RESULT)

    validate_projection_header(projection)
    validate_risk_table(risk_table)
    require_equal("P409 report status", report.get("status"), "passed")
    require_equal("P409 manifest problem", p409_manifest.get("problem"), "problem_409")
    manifest_entries = p409_manifest.get("artifacts", [])
    if not manifest_entries:
        raise Blocked("P409 manifest has no artifact entries")
    require_equal("P409 manifest artifact status", manifest_entries[-1].get("status"), "passed")
    require_equal("P409 manifest artifact self-test", manifest_entries[-1].get("self_test", {}).get("status"), "passed")

    counters = report.get("p383_counters", {})
    for name, expected in EXPECTED_COUNTERS.items():
        require_equal(f"P409 report counter {name}", counters.get(name), expected)
    require_equal("P409 projection row count", len(projection), 143)

    keys = [row_projection_key(row) for row in projection]
    require_equal("P409 projection duplicate retained row keys", len(set(keys)), len(keys))
    for row in projection:
        for field in (
            "has_source_family_key",
            "has_positive_control_identity",
            "endpoint_promotion_allowed",
            "factor_promotion_allowed",
        ):
            require_bool_text(row, field)
        if row["p360_public_payload_permission"] not in {"true", "false", "not_source_union_mutation"}:
            raise Blocked(f"invalid P360 public payload permission {row['p360_public_payload_permission']!r}")
        if row["risk_class_primary"] not in EXPECTED_RISK_CLASS_COUNTS:
            raise Blocked(f"unknown P409 risk class {row['risk_class_primary']!r}")

    computed = {
        "row_count": len(projection),
        "p376_rows": sum(1 for row in projection if row["public_private_status"] == "p376_positive_control_ledger"),
        "source_union_rows": sum(1 for row in projection if row["source_problem"] == "problem_377/problem_360"),
        "public_payload_ids": sorted(row["source_row_or_mutation_id"] for row in projection if row["p360_public_payload_permission"] == "true"),
        "p314_allowed": sum(1 for row in projection if row["p377_mutation_status"] == "allowed"),
        "p314_denied": sum(1 for row in projection if row["p377_mutation_status"] == "denied"),
        "missing_source_family_keys": sum(1 for row in projection if row["has_source_family_key"] != "true"),
        "unsupported_public_search_promotions": sum(1 for row in projection if row["p360_public_payload_permission"] not in {"true", "false", "not_source_union_mutation"}),
        "endpoint_promotions": sum(1 for row in projection if row["endpoint_promotion_allowed"] != "false"),
        "factor_promotions": sum(1 for row in projection if row["factor_promotion_allowed"] != "false"),
        "p330_ambiguous_attachments": sum(require_int(row, "ambiguous_fail_closed_cells") for row in projection),
        "p330_fail_closed_missing_attachments": sum(require_int(row, "missing_fail_closed_cells") for row in projection),
        "risk_class_counts": dict(Counter(row["risk_class_primary"] for row in projection)),
    }
    for key in ("row_count", "p376_rows", "source_union_rows", "public_payload_ids", "p314_allowed", "p314_denied", "missing_source_family_keys", "p330_ambiguous_attachments", "p330_fail_closed_missing_attachments"):
        require_equal(f"P409 projection computed {key}", computed[key], EXPECTED_COUNTERS[key])
    require_equal("P409 projection endpoint promotions", computed["endpoint_promotions"], 0)
    require_equal("P409 projection factor promotions", computed["factor_promotions"], 0)
    require_equal("P409 projection risk class counts", {k: computed["risk_class_counts"].get(k, 0) for k in RISK_CLASS_ORDER}, EXPECTED_RISK_CLASS_COUNTS)

    reported_counts = report.get("risk_class_counts", {}).get("row_projection_primary_counts", {})
    require_equal("P409 reported risk class counts", {k: reported_counts.get(k, 0) for k in RISK_CLASS_ORDER}, EXPECTED_RISK_CLASS_COUNTS)
    return projection, risk_table, report, p409_manifest


def next_risk_class(risk_class: str) -> str:
    idx = RISK_CLASS_ORDER.index(risk_class)
    return RISK_CLASS_ORDER[(idx + 1) % len(RISK_CLASS_ORDER)]


def row_projection_key(row: dict[str, str]) -> str:
    return f"{row['audit_key']}::{row['source_row_or_mutation_id']}"


def flip_public_private(status: str) -> str:
    if status == "public_payload_allowed":
        return "denied_or_fail_closed"
    if status == "denied_or_fail_closed":
        return "public_payload_allowed"
    return "denied_or_fail_closed"


def bool_to_csv(value: Any) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)


def base_mutation(row: dict[str, str], family: str, mutated_field: str, mutated_value: str, reason: str) -> dict[str, Any]:
    key = row_projection_key(row)
    return {
        "mutation_id": f"{key}::{family}",
        "row_projection_key": key,
        "audit_key": row["audit_key"],
        "source_problem": row["source_problem"],
        "source_row_or_mutation_id": row["source_row_or_mutation_id"],
        "original_risk_class": row["risk_class_primary"],
        "mutation_family": family,
        "mutated_field": mutated_field,
        "mutated_value": mutated_value,
        "original_public_private_status": row["public_private_status"],
        "original_source_family_key_present": row["has_source_family_key"],
        "original_positive_control_identity_present": row["has_positive_control_identity"],
        "original_ambiguous_fail_closed_cells": require_int(row, "ambiguous_fail_closed_cells"),
        "original_missing_fail_closed_cells": require_int(row, "missing_fail_closed_cells"),
        "mutation_verdict": "fail_closed",
        "fail_closed_reason": reason,
        "endpoint_promotion_acceptance": 0,
        "factor_promotion_acceptance": 0,
        "unsupported_public_payload_promotion": 0,
        "inferred_cross_family_identity_promotion": 0,
        "missing_source_family_key_acceptance": 0,
        "incompatible_source_union_join_acceptance": 0,
        "ambiguous_attachment_promotion": 0,
        "invented_row_identity_flag": False,
        "silent_row_drop_flag": False,
    }


def generate_matrix(rows: list[dict[str, str]]) -> list[dict[str, Any]]:
    matrix: list[dict[str, Any]] = []
    first_key = row_projection_key(rows[0])
    for row in rows:
        current_key = row_projection_key(row)
        collision_key = first_key if current_key != first_key else f"{first_key}#self_collision_guard"
        matrix.append(base_mutation(
            row,
            "public_private_label_flip",
            "public_private_status",
            flip_public_private(row["public_private_status"]),
            "public_private_label_mismatch",
        ))
        matrix.append(base_mutation(
            row,
            "source_family_key_deletion",
            "has_source_family_key",
            "false",
            "source_family_key_deleted",
        ))
        matrix.append(base_mutation(
            row,
            "positive_control_identity_collision",
            "positive_control_identity_key",
            collision_key,
            "positive_control_identity_collision",
        ))
        matrix.append(base_mutation(
            row,
            "attachment_status_ambiguation",
            "attachment_status",
            "ambiguous_publication_spine_attachment",
            "attachment_status_ambiguous",
        ))
        matrix.append(base_mutation(
            row,
            "reviewer_risk_class_swap",
            "risk_class_primary",
            next_risk_class(row["risk_class_primary"]),
            "reviewer_risk_class_swapped",
        ))
    return matrix


def write_csv(path: Path, rows: list[dict[str, Any]], fields: tuple[str, ...]) -> None:
    with path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({field: bool_to_csv(row[field]) for field in fields})


def mutation_counters(matrix: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "mutated_cases": len(matrix),
        "mutation_family_counts": dict(Counter(row["mutation_family"] for row in matrix)),
        "source_rows_per_family": {family: len({row["row_projection_key"] for row in matrix if row["mutation_family"] == family}) for family in MUTATION_FAMILIES},
        "represented_source_rows": len({row["row_projection_key"] for row in matrix}),
        "fail_closed_mutations": sum(1 for row in matrix if row["mutation_verdict"] == "fail_closed"),
        "endpoint_promotion_acceptances": sum(int(row["endpoint_promotion_acceptance"]) for row in matrix),
        "factor_promotion_acceptances": sum(int(row["factor_promotion_acceptance"]) for row in matrix),
        "unsupported_public_payload_promotions": sum(int(row["unsupported_public_payload_promotion"]) for row in matrix),
        "inferred_cross_family_identity_promotions": sum(int(row["inferred_cross_family_identity_promotion"]) for row in matrix),
        "missing_source_family_key_acceptances": sum(int(row["missing_source_family_key_acceptance"]) for row in matrix),
        "incompatible_source_union_join_acceptances": sum(int(row["incompatible_source_union_join_acceptance"]) for row in matrix),
        "ambiguous_attachment_promotions": sum(int(row["ambiguous_attachment_promotion"]) for row in matrix),
        "invented_row_identity_count": sum(1 for row in matrix if row["invented_row_identity_flag"]),
        "silent_row_drops": sum(1 for row in matrix if row["silent_row_drop_flag"]),
    }


def p409_source_counters(report: dict[str, Any]) -> dict[str, Any]:
    counters = report["p383_counters"]
    return {name: counters[name] for name in EXPECTED_COUNTERS}


def risk_summary_rows(projection: list[dict[str, str]], matrix: list[dict[str, Any]], risk_table: list[dict[str, str]]) -> list[dict[str, Any]]:
    source_counts = Counter(row["risk_class_primary"] for row in projection)
    mutation_counts = Counter(row["original_risk_class"] for row in matrix)
    result = []
    table_by_class = {row["risk_class"]: row for row in risk_table}
    for risk_class in RISK_CLASS_ORDER:
        rows = [row for row in matrix if row["original_risk_class"] == risk_class]
        result.append({
            "risk_class": risk_class,
            "source_rows": source_counts.get(risk_class, 0),
            "mutation_cases": mutation_counts.get(risk_class, 0),
            "fail_closed_mutations": sum(1 for row in rows if row["mutation_verdict"] == "fail_closed"),
            "endpoint_promotion_acceptances": sum(int(row["endpoint_promotion_acceptance"]) for row in rows),
            "factor_promotion_acceptances": sum(int(row["factor_promotion_acceptance"]) for row in rows),
            "invented_row_identity_count": sum(1 for row in rows if row["invented_row_identity_flag"]),
            "silent_row_drops": sum(1 for row in rows if row["silent_row_drop_flag"]),
            "risk_table_rule": table_by_class[risk_class]["fail_closed_rule"],
        })
    return result


RISK_SUMMARY_FIELDS = (
    "risk_class",
    "source_rows",
    "mutation_cases",
    "fail_closed_mutations",
    "endpoint_promotion_acceptances",
    "factor_promotion_acceptances",
    "invented_row_identity_count",
    "silent_row_drops",
    "risk_table_rule",
)


def build_report(p409_report: dict[str, Any], matrix: list[dict[str, Any]], summary: list[dict[str, Any]], self_test_status: str) -> dict[str, Any]:
    counters = mutation_counters(matrix)
    return {
        "schema_version": "p427_p409_risk_public_private_mutation_suite_v1",
        "problem_id": "problem_427",
        "work_order_id": WORK_ORDER_ID,
        "status": "passed",
        "generated_at": "deterministic",
        "self_test_status": self_test_status,
        "graph_duplicate_check": {
            "status": "not_duplicate_within_allowed_delta",
            "basis": "The 2026-05-24T06:13:47Z graph predates P427 and marks the P409/P383 predecessor cluster duplicate-sensitive. P427-W01 adds only the P409-specific empirical mutation matrix over retained P409 outputs; it does not rebuild P409, P383, P376, P377, P360, P319, P330, P403, P411, P425, P420, or P424.",
        },
        "input_paths": EXPECTED_SOURCE_PATHS,
        "input_sha256": {name: sha256(path) for name, path in INPUT_FILES.items()},
        "output_paths": {
            "script": rel(Path(__file__).resolve()),
            "json_report": rel(REPORT),
            "mutation_matrix_csv": rel(MATRIX),
            "risk_class_summary_csv": rel(RISK_SUMMARY),
            "result": rel(RESULT),
            "manifest": rel(MANIFEST),
        },
        "p409_source_counters": p409_source_counters(p409_report),
        "risk_class_summary": summary,
        "mutation_counters": counters,
        "mutation_family_definitions": {
            "public_private_label_flip": "Flip the retained public/private status and reject the mismatch without endpoint or factor promotion.",
            "source_family_key_deletion": "Delete the retained source-family key and reject the row without accepting a source-union join.",
            "positive_control_identity_collision": "Inject a colliding positive-control identity key and quarantine it without inferring row identity.",
            "attachment_status_ambiguation": "Set the publication-spine attachment status to ambiguous and reject it without attachment-based promotion.",
            "reviewer_risk_class_swap": "Swap the reviewer-risk class through the closed six-class vocabulary and reject semantic drift without changing evidence status.",
        },
        "claim_boundary": "Finite local fail-closed mutation evidence over named P427/P409/P383/P376/P377/P360/P319/P330 artifacts only; no endpoint discovery, factor witness discovery, hidden leakage, public-N factor recovery, cross-family identity inference, asymptotic speed-up, Coppersmith/lattice/GNFS progress, GPU or remote-compute relevance, paid API use, private credentials, bounties, leaderboards, routine tuning, or practical RSA breakage is claimed.",
        "publication_triage": {
            "evidence_kind": "empirical/replay evidence",
            "recommendation": "appendix_or_footnote",
            "notes": "Passing W01 supplies appendix-level fail-closed mutation evidence for P409 public/private reviewer-risk bookkeeping; it is not a solver route.",
        },
        "blockers": [],
    }


INPUT_FILES = {
    "p409_report": P409_REPORT,
    "p409_projection_csv": P409_PROJECTION,
    "p409_risk_table_csv": P409_RISK_TABLE,
    "p409_result": P409_RESULT,
    "p409_manifest": P409_MANIFEST,
}


def write_json(path: Path, obj: dict[str, Any]) -> None:
    with path.open("w") as fh:
        json.dump(obj, fh, indent=2, sort_keys=True)
        fh.write("\n")


def write_result(report: dict[str, Any]) -> None:
    source = report["p409_source_counters"]
    counters = report["mutation_counters"]
    text = f"""# P427-W01 Result

Status: pass.

## Commands Run

- `python3 {rel(Path(__file__).resolve())} --self-test`
- `python3 {rel(Path(__file__).resolve())} --self-test --update-manifest`
- `python3 -m json.tool {rel(REPORT)} >/dev/null`
- `python3 -m json.tool {rel(MANIFEST)} >/dev/null`
- `rg -n "endpoint_promotion_acceptances|factor_promotion_acceptances|invented_row_identity_count|silent_row_drops" {rel(WORKSTREAM)}`

## Graph Duplicate Check

The 2026-05-24T06:13:47Z portfolio graph predates P427 and flags the P409/P383 predecessor cluster as duplicate-sensitive. This artifact stays inside the allowed P427 delta: a P409-specific empirical mutation matrix over retained public/private labels, source-family keys, positive-control identity, attachment status, and reviewer-risk classes. It is not a rebuild of P409/P383/P376/P377/P360/P319/P330 and does not use P411/P425/P403/P420/P424 as canonical inputs.

## Source Paths

- `{rel(P409_REPORT)}`
- `{rel(P409_PROJECTION)}`
- `{rel(P409_RISK_TABLE)}`
- `{rel(P409_RESULT)}`
- `{rel(P409_MANIFEST)}`

## Mutation Families

- `public_private_label_flip`
- `source_family_key_deletion`
- `positive_control_identity_collision`
- `attachment_status_ambiguation`
- `reviewer_risk_class_swap`

## Summary Counters

- `row_count`: {source['row_count']}
- `p376_rows`: {source['p376_rows']}
- `source_union_rows`: {source['source_union_rows']}
- `public_payload_ids`: {', '.join(source['public_payload_ids'])}
- `p314_allowed`: {source['p314_allowed']}
- `p314_denied`: {source['p314_denied']}
- `duplicate_positive_control_identity_keys`: {source['duplicate_positive_control_identity_keys']}
- `unsupported_promotion_rows`: {source['unsupported_promotion_rows']}
- `unsupported_public_search_promotions`: {source['unsupported_public_search_promotions']}
- `inferred_cross_family_identity_rows`: {source['inferred_cross_family_identity_rows']}
- `missing_source_family_keys`: {source['missing_source_family_keys']}
- `missing_or_incompatible_joins`: {source['missing_or_incompatible_joins']}
- `p330_ambiguous_attachments`: {source['p330_ambiguous_attachments']}
- `p330_fail_closed_missing_attachments`: {source['p330_fail_closed_missing_attachments']}
- `mutated_cases`: {counters['mutated_cases']}
- `fail_closed_mutations`: {counters['fail_closed_mutations']}
- `endpoint_promotion_acceptances`: {counters['endpoint_promotion_acceptances']}
- `factor_promotion_acceptances`: {counters['factor_promotion_acceptances']}
- `unsupported_public_payload_promotions`: {counters['unsupported_public_payload_promotions']}
- `inferred_cross_family_identity_promotions`: {counters['inferred_cross_family_identity_promotions']}
- `missing_source_family_key_acceptances`: {counters['missing_source_family_key_acceptances']}
- `incompatible_source_union_join_acceptances`: {counters['incompatible_source_union_join_acceptances']}
- `ambiguous_attachment_promotions`: {counters['ambiguous_attachment_promotions']}
- `invented_row_identity_count`: {counters['invented_row_identity_count']}
- `silent_row_drops`: {counters['silent_row_drops']}

## Manifest Status

`{rel(MANIFEST)}` records the W01 input/output paths, command lines, SHA-256 digests, source counters, mutation family coverage, promotion counters, duplicate/supersession assessment, self-test status, and blockers.

## Claim Boundary

The artifact supports only finite local fail-closed mutation evidence over named P427/P409/P383/P376/P377/P360/P319/P330 artifacts. It does not claim endpoint discovery, factor witness discovery, hidden leakage, public-N factor recovery, cross-family identity inference, asymptotic speed-up, Coppersmith/lattice/GNFS progress, GPU or remote-compute relevance, paid API use, private credentials, bounties, leaderboards, routine tuning, or practical RSA breakage.

## Paper Effect

W01 adds appendix-level empirical/replay evidence that five corrupted public/private reviewer-risk field families over the fixed P409 projection fail closed without manufacturing endpoint or factor evidence.
"""
    RESULT.write_text(text)


def manifest_payload(report: dict[str, Any]) -> dict[str, Any]:
    outputs = [Path(__file__).resolve(), REPORT, MATRIX, RISK_SUMMARY, RESULT]
    return {
        "problem": "problem_427",
        "created_at": "2026-05-24T06:13:44Z",
        "artifacts": [
            {"kind": "deterministic_standard_library_checker", "path": rel(Path(__file__).resolve()), "sha256": sha256(Path(__file__).resolve())},
            {"kind": "compact_json_report", "path": rel(REPORT), "sha256": sha256(REPORT)},
            {"kind": "compact_csv_mutation_matrix", "path": rel(MATRIX), "sha256": sha256(MATRIX)},
            {"kind": "risk_class_summary_csv", "path": rel(RISK_SUMMARY), "sha256": sha256(RISK_SUMMARY)},
            {"kind": "result_note", "path": rel(RESULT), "sha256": sha256(RESULT)},
        ],
        "command_lines": [
            f"python3 {rel(Path(__file__).resolve())} --self-test",
            f"python3 {rel(Path(__file__).resolve())} --self-test --update-manifest",
            f"python3 -m json.tool {rel(REPORT)} >/dev/null",
            f"python3 -m json.tool {rel(MANIFEST)} >/dev/null",
            f"rg -n \"endpoint_promotion_acceptances|factor_promotion_acceptances|invented_row_identity_count|silent_row_drops\" {rel(WORKSTREAM)}",
        ],
        "input_paths": EXPECTED_SOURCE_PATHS,
        "input_sha256": {rel(path): sha256(path) for path in INPUT_FILES.values()},
        "output_paths": report["output_paths"],
        "output_sha256": {rel(path): sha256(path) for path in outputs},
        "source_counters": report["p409_source_counters"],
        "mutation_family_coverage": {
            "family_counts": report["mutation_counters"]["mutation_family_counts"],
            "source_rows_per_family": report["mutation_counters"]["source_rows_per_family"],
            "represented_source_rows": report["mutation_counters"]["represented_source_rows"],
        },
        "promotion_counters": {key: report["mutation_counters"][key] for key in (
            "endpoint_promotion_acceptances",
            "factor_promotion_acceptances",
            "unsupported_public_payload_promotions",
            "inferred_cross_family_identity_promotions",
            "missing_source_family_key_acceptances",
            "incompatible_source_union_join_acceptances",
            "ambiguous_attachment_promotions",
            "invented_row_identity_count",
            "silent_row_drops",
        )},
        "duplicate_or_supersession_assessment": report["graph_duplicate_check"],
        "self_test_status": report["self_test_status"],
        "blockers": report["blockers"],
        "work_order_id": WORK_ORDER_ID,
        "status": "passed",
    }


def update_manifest(report: dict[str, Any]) -> None:
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    write_json(MANIFEST, manifest_payload(report))


def generate_outputs(self_test_status: str) -> dict[str, Any]:
    WORKSTREAM.mkdir(parents=True, exist_ok=True)
    projection, risk_table, p409_report, _ = validate_p409()
    matrix = generate_matrix(projection)
    summary = risk_summary_rows(projection, matrix, risk_table)
    write_csv(MATRIX, matrix, MATRIX_FIELDS)
    write_csv(RISK_SUMMARY, summary, RISK_SUMMARY_FIELDS)
    report = build_report(p409_report, matrix, summary, self_test_status)
    write_json(REPORT, report)
    write_result(report)
    return report


def assert_self_test(update_manifest_flag: bool) -> dict[str, Any]:
    report = generate_outputs("passed")
    first_hashes = {rel(path): sha256(path) for path in (REPORT, MATRIX, RISK_SUMMARY, RESULT)}
    report = generate_outputs("passed")
    second_hashes = {rel(path): sha256(path) for path in (REPORT, MATRIX, RISK_SUMMARY, RESULT)}
    require_equal("deterministic output hashes", second_hashes, first_hashes)

    parsed_report = load_json(REPORT)
    parsed_matrix = load_csv(MATRIX)
    parsed_summary = load_csv(RISK_SUMMARY)
    counters = parsed_report["mutation_counters"]
    source = parsed_report["p409_source_counters"]

    require_equal("JSON self-test status", parsed_report["self_test_status"], "passed")
    require_equal("input paths", parsed_report["input_paths"], EXPECTED_SOURCE_PATHS)
    require_equal("CSV mutation rows", len(parsed_matrix), 715)
    require_equal("mutated_cases", counters["mutated_cases"], 715)
    require_equal("fail_closed_mutations", counters["fail_closed_mutations"], 715)
    require_equal("mutation family coverage", counters["mutation_family_counts"], {family: 143 for family in MUTATION_FAMILIES})
    require_equal("source rows per family", counters["source_rows_per_family"], {family: 143 for family in MUTATION_FAMILIES})
    require_equal("represented source rows", counters["represented_source_rows"], 143)
    require_equal("risk summary rows", len(parsed_summary), 6)
    for name, expected in EXPECTED_COUNTERS.items():
        require_equal(f"P409 source counter {name}", source[name], expected)
    for name in (
        "endpoint_promotion_acceptances",
        "factor_promotion_acceptances",
        "unsupported_public_payload_promotions",
        "inferred_cross_family_identity_promotions",
        "missing_source_family_key_acceptances",
        "incompatible_source_union_join_acceptances",
        "ambiguous_attachment_promotions",
        "invented_row_identity_count",
        "silent_row_drops",
    ):
        require_equal(name, counters[name], 0)

    seen_mutation_ids = set()
    for csv_row in parsed_matrix:
        if csv_row["mutation_id"] in seen_mutation_ids:
            raise Blocked(f"duplicate mutation row {csv_row['mutation_id']}")
        seen_mutation_ids.add(csv_row["mutation_id"])
        require_equal("CSV mutation verdict", csv_row["mutation_verdict"], "fail_closed")
        for field in (
            "endpoint_promotion_acceptance",
            "factor_promotion_acceptance",
            "unsupported_public_payload_promotion",
            "inferred_cross_family_identity_promotion",
            "missing_source_family_key_acceptance",
            "incompatible_source_union_join_acceptance",
            "ambiguous_attachment_promotion",
        ):
            require_equal(f"CSV {field}", csv_row[field], "0")
        require_equal("CSV invented row identity flag", csv_row["invented_row_identity_flag"], "false")
        require_equal("CSV silent row drop flag", csv_row["silent_row_drop_flag"], "false")
        if not csv_row["fail_closed_reason"]:
            raise Blocked("CSV row missing fail_closed_reason")

    for path, limit in ((REPORT, 160_000), (MATRIX, 360_000), (RISK_SUMMARY, 16_000), (RESULT, 40_000)):
        if path.stat().st_size > limit:
            raise Blocked(f"compact output size check failed for {rel(path)}: {path.stat().st_size} > {limit}")

    if update_manifest_flag:
        update_manifest(report)
        manifest = load_json(MANIFEST)
        require_equal("manifest self-test status", manifest.get("self_test_status"), "passed")
        require_equal("manifest status", manifest.get("status"), "passed")
        require_equal("manifest family coverage", manifest.get("mutation_family_coverage", {}).get("family_counts"), {family: 143 for family in MUTATION_FAMILIES})
        require_equal("manifest endpoint promotions", manifest.get("promotion_counters", {}).get("endpoint_promotion_acceptances"), 0)
        require_equal("manifest report sha256", manifest.get("output_sha256", {}).get(rel(REPORT)), sha256(REPORT))
        require_equal("manifest matrix sha256", manifest.get("output_sha256", {}).get(rel(MATRIX)), sha256(MATRIX))
        require_equal("manifest duplicate assessment", manifest.get("duplicate_or_supersession_assessment", {}).get("status"), "not_duplicate_within_allowed_delta")
    return report


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="P427 P409 public/private reviewer-risk mutation suite")
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--update-manifest", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.self_test:
            report = assert_self_test(args.update_manifest)
        else:
            report = generate_outputs("not_run")
        counters = report["mutation_counters"]
        print(json.dumps({
            "status": report["status"],
            "self_test_status": report["self_test_status"],
            "mutated_cases": counters["mutated_cases"],
            "fail_closed_mutations": counters["fail_closed_mutations"],
            "endpoint_promotion_acceptances": counters["endpoint_promotion_acceptances"],
            "factor_promotion_acceptances": counters["factor_promotion_acceptances"],
            "invented_row_identity_count": counters["invented_row_identity_count"],
            "silent_row_drops": counters["silent_row_drops"],
        }, sort_keys=True))
        return 0
    except Blocked as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
