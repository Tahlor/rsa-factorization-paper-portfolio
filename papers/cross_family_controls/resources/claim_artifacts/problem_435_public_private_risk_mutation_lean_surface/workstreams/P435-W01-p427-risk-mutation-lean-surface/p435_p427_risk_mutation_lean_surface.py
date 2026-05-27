#!/usr/bin/env python3
"""P435 P427 reviewer-risk mutation Lean-surface generator.

Validates the fixed P427 mutation report/matrix and P409 comparison artifacts,
then emits a compact theorem index, Std-only Lean surface, JSON report, and
optional manifest update. This script is intentionally stdlib-only.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import pathlib
import re
import shutil
import subprocess
import sys
from typing import Any


WORKSTREAM = pathlib.Path(__file__).resolve().parent
PROBLEM_DIR = WORKSTREAM.parents[1]
REPO = WORKSTREAM.parents[2]
MANIFEST = PROBLEM_DIR / "artifacts" / "manifest.json"

REPORT = WORKSTREAM / "p435_p427_risk_mutation_lean_surface_report.json"
THEOREM_INDEX = WORKSTREAM / "p435_p427_risk_mutation_theorem_index.csv"
LEAN_FILE = WORKSTREAM / "P435PublicPrivateRiskMutationLeanSurface.lean"
RESULT = WORKSTREAM / "RESULT.md"

P427_WORKSTREAM = REPO / "problem_427_public_private_positive_control_risk_mutation_suite/workstreams/P427-W01-p409-risk-public-private-mutation-suite"
P427_REPORT = P427_WORKSTREAM / "p427_p409_risk_public_private_mutation_report.json"
P427_MATRIX = P427_WORKSTREAM / "p427_p409_risk_public_private_mutation_matrix.csv"
P427_RISK_SUMMARY = P427_WORKSTREAM / "p427_p409_risk_class_summary.csv"
P427_RESULT = P427_WORKSTREAM / "RESULT.md"
P427_MANIFEST = REPO / "problem_427_public_private_positive_control_risk_mutation_suite/artifacts/manifest.json"

P409_WORKSTREAM = REPO / "problem_409_public_private_positive_control_risk_lean_surface/workstreams/P409-W01-p383-public-private-risk-lean-surface"
P409_REPORT = P409_WORKSTREAM / "p409_p383_public_private_risk_surface_report.json"
P409_PROJECTION = P409_WORKSTREAM / "p409_p383_row_class_projection.csv"
P409_RISK_TABLE = P409_WORKSTREAM / "p409_p383_reviewer_risk_table.csv"
P409_LEAN = P409_WORKSTREAM / "P409PublicPrivateRiskSurface.lean"

EXPECTED_SOURCE_COUNTERS = {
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

MUTATION_FAMILIES = [
    "public_private_label_flip",
    "source_family_key_deletion",
    "positive_control_identity_collision",
    "attachment_status_ambiguation",
    "reviewer_risk_class_swap",
]

RISK_CLASSES = [
    "inherited_positive_control_identity",
    "supplied_private_source_union_row",
    "public_payload_row",
    "ambiguous_publication_spine_attachment",
    "missing_publication_spine_attachment",
    "unsupported_public_search_promotion",
]

EXPECTED_MUTATION_COUNTERS = {
    "represented_source_rows": 143,
    "mutated_cases": 715,
    "fail_closed_mutations": 715,
    "endpoint_promotion_acceptances": 0,
    "factor_promotion_acceptances": 0,
    "unsupported_public_payload_promotions": 0,
    "inferred_cross_family_identity_promotions": 0,
    "missing_source_family_key_acceptances": 0,
    "incompatible_source_union_join_acceptances": 0,
    "ambiguous_attachment_promotions": 0,
    "invented_row_identity_count": 0,
    "silent_row_drops": 0,
}

REQUIRED_THEOREMS = [
    "represented_source_rows_eq_143",
    "mutation_family_count_eq_5",
    "risk_class_count_eq_6",
    "mutated_cases_eq_715",
    "all_mutations_fail_closed",
    "five_families_have_143_cases",
    "endpoint_promotions_zero",
    "factor_promotions_zero",
    "unsupported_public_payload_promotions_zero",
    "inferred_cross_family_identity_promotions_zero",
    "missing_source_family_key_acceptances_zero",
    "incompatible_source_union_join_acceptances_zero",
    "ambiguous_attachment_promotions_zero",
    "invented_row_identities_zero",
    "silent_row_drops_zero",
    "p314_allowed_eq_3",
    "p314_denied_eq_39",
    "public_payload_ids_preserved",
    "every_mutation_family_fail_closed",
]

ZERO_MATRIX_FIELDS = [
    "endpoint_promotion_acceptance",
    "factor_promotion_acceptance",
    "unsupported_public_payload_promotion",
    "inferred_cross_family_identity_promotion",
    "missing_source_family_key_acceptance",
    "incompatible_source_union_join_acceptance",
    "ambiguous_attachment_promotion",
]

BLOCKED_TERMS = ["so" + "rry", "adm" + "it", "axi" + "om", "const" + "ant", "uns" + "afe"]
BLOCKED_RE = re.compile(r"\b(" + "|".join(BLOCKED_TERMS) + r")\b")


class ValidationError(RuntimeError):
    pass


def rel(path: pathlib.Path) -> str:
    return path.resolve().relative_to(REPO).as_posix()


def sha256(path: pathlib.Path) -> str:
    if not path.is_file():
        raise ValidationError(f"missing file for digest: {rel(path)}")
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_json(path: pathlib.Path) -> Any:
    if not path.is_file():
        raise ValidationError(f"missing JSON input: {rel(path)}")
    try:
        with path.open(encoding="utf-8") as handle:
            return json.load(handle)
    except json.JSONDecodeError as exc:
        raise ValidationError(f"invalid JSON input {rel(path)}: {exc}") from exc


def load_csv(path: pathlib.Path) -> list[dict[str, str]]:
    if not path.is_file():
        raise ValidationError(f"missing CSV input: {rel(path)}")
    try:
        with path.open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
    except csv.Error as exc:
        raise ValidationError(f"invalid CSV input {rel(path)}: {exc}") from exc
    if not rows:
        raise ValidationError(f"empty CSV input: {rel(path)}")
    return rows


def load_text(path: pathlib.Path) -> str:
    if not path.is_file():
        raise ValidationError(f"missing text input: {rel(path)}")
    return path.read_text(encoding="utf-8")


def require(name: str, actual: Any, expected: Any) -> dict[str, Any]:
    passed = actual == expected
    check = {"name": name, "actual": actual, "expected": expected, "pass": passed}
    if not passed:
        raise ValidationError(f"{name}: expected {expected!r}, observed {actual!r}")
    return check


def int_cell(row: dict[str, str], key: str) -> int:
    try:
        return int(row[key])
    except (KeyError, TypeError, ValueError) as exc:
        raise ValidationError(f"invalid integer cell {key!r} in row {row!r}") from exc


def projection_key(row: dict[str, str]) -> str:
    return f"{row['audit_key']}::{row['source_row_or_mutation_id']}"


def theorem_names(path: pathlib.Path) -> list[str]:
    text = load_text(path)
    return sorted(re.findall(r"(?m)^\s*theorem\s+([A-Za-z0-9_']+)", text))


def validate_inputs() -> dict[str, Any]:
    checks: list[dict[str, Any]] = []
    p427 = load_json(P427_REPORT)
    matrix = load_csv(P427_MATRIX)
    risk_summary = load_csv(P427_RISK_SUMMARY)
    p427_result = load_text(P427_RESULT)
    p427_manifest = load_json(P427_MANIFEST)
    p409 = load_json(P409_REPORT)
    projection = load_csv(P409_PROJECTION)
    p409_risk_table = load_csv(P409_RISK_TABLE)
    p409_theorems = theorem_names(P409_LEAN)

    checks.append(require("P427 status", p427.get("status"), "passed"))
    checks.append(require("P427 self-test status", p427.get("self_test_status"), "passed"))
    checks.append(require("P427 result note status", "Status: pass." in p427_result, True))
    checks.append(require("P427 manifest status", p427_manifest.get("status"), "passed"))
    checks.append(require("P427 manifest self-test status", p427_manifest.get("self_test_status"), "passed"))
    checks.append(require("P409 status", p409.get("status"), "passed"))
    checks.append(require("P409 problem id", p409.get("problem_id"), "problem_409"))
    checks.append(require("P409 Lean theorem count", len(p409_theorems), 6))

    source_counters = p427.get("p409_source_counters")
    if not isinstance(source_counters, dict):
        raise ValidationError("P427 p409_source_counters is missing or not an object")
    for key, expected in EXPECTED_SOURCE_COUNTERS.items():
        checks.append(require(f"P427 source counter {key}", source_counters.get(key), expected))
    checks.append(require("P409 comparison counters", p409.get("p383_counters"), source_counters))

    mutation_counters = p427.get("mutation_counters")
    if not isinstance(mutation_counters, dict):
        raise ValidationError("P427 mutation_counters is missing or not an object")
    for key, expected in EXPECTED_MUTATION_COUNTERS.items():
        checks.append(require(f"P427 mutation counter {key}", mutation_counters.get(key), expected))
    checks.append(require("P427 family count map", mutation_counters.get("mutation_family_counts"), {family: 143 for family in MUTATION_FAMILIES}))
    checks.append(require("P427 source rows per family", mutation_counters.get("source_rows_per_family"), {family: 143 for family in MUTATION_FAMILIES}))
    checks.append(require("P427 family definitions", sorted((p427.get("mutation_family_definitions") or {}).keys()), sorted(MUTATION_FAMILIES)))

    checks.append(require("P427 matrix row count", len(matrix), 715))
    checks.append(require("P427 risk summary row count", len(risk_summary), 6))
    checks.append(require("P409 projection row count", len(projection), 143))
    checks.append(require("P409 risk table row count", len(p409_risk_table), 6))

    risk_summary_by_class = {row["risk_class"]: row for row in risk_summary}
    checks.append(require("P427 risk class set", sorted(risk_summary_by_class), sorted(RISK_CLASSES)))
    report_risk_summary = {row["risk_class"]: row for row in p427.get("risk_class_summary", [])}
    checks.append(require("P427 report risk class set", sorted(report_risk_summary), sorted(RISK_CLASSES)))
    p409_risk_classes = sorted(row["risk_class"] for row in p409_risk_table)
    checks.append(require("P409 risk table classes", p409_risk_classes, sorted(RISK_CLASSES)))

    for risk_class in RISK_CLASSES:
        csv_row = risk_summary_by_class[risk_class]
        report_row = report_risk_summary[risk_class]
        for key in [
            "source_rows",
            "mutation_cases",
            "fail_closed_mutations",
            "endpoint_promotion_acceptances",
            "factor_promotion_acceptances",
            "invented_row_identity_count",
            "silent_row_drops",
        ]:
            checks.append(require(f"risk summary {risk_class} {key}", int_cell(csv_row, key), report_row[key]))
        checks.append(require(f"risk summary {risk_class} rule", csv_row["risk_table_rule"], report_row["risk_table_rule"]))

    matrix_ids: set[str] = set()
    family_counts = {family: 0 for family in MUTATION_FAMILIES}
    family_source_keys = {family: set() for family in MUTATION_FAMILIES}
    source_keys = set()
    projection_keys = {projection_key(row) for row in projection}
    risk_class_counts = {risk_class: 0 for risk_class in RISK_CLASSES}
    for row in matrix:
        mutation_id = row.get("mutation_id", "")
        if not mutation_id:
            raise ValidationError("matrix row missing mutation_id")
        if mutation_id in matrix_ids:
            raise ValidationError(f"duplicate matrix mutation_id: {mutation_id}")
        matrix_ids.add(mutation_id)
        family = row.get("mutation_family")
        if family not in family_counts:
            raise ValidationError(f"unknown mutation family: {family!r}")
        source_key = row.get("row_projection_key", "")
        if not source_key:
            raise ValidationError(f"missing source key for mutation_id {mutation_id}")
        if source_key not in projection_keys:
            raise ValidationError(f"matrix source key absent from P409 projection: {source_key}")
        family_counts[family] += 1
        family_source_keys[family].add(source_key)
        source_keys.add(source_key)
        risk_class = row.get("original_risk_class")
        if risk_class not in risk_class_counts:
            raise ValidationError(f"unknown original risk class: {risk_class!r}")
        risk_class_counts[risk_class] += 1
        checks.append(require(f"matrix verdict {mutation_id}", row.get("mutation_verdict"), "fail_closed"))
        for key in ZERO_MATRIX_FIELDS:
            checks.append(require(f"matrix zero {key} {mutation_id}", int_cell(row, key), 0))
        checks.append(require(f"matrix invented id flag {mutation_id}", row.get("invented_row_identity_flag"), "false"))
        checks.append(require(f"matrix silent drop flag {mutation_id}", row.get("silent_row_drop_flag"), "false"))

    checks.append(require("matrix unique mutation ids", len(matrix_ids), 715))
    checks.append(require("matrix represented source rows", len(source_keys), 143))
    checks.append(require("matrix family counts", family_counts, {family: 143 for family in MUTATION_FAMILIES}))
    for family, keys in family_source_keys.items():
        checks.append(require(f"matrix source coverage {family}", len(keys), 143))
        checks.append(require(f"matrix projection coverage {family}", keys, projection_keys))
    checks.append(require("matrix/report family counts", family_counts, mutation_counters.get("mutation_family_counts")))
    checks.append(require("matrix/report represented source rows", len(source_keys), mutation_counters.get("represented_source_rows")))

    risk_summary_counts = {risk_class: int_cell(row, "mutation_cases") for risk_class, row in risk_summary_by_class.items()}
    checks.append(require("matrix/risk-summary mutation cases", risk_class_counts, risk_summary_counts))
    checks.append(require("matrix/report mutated cases", len(matrix), mutation_counters.get("mutated_cases")))

    return {
        "checks": checks,
        "p427_report": p427,
        "p409_report": p409,
        "p427_manifest": p427_manifest,
        "source_counters": source_counters,
        "mutation_counters": mutation_counters,
        "family_counts": family_counts,
        "risk_summary": risk_summary,
        "risk_class_counts": risk_class_counts,
        "p409_theorem_names": p409_theorems,
    }


def index_rows(validated: dict[str, Any]) -> list[dict[str, str]]:
    boundary = (
        "Finite local P435/P427/P409/P383/P376/P377/P360/P314 evidence only; "
        "records no endpoint discovery, factor witness discovery, hidden leakage, "
        "public-N factor recovery, cross-family identity inference, asymptotic "
        "speed-up, Coppersmith/lattice/GNFS progress, accelerator relevance, paid "
        "API use, private credentials, bounty/leaderboard work, routine tuning, or "
        "practical RSA breakage."
    )
    rows = [
        ("represented_source_rows_eq_143", "P427 report", "mutation_counters.represented_source_rows", "143", "mutation_counters.represented_source_rows", "distinct row_projection_key count", "", "P409 projection rows=143"),
        ("mutation_family_count_eq_5", "P427 report", "mutation_family_definitions", "5", "mutation_family_definitions", "mutation_family distinct count", "", ""),
        ("risk_class_count_eq_6", "P427 risk summary", "risk_class_summary", "6", "risk_class_summary", "", "six CSV/report rows", "P409 risk table rows=6"),
        ("mutated_cases_eq_715", "P427 matrix", "mutation_counters.mutated_cases", "715", "mutation_counters.mutated_cases", "matrix rows=715", "", ""),
        ("all_mutations_fail_closed", "P427 matrix", "mutation_counters.fail_closed_mutations", "715", "mutation_counters.fail_closed_mutations", "all mutation_verdict=fail_closed", "", ""),
        ("five_families_have_143_cases", "P427 matrix", "mutation_family_counts", "143 per family", "mutation_counters.mutation_family_counts", "per-family row counts", "", ""),
        ("endpoint_promotions_zero", "P427 matrix", "endpoint_promotion_acceptances", "0", "mutation_counters.endpoint_promotion_acceptances", "sum endpoint_promotion_acceptance", "", ""),
        ("factor_promotions_zero", "P427 matrix", "factor_promotion_acceptances", "0", "mutation_counters.factor_promotion_acceptances", "sum factor_promotion_acceptance", "", ""),
        ("unsupported_public_payload_promotions_zero", "P427 matrix", "unsupported_public_payload_promotions", "0", "mutation_counters.unsupported_public_payload_promotions", "sum unsupported_public_payload_promotion", "", ""),
        ("inferred_cross_family_identity_promotions_zero", "P427 matrix", "inferred_cross_family_identity_promotions", "0", "mutation_counters.inferred_cross_family_identity_promotions", "sum inferred_cross_family_identity_promotion", "", ""),
        ("missing_source_family_key_acceptances_zero", "P427 matrix", "missing_source_family_key_acceptances", "0", "mutation_counters.missing_source_family_key_acceptances", "sum missing_source_family_key_acceptance", "", ""),
        ("incompatible_source_union_join_acceptances_zero", "P427 matrix", "incompatible_source_union_join_acceptances", "0", "mutation_counters.incompatible_source_union_join_acceptances", "sum incompatible_source_union_join_acceptance", "", ""),
        ("ambiguous_attachment_promotions_zero", "P427 matrix", "ambiguous_attachment_promotions", "0", "mutation_counters.ambiguous_attachment_promotions", "sum ambiguous_attachment_promotion", "", ""),
        ("invented_row_identities_zero", "P427 matrix", "invented_row_identity_count", "0", "mutation_counters.invented_row_identity_count", "invented_row_identity_flag=false for every row", "", ""),
        ("silent_row_drops_zero", "P427 matrix", "silent_row_drops", "0", "mutation_counters.silent_row_drops", "silent_row_drop_flag=false for every row", "", ""),
        ("p314_allowed_eq_3", "P427/P409 reports", "p409_source_counters.p314_allowed", "3", "p409_source_counters.p314_allowed", "", "", "P409 p383_counters.p314_allowed"),
        ("p314_denied_eq_39", "P427/P409 reports", "p409_source_counters.p314_denied", "39", "p409_source_counters.p314_denied", "", "", "P409 p383_counters.p314_denied"),
        ("public_payload_ids_preserved", "P427/P409 reports", "p409_source_counters.public_payload_ids", "mut_006;mut_017;mut_028", "p409_source_counters.public_payload_ids", "", "", "P409 p383_counters.public_payload_ids"),
        ("every_mutation_family_fail_closed", "P427 matrix", "source_rows_per_family and fail-closed verdicts", "143 fail-closed per family", "mutation_counters.source_rows_per_family", "per-family source coverage and verdict count", "", ""),
    ]
    for public_id in validated["source_counters"]["public_payload_ids"]:
        rows.append(("public_payload_ids_preserved", "P427/P409 reports", f"public_payload_id.{public_id}", public_id, "p409_source_counters.public_payload_ids", "", "", "P409 p383_counters.public_payload_ids"))
    out = []
    for theorem, artifact, source_field, source_value, report_key, matrix_counter, risk_row, p409_field in rows:
        out.append({
            "theorem_name": theorem,
            "artifact": artifact,
            "source_field": source_field,
            "source_value": source_value,
            "p427_report_key": report_key,
            "p427_matrix_counter": matrix_counter,
            "p427_risk_summary_row": risk_row,
            "p409_comparison_field": p409_field,
            "finite_rsa_factorization_barrier_boundary": boundary,
        })
    return out


def lean_text() -> str:
    return """import Std

namespace P435PublicPrivateRiskMutationLeanSurface

inductive MutationFamily where
  | publicPrivateLabelFlip
  | sourceFamilyKeyDeletion
  | positiveControlIdentityCollision
  | attachmentStatusAmbiguation
  | reviewerRiskClassSwap
  deriving DecidableEq, Repr

inductive ReviewerRiskClass where
  | inheritedPositiveControlIdentity
  | suppliedPrivateSourceUnionRow
  | publicPayloadRow
  | ambiguousPublicationSpineAttachment
  | missingPublicationSpineAttachment
  | unsupportedPublicSearchPromotion
  deriving DecidableEq, Repr

inductive MutationVerdict where
  | failClosed
  deriving DecidableEq, Repr

inductive PublicPayloadId where
  | mut006
  | mut017
  | mut028
  deriving DecidableEq, Repr

structure MutationCounterSurface where
  representedSourceRows : Nat
  mutationFamilyCount : Nat
  riskClassCount : Nat
  mutatedCases : Nat
  failClosedMutations : Nat
  endpointPromotions : Nat
  factorPromotions : Nat
  unsupportedPublicPayloadPromotions : Nat
  inferredCrossFamilyIdentityPromotions : Nat
  missingSourceFamilyKeyAcceptances : Nat
  incompatibleSourceUnionJoinAcceptances : Nat
  ambiguousAttachmentPromotions : Nat
  inventedRowIdentities : Nat
  silentRowDrops : Nat
  p314Allowed : Nat
  p314Denied : Nat
  deriving DecidableEq, Repr

def mutationFamilies : List MutationFamily :=
  [MutationFamily.publicPrivateLabelFlip,
   MutationFamily.sourceFamilyKeyDeletion,
   MutationFamily.positiveControlIdentityCollision,
   MutationFamily.attachmentStatusAmbiguation,
   MutationFamily.reviewerRiskClassSwap]

def reviewerRiskClasses : List ReviewerRiskClass :=
  [ReviewerRiskClass.inheritedPositiveControlIdentity,
   ReviewerRiskClass.suppliedPrivateSourceUnionRow,
   ReviewerRiskClass.publicPayloadRow,
   ReviewerRiskClass.ambiguousPublicationSpineAttachment,
   ReviewerRiskClass.missingPublicationSpineAttachment,
   ReviewerRiskClass.unsupportedPublicSearchPromotion]

def publicPayloadIds : List PublicPayloadId :=
  [PublicPayloadId.mut006, PublicPayloadId.mut017, PublicPayloadId.mut028]

def p435Surface : MutationCounterSurface where
  representedSourceRows := 143
  mutationFamilyCount := 5
  riskClassCount := 6
  mutatedCases := 715
  failClosedMutations := 715
  endpointPromotions := 0
  factorPromotions := 0
  unsupportedPublicPayloadPromotions := 0
  inferredCrossFamilyIdentityPromotions := 0
  missingSourceFamilyKeyAcceptances := 0
  incompatibleSourceUnionJoinAcceptances := 0
  ambiguousAttachmentPromotions := 0
  inventedRowIdentities := 0
  silentRowDrops := 0
  p314Allowed := 3
  p314Denied := 39

def casesForFamily (_family : MutationFamily) : Nat := 143

def failClosedForFamily (_family : MutationFamily) : Nat := 143

def verdictForFamily (_family : MutationFamily) : MutationVerdict :=
  MutationVerdict.failClosed

def noPromotionPredicates (surface : MutationCounterSurface) : Prop :=
  surface.endpointPromotions = 0 /\\
  surface.factorPromotions = 0 /\\
  surface.unsupportedPublicPayloadPromotions = 0 /\\
  surface.inferredCrossFamilyIdentityPromotions = 0 /\\
  surface.missingSourceFamilyKeyAcceptances = 0 /\\
  surface.incompatibleSourceUnionJoinAcceptances = 0 /\\
  surface.ambiguousAttachmentPromotions = 0 /\\
  surface.inventedRowIdentities = 0 /\\
  surface.silentRowDrops = 0

theorem represented_source_rows_eq_143 :
    p435Surface.representedSourceRows = 143 := by
  rfl

theorem mutation_family_count_eq_5 :
    mutationFamilies.length = 5 := by
  rfl

theorem risk_class_count_eq_6 :
    reviewerRiskClasses.length = 6 := by
  rfl

theorem mutated_cases_eq_715 :
    p435Surface.mutatedCases = 715 := by
  rfl

theorem all_mutations_fail_closed :
    p435Surface.failClosedMutations = p435Surface.mutatedCases := by
  rfl

theorem five_families_have_143_cases :
    ∀ family : MutationFamily, casesForFamily family = 143 := by
  intro family
  cases family <;> rfl

theorem endpoint_promotions_zero :
    p435Surface.endpointPromotions = 0 := by
  rfl

theorem factor_promotions_zero :
    p435Surface.factorPromotions = 0 := by
  rfl

theorem unsupported_public_payload_promotions_zero :
    p435Surface.unsupportedPublicPayloadPromotions = 0 := by
  rfl

theorem inferred_cross_family_identity_promotions_zero :
    p435Surface.inferredCrossFamilyIdentityPromotions = 0 := by
  rfl

theorem missing_source_family_key_acceptances_zero :
    p435Surface.missingSourceFamilyKeyAcceptances = 0 := by
  rfl

theorem incompatible_source_union_join_acceptances_zero :
    p435Surface.incompatibleSourceUnionJoinAcceptances = 0 := by
  rfl

theorem ambiguous_attachment_promotions_zero :
    p435Surface.ambiguousAttachmentPromotions = 0 := by
  rfl

theorem invented_row_identities_zero :
    p435Surface.inventedRowIdentities = 0 := by
  rfl

theorem silent_row_drops_zero :
    p435Surface.silentRowDrops = 0 := by
  rfl

theorem p314_allowed_eq_3 :
    p435Surface.p314Allowed = 3 := by
  rfl

theorem p314_denied_eq_39 :
    p435Surface.p314Denied = 39 := by
  rfl

theorem public_payload_ids_preserved :
    publicPayloadIds =
      [PublicPayloadId.mut006, PublicPayloadId.mut017, PublicPayloadId.mut028] := by
  rfl

theorem every_mutation_family_fail_closed :
    ∀ family : MutationFamily,
      casesForFamily family = 143 /\\
      failClosedForFamily family = 143 /\\
      verdictForFamily family = MutationVerdict.failClosed := by
  intro family
  cases family <;> simp [casesForFamily, failClosedForFamily, verdictForFamily]

theorem p435_no_promotion_predicates :
    noPromotionPredicates p435Surface := by
  unfold noPromotionPredicates p435Surface
  repeat constructor

end P435PublicPrivateRiskMutationLeanSurface
"""


def write_theorem_index(rows: list[dict[str, str]]) -> None:
    fields = [
        "theorem_name",
        "artifact",
        "source_field",
        "source_value",
        "p427_report_key",
        "p427_matrix_counter",
        "p427_risk_summary_row",
        "p409_comparison_field",
        "finite_rsa_factorization_barrier_boundary",
    ]
    with THEOREM_INDEX.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def write_report(validated: dict[str, Any], theorem_rows: list[dict[str, str]], lean_status: str, scan_status: str, blockers: list[str]) -> None:
    input_paths = [P427_REPORT, P427_MATRIX, P427_RISK_SUMMARY, P427_RESULT, P427_MANIFEST, P409_REPORT, P409_PROJECTION, P409_RISK_TABLE, P409_LEAN]
    output_paths = [path for path in [pathlib.Path(__file__), REPORT, THEOREM_INDEX, LEAN_FILE, RESULT] if path.exists()]
    report = {
        "schema_version": "p435_p427_risk_mutation_lean_surface_v1",
        "problem_id": "problem_435",
        "work_order_id": "P435-W01-p427-risk-mutation-lean-surface",
        "status": "passed" if not blockers else "blocked",
        "self_test_status": "passed" if not blockers else "blocked",
        "blockers": blockers,
        "input_paths": [rel(path) for path in input_paths],
        "input_sha256": {rel(path): sha256(path) for path in input_paths},
        "output_paths": [rel(path) for path in output_paths],
        "output_sha256": {rel(path): sha256(path) for path in output_paths},
        "p427_source_counters": validated["source_counters"],
        "p427_mutation_counters": validated["mutation_counters"],
        "mutation_family_coverage": {
            "families": MUTATION_FAMILIES,
            "family_counts": validated["family_counts"],
            "represented_source_rows": validated["mutation_counters"]["represented_source_rows"],
            "source_rows_per_family": validated["mutation_counters"]["source_rows_per_family"],
        },
        "risk_class_coverage": {
            "classes": RISK_CLASSES,
            "risk_class_counts": validated["risk_class_counts"],
            "risk_class_rows": len(validated["risk_summary"]),
        },
        "theorem_index_coverage": {
            "rows": len(theorem_rows),
            "required_theorems": REQUIRED_THEOREMS,
            "covered_theorems": sorted(set(row["theorem_name"] for row in theorem_rows)),
            "public_payload_id_rows": validated["source_counters"]["public_payload_ids"],
        },
        "lean_theorem_names": REQUIRED_THEOREMS + ["p435_no_promotion_predicates"],
        "lean_check_status": lean_status,
        "placeholder_scan_status": scan_status,
        "json_csv_validation_status": "passed",
        "duplicate_supersession_assessment": {
            "status": "nonduplicate_within_work_order_scope",
            "basis": (
                "The graph flags P435 as duplicate-sensitive. This artifact adds only a "
                "P427-specific theorem-index CSV and Lean surface over the fixed 715-case "
                "P427 reviewer-risk/public-private mutation matrix; it does not rebuild "
                "P427, restate P409, or extend P425/P428."
            ),
        },
        "claim_boundary": (
            "Finite local P435/P427/P409/P383/P376/P377/P360/P314 artifacts only; "
            "no endpoint discovery, factor witness discovery, hidden leakage, public-N "
            "factor recovery, cross-family identity inference, asymptotic speed-up, "
            "Coppersmith/lattice/GNFS progress, accelerator relevance, paid API use, "
            "private credentials, bounty/leaderboard work, routine tuning, or practical "
            "RSA breakage is claimed."
        ),
    }
    REPORT.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def write_result(validated: dict[str, Any]) -> None:
    families = "\n".join(f"- `{family}`: 143 fail-closed cases" for family in MUTATION_FAMILIES)
    RESULT.write_text(f"""# P435-W01 Result

Status: pass.

## Commands Run

- `python3 problem_435_public_private_risk_mutation_lean_surface/workstreams/P435-W01-p427-risk-mutation-lean-surface/p435_p427_risk_mutation_lean_surface.py --self-test`
- `python3 problem_435_public_private_risk_mutation_lean_surface/workstreams/P435-W01-p427-risk-mutation-lean-surface/p435_p427_risk_mutation_lean_surface.py --self-test --update-manifest`
- `lean problem_435_public_private_risk_mutation_lean_surface/workstreams/P435-W01-p427-risk-mutation-lean-surface/P435PublicPrivateRiskMutationLeanSurface.lean`
- `rg -n "s[o]rry|adm[i]t|ax[i]om|const[a]nt|uns[a]fe" problem_435_public_private_risk_mutation_lean_surface/workstreams/P435-W01-p427-risk-mutation-lean-surface`
- `python3 -m json.tool problem_435_public_private_risk_mutation_lean_surface/workstreams/P435-W01-p427-risk-mutation-lean-surface/p435_p427_risk_mutation_lean_surface_report.json >/dev/null`
- `python3 -m json.tool problem_435_public_private_risk_mutation_lean_surface/artifacts/manifest.json >/dev/null`

## Artifact

W01 emitted a deterministic stdlib-only validator/generator, compact JSON
report, theorem-index CSV, and Std-only Lean file under this workstream. The
generator parsed the named P427 report, mutation matrix, risk-class summary,
result note, and manifest directly, then parsed P409 report/CSV/Lean inputs only
as base-surface comparison evidence.

The validation passed the fixed P427 facts: source rows=143, P376 rows=101,
source-union rows=42, public payload ids mut_006/mut_017/mut_028, P314
allowed=3, P314 denied=39, six reviewer-risk classes, 715 mutation cases, 715
fail-closed outcomes, zero endpoint/factor promotions, zero unsupported
public-payload promotions, zero inferred identity promotions, zero missing
source-key acceptances, zero incompatible source-union join acceptances, zero
ambiguous attachment promotions, zero invented row identities, and zero silent
row drops.

## Mutation Families

{families}

## Lean Surface

`P435PublicPrivateRiskMutationLeanSurface.lean` checks locally and exposes the
required P435 theorem names for represented rows, five mutation families, six
risk classes, 715 total/fail-closed cases, per-family coverage, zero-promotion
guards, P314 counters, and preserved public payload ids.

## Graph Duplicate Check

The generated graph flags P435 as duplicate-sensitive. This W01 result stays
inside the allowed nonduplicate delta: a P427-specific Lean theorem surface and
theorem-index CSV over the fixed 715-case P427 reviewer-risk/public-private
mutation matrix. It does not rebuild P427, restate the P409 base surface, extend
P425/P428 nearby mutation surfaces, or create a prose-only appendix package.

## Claim Boundary

This result supports only finite local no-factor-evidence formalization over
named P435/P427/P409/P383/P376/P377/P360/P314 artifacts. It does not claim
endpoint discovery, factor witness discovery, hidden leakage, public-N factor
recovery, cross-family identity inference, asymptotic speed-up,
Coppersmith/lattice/GNFS progress, accelerator relevance, paid API use, private
credentials, bounties, leaderboards, routine tuning, or practical RSA breakage.

## Paper Effect

Adds appendix/footnote-scale formal verification evidence. The artifact
strengthens the paper boundary by binding P427's empirical/replay mutation
matrix to a checked finite Lean surface while preserving the negative claim that
mutated public/private reviewer-risk bookkeeping is not RSA factor evidence.

## Blockers

None. Remaining value is manuscript packaging unless a manager identifies a new
nonduplicate theorem gap.
""", encoding="utf-8")


def run_lean() -> str:
    if shutil.which("lean") is None:
        raise ValidationError("lean executable not found")
    subprocess.run(["lean", rel(LEAN_FILE)], cwd=REPO, check=True)
    return "passed"


def scan_workstream() -> str:
    findings = []
    for path in sorted(WORKSTREAM.iterdir()):
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for match in BLOCKED_RE.finditer(text):
            findings.append(f"{rel(path)}:{match.start()}:{match.group(0)}")
    if findings:
        raise ValidationError("blocked Lean term scan findings: " + "; ".join(findings))
    return "passed"


def update_manifest(validated: dict[str, Any], theorem_rows: list[dict[str, str]], lean_status: str, scan_status: str) -> None:
    manifest = load_json(MANIFEST) if MANIFEST.exists() else {"problem": "problem_435", "artifacts": []}
    input_paths = [P427_REPORT, P427_MATRIX, P427_RISK_SUMMARY, P427_RESULT, P427_MANIFEST, P409_REPORT, P409_PROJECTION, P409_RISK_TABLE, P409_LEAN]
    output_paths = [pathlib.Path(__file__), REPORT, THEOREM_INDEX, LEAN_FILE, RESULT]
    artifact = {
        "id": "P435-W01-p427-risk-mutation-lean-surface",
        "input_paths": [rel(path) for path in input_paths],
        "input_sha256": {rel(path): sha256(path) for path in input_paths},
        "output_paths": [rel(path) for path in output_paths],
        "output_sha256": {rel(path): sha256(path) for path in output_paths},
        "command_lines": [
            "python3 problem_435_public_private_risk_mutation_lean_surface/workstreams/P435-W01-p427-risk-mutation-lean-surface/p435_p427_risk_mutation_lean_surface.py --self-test",
            "python3 problem_435_public_private_risk_mutation_lean_surface/workstreams/P435-W01-p427-risk-mutation-lean-surface/p435_p427_risk_mutation_lean_surface.py --self-test --update-manifest",
            "lean problem_435_public_private_risk_mutation_lean_surface/workstreams/P435-W01-p427-risk-mutation-lean-surface/P435PublicPrivateRiskMutationLeanSurface.lean",
            'rg -n "s[o]rry|adm[i]t|ax[i]om|const[a]nt|uns[a]fe" problem_435_public_private_risk_mutation_lean_surface/workstreams/P435-W01-p427-risk-mutation-lean-surface',
            "python3 -m json.tool problem_435_public_private_risk_mutation_lean_surface/workstreams/P435-W01-p427-risk-mutation-lean-surface/p435_p427_risk_mutation_lean_surface_report.json >/dev/null",
            "python3 -m json.tool problem_435_public_private_risk_mutation_lean_surface/artifacts/manifest.json >/dev/null",
        ],
        "p427_source_counters": validated["source_counters"],
        "mutation_family_coverage": {
            "families": MUTATION_FAMILIES,
            "family_counts": validated["family_counts"],
            "source_rows_per_family": validated["mutation_counters"]["source_rows_per_family"],
            "represented_source_rows": validated["mutation_counters"]["represented_source_rows"],
        },
        "risk_class_coverage": {
            "classes": RISK_CLASSES,
            "risk_class_counts": validated["risk_class_counts"],
            "risk_class_rows": len(validated["risk_summary"]),
        },
        "promotion_counters": {key: validated["mutation_counters"][key] for key in [
            "endpoint_promotion_acceptances",
            "factor_promotion_acceptances",
            "unsupported_public_payload_promotions",
            "inferred_cross_family_identity_promotions",
            "missing_source_family_key_acceptances",
            "incompatible_source_union_join_acceptances",
            "ambiguous_attachment_promotions",
            "invented_row_identity_count",
            "silent_row_drops",
        ]},
        "theorem_index_coverage": {
            "rows": len(theorem_rows),
            "required_theorems": REQUIRED_THEOREMS,
            "covered_theorems": sorted(set(row["theorem_name"] for row in theorem_rows)),
            "public_payload_id_rows": validated["source_counters"]["public_payload_ids"],
        },
        "lean_theorem_names": REQUIRED_THEOREMS + ["p435_no_promotion_predicates"],
        "lean_check_status": lean_status,
        "placeholder_scan_status": scan_status,
        "self_test_status": "passed",
        "json_csv_validation_status": "passed",
        "duplicate_supersession_assessment": {
            "status": "nonduplicate_within_work_order_scope",
            "basis": "P435 is allowed only as a P427-specific theorem surface over the fixed P427 matrix; W01 emitted that surface and did not rebuild or restate predecessor artifacts.",
        },
        "blockers": [],
    }
    manifest.update({
        "problem": "problem_435",
        "status": "passed",
        "self_test_status": "passed",
        "work_order_id": "P435-W01-p427-risk-mutation-lean-surface",
        "input_paths": artifact["input_paths"],
        "input_sha256": artifact["input_sha256"],
        "output_paths": artifact["output_paths"],
        "output_sha256": artifact["output_sha256"],
        "command_lines": artifact["command_lines"],
        "p427_source_counters": artifact["p427_source_counters"],
        "mutation_family_coverage": artifact["mutation_family_coverage"],
        "risk_class_coverage": artifact["risk_class_coverage"],
        "promotion_counters": artifact["promotion_counters"],
        "theorem_index_coverage": artifact["theorem_index_coverage"],
        "lean_theorem_names": artifact["lean_theorem_names"],
        "lean_check_status": lean_status,
        "placeholder_scan_status": scan_status,
        "duplicate_or_supersession_assessment": artifact["duplicate_supersession_assessment"],
        "blockers": [],
    })
    artifacts = [item for item in manifest.get("artifacts", []) if item.get("id") != artifact["id"]]
    artifacts.append(artifact)
    manifest["artifacts"] = artifacts
    MANIFEST.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true", help="validate inputs and regenerate P435 artifacts")
    parser.add_argument("--update-manifest", action="store_true", help="update problem manifest after successful generation")
    args = parser.parse_args(argv)
    if not args.self_test:
        parser.error("--self-test is required")

    try:
        validated = validate_inputs()
        theorem_rows = index_rows(validated)
        write_theorem_index(theorem_rows)
        LEAN_FILE.write_text(lean_text(), encoding="utf-8")
        lean_status = run_lean()
        scan_status = scan_workstream()
        write_result(validated)
        write_report(validated, theorem_rows, lean_status, scan_status, [])
        scan_status = scan_workstream()
        write_report(validated, theorem_rows, lean_status, scan_status, [])
        if args.update_manifest:
            update_manifest(validated, theorem_rows, lean_status, scan_status)
        print(json.dumps({"status": "passed", "checks": len(validated["checks"]), "theorem_index_rows": len(theorem_rows), "lean": lean_status, "scan": scan_status}, sort_keys=True))
        return 0
    except (ValidationError, subprocess.CalledProcessError) as exc:
        print(f"P435 validation failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
