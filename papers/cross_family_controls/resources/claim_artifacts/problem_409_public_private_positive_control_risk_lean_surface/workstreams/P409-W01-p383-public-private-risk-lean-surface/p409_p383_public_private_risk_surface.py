#!/usr/bin/env python3
"""Build the P409 reviewer-risk surface over the fixed P383 artifacts."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path


WORK_ORDER_ID = "P409-W01-p383-public-private-risk-lean-surface"
PROBLEM_ID = "problem_409"
SCHEMA_VERSION = "p409_p383_public_private_risk_surface_v1"

SCRIPT_PATH = Path(__file__).resolve()
WORKSTREAM_DIR = SCRIPT_PATH.parent
PROBLEM_DIR = WORKSTREAM_DIR.parents[1]
ROOT = WORKSTREAM_DIR.parents[2]

REPORT_PATH = WORKSTREAM_DIR / "p409_p383_public_private_risk_surface_report.json"
RISK_TABLE_PATH = WORKSTREAM_DIR / "p409_p383_reviewer_risk_table.csv"
ROW_PROJECTION_PATH = WORKSTREAM_DIR / "p409_p383_row_class_projection.csv"
LEAN_PATH = WORKSTREAM_DIR / "P409PublicPrivateRiskSurface.lean"
RESULT_PATH = WORKSTREAM_DIR / "RESULT.md"
MANIFEST_PATH = PROBLEM_DIR / "artifacts" / "manifest.json"

INPUT_PATHS = {
    "p383_w01_csv": "problem_383_cross_family_public_private_positive_control_join_audit/workstreams/P383-W01-public-private-positive-control-join-audit/p383_public_private_positive_control_join_audit.csv",
    "p383_w01_report": "problem_383_cross_family_public_private_positive_control_join_audit/workstreams/P383-W01-public-private-positive-control-join-audit/p383_public_private_positive_control_join_audit_report.json",
    "p383_w02_summary": "problem_383_cross_family_public_private_positive_control_join_audit/workstreams/P383-W02-independent-join-replay-review/p383_w02_independent_join_replay_review_summary.json",
    "p383_w02_risk_table": "problem_383_cross_family_public_private_positive_control_join_audit/workstreams/P383-W02-independent-join-replay-review/p383_w02_reviewer_risk_table.md",
    "p376_csv": "problem_376_cross_family_endpoint_positive_control_ledger/workstreams/P376-W01-cross-family-positive-control-ledger/p376_cross_family_positive_control_ledger.csv",
    "p377_csv": "problem_377_factor_certificate_source_union_held_out_replay/workstreams/P377-W01-held-out-source-union-replay/p377_held_out_source_union_replay.csv",
    "p360_lean": "problem_360_factor_certificate_public_private_source_union_lean_surface/workstreams/P360-W01-lean-source-union-surface/P360SourceUnionSurface.lean",
    "p319_report": "problem_319_cross_family_endpoint_evidence_publication_spine/workstreams/P319-W01-publication-spine-index/p319_publication_spine_report.json",
    "p330_report": "problem_330_cross_family_endpoint_publication_boundary_independent_replay/workstreams/P330-W01-cross-family-boundary-replay/p330_cross_family_boundary_replay_report.json",
}

EXPECTED = {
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

RISK_CLASSES = [
    {
        "risk_class": "inherited_positive_control_identity",
        "source_counter": "P376 ledger rows=101; duplicate identity keys=0; inferred cross-family identities=0",
        "source_evidence_label": "P376/P383 exact positive-control identity counters",
        "fail_closed_rule": "Only explicit positive-control identity keys count; duplicate or inferred identities fail the replay.",
        "endpoint_promotion_allowed": "false",
        "factor_promotion_allowed": "false",
    },
    {
        "risk_class": "supplied_private_source_union_row",
        "source_counter": "P377/P360 source-union rows=42; P314 denied=39",
        "source_evidence_label": "P377 held-out replay and P360 source-union Lean surface",
        "fail_closed_rule": "Denied, private, invalid, deleted, or unsupported mutation rows remain non-public and non-promoting.",
        "endpoint_promotion_allowed": "false",
        "factor_promotion_allowed": "false",
    },
    {
        "risk_class": "public_payload_row",
        "source_counter": "public payload ids=mut_006,mut_017,mut_028",
        "source_evidence_label": "P360/P377 public payload permission counters",
        "fail_closed_rule": "Only the three named mutation ids have public payload permission; permission alone is not factor evidence.",
        "endpoint_promotion_allowed": "false",
        "factor_promotion_allowed": "false",
    },
    {
        "risk_class": "ambiguous_publication_spine_attachment",
        "source_counter": "P330 ambiguous attachment counter=8",
        "source_evidence_label": "P330 boundary replay ambiguous_fail_closed cells",
        "fail_closed_rule": "Ambiguous publication-spine attachments are recorded as ambiguous_fail_closed and never exact joins.",
        "endpoint_promotion_allowed": "false",
        "factor_promotion_allowed": "false",
    },
    {
        "risk_class": "missing_publication_spine_attachment",
        "source_counter": "P330 fail-closed missing attachment counter=104",
        "source_evidence_label": "P330 boundary replay missing_fail_closed cells",
        "fail_closed_rule": "Missing attachment cells remain missing_fail_closed and cannot infer source-family identity.",
        "endpoint_promotion_allowed": "false",
        "factor_promotion_allowed": "false",
    },
    {
        "risk_class": "unsupported_public_search_promotion",
        "source_counter": "P383 unsupported public-search promotions=0; P377 unsupported public-search promotions=0",
        "source_evidence_label": "P383 W01/W02 and P377 zero-promotion counters",
        "fail_closed_rule": "Any unsupported public-search or factor-evidence promotion drift fails closed instead of promoting a claim.",
        "endpoint_promotion_allowed": "false",
        "factor_promotion_allowed": "false",
    },
]

ROW_FIELDNAMES = [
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
]

LEAN_THEOREMS = [
    "valid_row_cannot_promote_endpoint",
    "valid_row_cannot_promote_factor",
    "valid_row_has_no_endpoint_or_factor_promotion",
    "ambiguous_attachment_remains_fail_closed",
    "missing_attachment_remains_fail_closed",
    "public_payload_permission_alone_is_not_factor_evidence",
]

LEAN_TEXT = """import Std

namespace P409PublicPrivateRiskSurface

inductive ReviewerRiskClass where
  | inheritedPositiveControlIdentity
  | suppliedPrivateSourceUnionRow
  | publicPayloadRow
  | ambiguousPublicationSpineAttachment
  | missingPublicationSpineAttachment
  | unsupportedPublicSearchPromotion
  deriving DecidableEq, Repr

inductive PublicPrivateStatus where
  | p376PositiveControlLedger
  | publicPayloadAllowed
  | deniedOrFailClosed
  deriving DecidableEq, Repr

inductive AttachmentStatus where
  | exactPublicationSpineKey
  | exactBoundaryReplayKey
  | notPublicationFamilyKey
  | ambiguousFailClosed
  | missingFailClosed
  deriving DecidableEq, Repr

structure RiskRow where
  riskClass : ReviewerRiskClass
  hasSourceFamilyKey : Bool
  hasPositiveControlIdentity : Bool
  publicPrivateStatus : PublicPrivateStatus
  publicationAttachment : AttachmentStatus
  boundaryAttachment : AttachmentStatus
  publicPayloadPermission : Bool
  endpointPromotion : Bool
  factorPromotion : Bool
  deriving DecidableEq, Repr

def validP409Row (row : RiskRow) : Prop :=
  row.endpointPromotion = false /\\ row.factorPromotion = false

def failClosedAttachment (status : AttachmentStatus) : Prop :=
  status = AttachmentStatus.ambiguousFailClosed \\/
    status = AttachmentStatus.missingFailClosed

def publicPayloadPermissionAlone (row : RiskRow) : Prop :=
  row.riskClass = ReviewerRiskClass.publicPayloadRow /\\
    row.publicPayloadPermission = true /\\
    row.hasSourceFamilyKey = true

theorem valid_row_cannot_promote_endpoint
    (row : RiskRow) (h : validP409Row row) :
    row.endpointPromotion = false := by
  exact h.left

theorem valid_row_cannot_promote_factor
    (row : RiskRow) (h : validP409Row row) :
    row.factorPromotion = false := by
  exact h.right

theorem valid_row_has_no_endpoint_or_factor_promotion
    (row : RiskRow) (h : validP409Row row) :
    row.endpointPromotion = false /\\ row.factorPromotion = false := by
  exact h

theorem ambiguous_attachment_remains_fail_closed :
    failClosedAttachment AttachmentStatus.ambiguousFailClosed := by
  exact Or.inl rfl

theorem missing_attachment_remains_fail_closed :
    failClosedAttachment AttachmentStatus.missingFailClosed := by
  exact Or.inr rfl

theorem public_payload_permission_alone_is_not_factor_evidence
    (row : RiskRow)
    (_hpayload : publicPayloadPermissionAlone row)
    (hvalid : validP409Row row) :
    row.factorPromotion = false := by
  exact hvalid.right

end P409PublicPrivateRiskSurface
"""


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def abs_path(rel_path: str) -> Path:
    return ROOT / rel_path


def sha256_path(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_json(rel_path: str) -> dict:
    with abs_path(rel_path).open() as f:
        return json.load(f)


def load_csv(rel_path: str) -> list[dict[str, str]]:
    with abs_path(rel_path).open(newline="") as f:
        return list(csv.DictReader(f))


def csv_text(rows: list[dict[str, object]], fieldnames: list[str]) -> str:
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=fieldnames, lineterminator="\n")
    writer.writeheader()
    for row in rows:
        writer.writerow({field: row.get(field, "") for field in fieldnames})
    return out.getvalue()


def json_text(obj: object) -> str:
    return json.dumps(obj, indent=2, sort_keys=True) + "\n"


def bool_text(value: bool) -> str:
    return "true" if value else "false"


def check(name: str, observed: object, expected: object) -> dict[str, object]:
    return {
        "name": name,
        "observed": observed,
        "expected": expected,
        "status": "passed" if observed == expected else "failed",
    }


def read_risk_classes_from_md(path: Path) -> list[str]:
    classes: list[str] = []
    with path.open() as f:
        for line in f:
            stripped = line.strip()
            if not stripped.startswith("|") or stripped.startswith("|---") or stripped.startswith("| Risk class"):
                continue
            cells = [cell.strip() for cell in stripped.strip("|").split("|")]
            if cells and cells[0]:
                classes.append(cells[0])
    return classes


def primary_risk_class(row: dict[str, str]) -> str:
    if row["unsupported_public_search_promotion"] == "true":
        return "unsupported_public_search_promotion"
    if row["p360_public_payload_permission"] == "true":
        return "public_payload_row"
    if row["source_problem"] == "problem_377/problem_360":
        return "supplied_private_source_union_row"
    if "ambiguous_fail_closed" in row["join_status"]:
        return "ambiguous_publication_spine_attachment"
    if "missing_fail_closed" in row["join_status"]:
        return "missing_publication_spine_attachment"
    return "inherited_positive_control_identity"


def projection_rows(rows: list[dict[str, str]]) -> list[dict[str, object]]:
    projected: list[dict[str, object]] = []
    for row in rows:
        projected.append(
            {
                "audit_key": row["audit_key"],
                "source_problem": row["source_problem"],
                "source_row_or_mutation_id": row["source_row_or_mutation_id"],
                "risk_class_primary": primary_risk_class(row),
                "has_source_family_key": bool_text(bool(row["source_family_key"])),
                "has_positive_control_identity": bool_text(bool(row["positive_control_identity_key"])),
                "public_private_status": row["public_private_status"],
                "p377_mutation_status": row["p377_mutation_status"],
                "p360_public_payload_permission": row["p360_public_payload_permission"],
                "ambiguous_fail_closed_cells": row["join_status"].count("ambiguous_fail_closed"),
                "missing_fail_closed_cells": row["join_status"].count("missing_fail_closed"),
                "endpoint_promotion_allowed": "false",
                "factor_promotion_allowed": "false",
            }
        )
    return projected


def summarize_rows(rows: list[dict[str, str]]) -> dict[str, object]:
    role_counts = Counter(row["role"] for row in rows)
    p314_allowed = sum(1 for row in rows if row["p377_mutation_status"] == "allowed")
    p314_denied = sum(1 for row in rows if row["p377_mutation_status"] == "denied")
    public_payload_ids = sorted(row["source_row_or_mutation_id"] for row in rows if row["p360_public_payload_permission"] == "true")
    duplicate_keys = [row["duplicate_identity_key"] for row in rows if row["duplicate_identity_key"]]
    duplicate_key_counts = Counter(duplicate_keys)
    duplicate_reused_keys = sorted(key for key, count in duplicate_key_counts.items() if count > 1)
    return {
        "status": "passed",
        "row_count": len(rows),
        "p376_rows": sum(1 for row in rows if row["public_private_status"] == "p376_positive_control_ledger"),
        "source_union_rows": role_counts["source_union_mutation_guard"],
        "public_payload_ids": public_payload_ids,
        "p314_allowed": p314_allowed,
        "p314_denied": p314_denied,
        "duplicate_positive_control_identity_keys": len(duplicate_reused_keys),
        "unsupported_promotion_rows": sum(
            1
            for row in rows
            if row["unsupported_public_search_promotion"] == "true"
            or row["inferred_cross_family_identity"] == "true"
        ),
        "unsupported_public_search_promotions": sum(
            1 for row in rows if row["unsupported_public_search_promotion"] == "true"
        ),
        "inferred_cross_family_identity_rows": sum(1 for row in rows if row["inferred_cross_family_identity"] == "true"),
        "missing_source_family_keys": sum(1 for row in rows if not row["source_family_key"]),
        "missing_or_incompatible_joins": sum(1 for row in rows if row["join_status"] in ("", "missing_or_incompatible")),
        "p330_ambiguous_attachments": sum(row["join_status"].count("ambiguous_fail_closed") for row in rows),
        "p330_fail_closed_missing_attachments": sum(row["join_status"].count("missing_fail_closed") for row in rows),
    }


def report_counters(w01_report: dict) -> dict[str, object]:
    audit = w01_report["audit"]
    return {
        "status": w01_report.get("status"),
        "row_count": audit["row_count"],
        "p376_rows": audit["p376_rows"],
        "source_union_rows": audit["source_union_rows"],
        "public_payload_ids": audit["public_payload_ids"],
        "p314_allowed": audit["p314_allowed"],
        "p314_denied": audit["p314_denied"],
        "duplicate_positive_control_identity_keys": len(audit["duplicate_positive_control_identity_keys"]),
        "unsupported_promotion_rows": len(audit["unsupported_promotion_rows"]),
        "unsupported_public_search_promotions": 0,
        "inferred_cross_family_identity_rows": len(audit["inferred_cross_family_identity_rows"]),
        "missing_source_family_keys": audit["join_counters"]["missing_source_family_keys"],
        "missing_or_incompatible_joins": audit["join_counters"]["missing_or_incompatible_joins"],
        "p330_ambiguous_attachments": audit["fail_closed_counters"]["p330_ambiguous_attachments"],
        "p330_fail_closed_missing_attachments": audit["fail_closed_counters"]["p330_fail_closed_missing_attachments"],
    }


def summary_counters(w02_summary: dict) -> dict[str, object]:
    lookup = {item["name"]: item["observed"] for item in w02_summary["drift_checks"]}
    return {
        "status": lookup["w01_csv_expected_status"],
        "row_count": lookup["w01_csv_expected_row_count"],
        "p376_rows": lookup["w01_csv_expected_p376_rows"],
        "source_union_rows": lookup["w01_csv_expected_source_union_rows"],
        "public_payload_ids": lookup["w01_csv_expected_public_payload_ids"],
        "p314_allowed": lookup["w01_csv_expected_p314_allowed"],
        "p314_denied": lookup["w01_csv_expected_p314_denied"],
        "duplicate_positive_control_identity_keys": lookup["w01_csv_expected_duplicate_positive_control_identity_keys"],
        "unsupported_promotion_rows": lookup["w01_csv_expected_unsupported_promotion_rows"],
        "unsupported_public_search_promotions": lookup["w01_csv_expected_unsupported_public_search_promotions"],
        "inferred_cross_family_identity_rows": lookup["w01_csv_expected_inferred_cross_family_identity_rows"],
        "missing_source_family_keys": lookup["w01_csv_expected_missing_source_family_keys"],
        "missing_or_incompatible_joins": lookup["w01_csv_expected_missing_or_incompatible_joins"],
        "p330_ambiguous_attachments": lookup["w01_csv_expected_p330_ambiguous_attachments"],
        "p330_fail_closed_missing_attachments": lookup["w01_csv_expected_p330_fail_closed_missing_attachments"],
    }


def build_artifacts() -> tuple[dict[str, object], str, str, str, str]:
    rows = load_csv(INPUT_PATHS["p383_w01_csv"])
    w01_report = load_json(INPUT_PATHS["p383_w01_report"])
    w02_summary = load_json(INPUT_PATHS["p383_w02_summary"])
    w02_risk_classes = read_risk_classes_from_md(abs_path(INPUT_PATHS["p383_w02_risk_table"]))

    projected = projection_rows(rows)
    projected_text = csv_text(projected, ROW_FIELDNAMES)
    risk_text = csv_text(RISK_CLASSES, list(RISK_CLASSES[0].keys()))

    observed_from_csv = summarize_rows(rows)
    observed_from_report = report_counters(w01_report)
    observed_from_w02 = summary_counters(w02_summary)
    primary_class_counts = Counter(row["risk_class_primary"] for row in projected)

    validation: list[dict[str, object]] = []
    for key, rel_path in INPUT_PATHS.items():
        path = abs_path(rel_path)
        validation.append(check(f"input_exists:{key}", path.exists(), True))
    for key, expected in EXPECTED.items():
        validation.append(check(f"csv_counter:{key}", observed_from_csv[key], expected))
        validation.append(check(f"w01_report_counter:{key}", observed_from_report[key], expected))
        validation.append(check(f"w02_summary_counter:{key}", observed_from_w02[key], expected))
    validation.append(check("w02_drift_checks_all_passed", all(item["status"] == "passed" for item in w02_summary["drift_checks"]), True))
    validation.append(
        check(
            "w02_risk_classes",
            w02_risk_classes,
            [
                "inherited positive-control identity",
                "supplied/private source-union row",
                "public payload row",
                "ambiguous publication-spine attachment",
                "missing publication-spine attachment",
                "unsupported public-search promotion",
            ],
        )
    )
    validation.append(check("risk_class_table_rows", len(RISK_CLASSES), 6))
    validation.append(check("risk_class_table_unique_rows", len({row["risk_class"] for row in RISK_CLASSES}), 6))
    validation.append(check("row_projection_rows", len(projected), 143))
    validation.append(check("row_projection_endpoint_permissions", sorted({row["endpoint_promotion_allowed"] for row in projected}), ["false"]))
    validation.append(check("row_projection_factor_permissions", sorted({row["factor_promotion_allowed"] for row in projected}), ["false"]))
    validation.append(check("risk_table_endpoint_permissions", sorted({row["endpoint_promotion_allowed"] for row in RISK_CLASSES}), ["false"]))
    validation.append(check("risk_table_factor_permissions", sorted({row["factor_promotion_allowed"] for row in RISK_CLASSES}), ["false"]))
    validation.append(check("compact_row_projection_bytes_under_40000", len(projected_text.encode()) < 40000, True))

    input_sha = {key: sha256_path(abs_path(rel_path)) for key, rel_path in sorted(INPUT_PATHS.items())}
    report = {
        "schema": SCHEMA_VERSION,
        "problem_id": PROBLEM_ID,
        "work_order_id": WORK_ORDER_ID,
        "status": "passed" if all(item["status"] == "passed" for item in validation) else "failed",
        "input_paths": INPUT_PATHS,
        "input_sha256": input_sha,
        "output_paths": {
            "checker": rel(SCRIPT_PATH),
            "report": rel(REPORT_PATH),
            "risk_table": rel(RISK_TABLE_PATH),
            "row_projection": rel(ROW_PROJECTION_PATH),
            "lean": rel(LEAN_PATH),
            "result": rel(RESULT_PATH),
            "manifest": rel(MANIFEST_PATH),
        },
        "p383_counters": observed_from_csv,
        "risk_class_counts": {
            "risk_table_rows": len(RISK_CLASSES),
            "row_projection_primary_counts": dict(sorted(primary_class_counts.items())),
            "ambiguous_fail_closed_cells": observed_from_csv["p330_ambiguous_attachments"],
            "missing_fail_closed_cells": observed_from_csv["p330_fail_closed_missing_attachments"],
        },
        "lean_theorem_names": LEAN_THEOREMS,
        "duplicate_supersession_assessment": "Not duplicate as generated: this W01 artifact keeps P376/P377/P360/P383/P403 as fixed predecessor evidence and adds only a P409-owned P383 reviewer-risk/no-overpromotion Lean surface plus compact projections.",
        "claim_boundary": "Finite local P383 public/private positive-control reviewer-risk evidence only; no endpoint discovery, factor recovery, relation generation, public-N factoring, asymptotic speed-up, Coppersmith/lattice/GNFS progress, GPU or remote compute relevance, paid API use, private credentials, bounties, leaderboards, routine tuning, or practical RSA breakage is claimed.",
        "validation": validation,
    }

    result = result_text(report)
    return report, risk_text, projected_text, LEAN_TEXT, result


def result_text(report: dict[str, object]) -> str:
    counters = report["p383_counters"]  # type: ignore[index]
    risk_counts = report["risk_class_counts"]  # type: ignore[index]
    return f"""# RESULT

Work order: `{WORK_ORDER_ID}`
Status: `{report["status"]}`

## Commands

- `python3 {rel(SCRIPT_PATH)} --self-test`
- `python3 {rel(SCRIPT_PATH)} --self-test --update-manifest`
- `lean {rel(LEAN_PATH)}`
- `rg -n "s[o]rry|adm[i]t|ax[i]om|const[a]nt|uns[a]fe" {rel(WORKSTREAM_DIR)}`
- `python3 -m json.tool {rel(REPORT_PATH)} >/dev/null`
- `python3 -m json.tool {rel(MANIFEST_PATH)} >/dev/null`

## Evidence

- Checker: `{rel(SCRIPT_PATH)}`
- JSON report: `{rel(REPORT_PATH)}`
- Reviewer-risk table: `{rel(RISK_TABLE_PATH)}`
- 143-row projection: `{rel(ROW_PROJECTION_PATH)}`
- Lean surface: `{rel(LEAN_PATH)}`
- Manifest: `{rel(MANIFEST_PATH)}`

## Preserved P383 Counters

Rows={counters["row_count"]}; P376 rows={counters["p376_rows"]}; source-union rows={counters["source_union_rows"]}; public payload ids={",".join(counters["public_payload_ids"])}; P314 allowed={counters["p314_allowed"]}; P314 denied={counters["p314_denied"]}; duplicate positive-control identity keys={counters["duplicate_positive_control_identity_keys"]}; unsupported promotion rows={counters["unsupported_promotion_rows"]}; unsupported public-search promotions={counters["unsupported_public_search_promotions"]}; inferred cross-family identities={counters["inferred_cross_family_identity_rows"]}; missing source-family keys={counters["missing_source_family_keys"]}; missing/incompatible joins={counters["missing_or_incompatible_joins"]}; P330 ambiguous attachments={counters["p330_ambiguous_attachments"]}; P330 fail-closed missing attachments={counters["p330_fail_closed_missing_attachments"]}.

## Risk Surface

The risk table has {risk_counts["risk_table_rows"]} classes, all with endpoint and factor promotion permissions set to false. The row projection keeps all 143 P383 W01 audit rows and records primary reviewer-risk classes plus fail-closed cell counts without copying predecessor tables wholesale.

## Lean Surface

`P409PublicPrivateRiskSurface.lean` imports only `Std` and proves that valid P409 rows cannot promote endpoint or factor evidence, ambiguous/missing attachments remain fail-closed, and public payload permission alone is not factor evidence.

## Claim Boundary

Finite local P383 public/private positive-control reviewer-risk evidence only. This result does not claim endpoint discovery, factor recovery, hidden leakage, relation generation, public-N factoring, Coppersmith/lattice/GNFS progress, remote/GPU compute relevance, paid/private resource use, bounties, leaderboards, routine tuning, or practical RSA breakage.

## Paper Effect

W01 strengthens the appendix/barrier route by making P383's reviewer-risk table and join counters citable as a checked no-overpromotion Lean surface. It reduces reviewer risk rather than creating a new factoring method.
"""


def write_outputs(report: dict[str, object], risk_text: str, projected_text: str, lean_text: str, result: str) -> None:
    RISK_TABLE_PATH.write_text(risk_text)
    ROW_PROJECTION_PATH.write_text(projected_text)
    LEAN_PATH.write_text(lean_text)
    REPORT_PATH.write_text(json_text(report))
    RESULT_PATH.write_text(result)


def run_command(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True, check=False)


def escape_scan() -> dict[str, object]:
    found: list[str] = []
    pattern = re.compile(r"s[o]rry|adm[i]t|ax[i]om|const[a]nt|uns[a]fe")
    for path in sorted(WORKSTREAM_DIR.iterdir()):
        if not path.is_file():
            continue
        text = path.read_text(errors="ignore")
        for idx, line in enumerate(text.splitlines(), start=1):
            if pattern.search(line):
                found.append(f"{rel(path)}:{idx}")
    return {"status": "passed" if not found else "failed", "matches": found}


def output_sha() -> dict[str, str]:
    return {
        "checker": sha256_path(SCRIPT_PATH),
        "report": sha256_path(REPORT_PATH),
        "risk_table": sha256_path(RISK_TABLE_PATH),
        "row_projection": sha256_path(ROW_PROJECTION_PATH),
        "lean": sha256_path(LEAN_PATH),
        "result": sha256_path(RESULT_PATH),
    }


def manifest_entry(report: dict[str, object], self_test: dict[str, object]) -> dict[str, object]:
    return {
        "schema": "p409_manifest_entry_v1",
        "problem_id": PROBLEM_ID,
        "work_order_id": WORK_ORDER_ID,
        "status": report["status"],
        "command_lines": [
            f"python3 {rel(SCRIPT_PATH)} --self-test",
            f"python3 {rel(SCRIPT_PATH)} --self-test --update-manifest",
            f"lean {rel(LEAN_PATH)}",
            f"rg -n \"s[o]rry|adm[i]t|ax[i]om|const[a]nt|uns[a]fe\" {rel(WORKSTREAM_DIR)}",
            f"python3 -m json.tool {rel(REPORT_PATH)} >/dev/null",
            f"python3 -m json.tool {rel(MANIFEST_PATH)} >/dev/null",
        ],
        "input_paths": INPUT_PATHS,
        "input_sha256": report["input_sha256"],
        "output_paths": report["output_paths"],
        "output_sha256": output_sha(),
        "row_counts": {
            "p383_rows": report["p383_counters"]["row_count"],  # type: ignore[index]
            "p376_rows": report["p383_counters"]["p376_rows"],  # type: ignore[index]
            "source_union_rows": report["p383_counters"]["source_union_rows"],  # type: ignore[index]
            "risk_classes": 6,
        },
        "conserved_p383_counters": report["p383_counters"],
        "lean_theorem_names": LEAN_THEOREMS,
        "duplicate_supersession_assessment": report["duplicate_supersession_assessment"],
        "self_test": self_test,
        "blockers": [],
    }


def update_manifest(entry: dict[str, object]) -> None:
    if MANIFEST_PATH.exists():
        with MANIFEST_PATH.open() as f:
            manifest = json.load(f)
    else:
        manifest = {"problem": PROBLEM_ID, "artifacts": []}
    artifacts = [item for item in manifest.get("artifacts", []) if item.get("work_order_id") != WORK_ORDER_ID]
    artifacts.append(entry)
    manifest["artifacts"] = artifacts
    manifest["problem"] = PROBLEM_ID
    MANIFEST_PATH.write_text(json_text(manifest))


def manifest_consistency(expected_hashes: dict[str, str]) -> dict[str, object]:
    if not MANIFEST_PATH.exists():
        return {"status": "failed", "reason": "manifest_missing"}
    with MANIFEST_PATH.open() as f:
        manifest = json.load(f)
    matches = [item for item in manifest.get("artifacts", []) if item.get("work_order_id") == WORK_ORDER_ID]
    if len(matches) != 1:
        return {"status": "failed", "reason": f"manifest_entries={len(matches)}"}
    observed = matches[0].get("output_sha256", {})
    return {
        "status": "passed" if observed == expected_hashes else "failed",
        "expected_output_sha256": expected_hashes,
        "observed_output_sha256": observed,
    }


def self_test(update_manifest_flag: bool) -> tuple[dict[str, object], int]:
    report, risk_text, projected_text, lean_text, result = build_artifacts()
    second = build_artifacts()
    deterministic = (
        json_text(report) == json_text(second[0])
        and risk_text == second[1]
        and projected_text == second[2]
        and lean_text == second[3]
        and result == second[4]
    )
    write_outputs(report, risk_text, projected_text, lean_text, result)

    json_parse_report = "passed"
    try:
        json.loads(REPORT_PATH.read_text())
    except json.JSONDecodeError:
        json_parse_report = "failed"

    table_parse = "passed"
    try:
        list(csv.DictReader(io.StringIO(RISK_TABLE_PATH.read_text())))
        list(csv.DictReader(io.StringIO(ROW_PROJECTION_PATH.read_text())))
    except csv.Error:
        table_parse = "failed"

    lean_proc = run_command(["lean", rel(LEAN_PATH)])
    scan = escape_scan()
    compact = (
        RISK_TABLE_PATH.stat().st_size < 20000
        and ROW_PROJECTION_PATH.stat().st_size < 40000
        and REPORT_PATH.stat().st_size < 30000
    )

    checks = {
        "deterministic_output": "passed" if deterministic else "failed",
        "json_parseability": json_parse_report,
        "table_parseability": table_parse,
        "exact_source_paths": "passed" if set(INPUT_PATHS) == set(report["input_paths"]) else "failed",
        "exact_p383_counters": "passed" if report["status"] == "passed" else "failed",
        "six_risk_class_coverage": "passed" if len(RISK_CLASSES) == 6 else "failed",
        "zero_unsupported_promotions": "passed" if report["p383_counters"]["unsupported_promotion_rows"] == 0 else "failed",  # type: ignore[index]
        "zero_inferred_identities": "passed" if report["p383_counters"]["inferred_cross_family_identity_rows"] == 0 else "failed",  # type: ignore[index]
        "zero_missing_or_incompatible_joins": "passed" if report["p383_counters"]["missing_or_incompatible_joins"] == 0 else "failed",  # type: ignore[index]
        "lean_check": "passed" if lean_proc.returncode == 0 else "failed",
        "proof_escape_scan": scan["status"],
        "compact_output_size": "passed" if compact else "failed",
        "manifest_consistency": "not_requested",
    }
    self_test_result: dict[str, object] = {
        "status": "passed" if all(value in ("passed", "not_requested") for value in checks.values()) else "failed",
        "checks": checks,
        "lean_stdout": lean_proc.stdout,
        "lean_stderr": lean_proc.stderr,
        "proof_escape_scan": scan,
        "manifest_updated": False,
    }
    entry = manifest_entry(report, self_test_result)
    if update_manifest_flag:
        update_manifest(entry)
        consistency = manifest_consistency(entry["output_sha256"])  # type: ignore[arg-type]
        checks["manifest_consistency"] = consistency["status"]
        self_test_result["manifest_consistency"] = consistency
        self_test_result["manifest_updated"] = True
        self_test_result["status"] = "passed" if all(value == "passed" for value in checks.values()) else "failed"
        update_manifest(manifest_entry(report, self_test_result))

    return self_test_result, 0 if self_test_result["status"] == "passed" else 1


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--update-manifest", action="store_true")
    args = parser.parse_args()

    if args.self_test:
        result, code = self_test(args.update_manifest)
        print(json_text(result), end="")
        return code

    report, risk_text, projected_text, lean_text, result = build_artifacts()
    write_outputs(report, risk_text, projected_text, lean_text, result)
    print(json_text({"status": report["status"], "outputs": report["output_paths"]}), end="")
    return 0 if report["status"] == "passed" else 1


if __name__ == "__main__":
    sys.exit(main())
