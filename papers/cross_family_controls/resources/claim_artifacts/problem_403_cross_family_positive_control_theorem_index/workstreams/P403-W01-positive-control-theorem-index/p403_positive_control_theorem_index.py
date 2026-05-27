#!/usr/bin/env python3
"""Build the P403 theorem/citation bridge over the P376 ledger."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path


WORK_ORDER_ID = "P403-W01-positive-control-theorem-index"
PROBLEM_ID = "problem_403"
SCHEMA_VERSION = "p403_positive_control_theorem_index_v1"

SCRIPT_PATH = Path(__file__).resolve()
WORKSTREAM_DIR = SCRIPT_PATH.parent
PROBLEM_DIR = WORKSTREAM_DIR.parents[1]
ROOT = WORKSTREAM_DIR.parents[2]

REPORT_PATH = WORKSTREAM_DIR / "p403_positive_control_theorem_index_report.json"
TABLE_PATH = WORKSTREAM_DIR / "p403_positive_control_theorem_index.csv"
LEAN_PATH = WORKSTREAM_DIR / "P403PositiveControlTheoremIndex.lean"
RESULT_PATH = WORKSTREAM_DIR / "RESULT.md"
MANIFEST_PATH = PROBLEM_DIR / "artifacts" / "manifest.json"

P376_REPORT = "problem_376_cross_family_endpoint_positive_control_ledger/workstreams/P376-W01-cross-family-positive-control-ledger/p376_cross_family_positive_control_ledger_report.json"
P376_TABLE = "problem_376_cross_family_endpoint_positive_control_ledger/workstreams/P376-W01-cross-family-positive-control-ledger/p376_cross_family_positive_control_ledger.csv"

INPUT_PATHS = {
    "p376_report": P376_REPORT,
    "p376_table": P376_TABLE,
    "p319_report": "problem_319_cross_family_endpoint_evidence_publication_spine/workstreams/P319-W01-publication-spine-index/p319_publication_spine_report.json",
    "p319_table": "problem_319_cross_family_endpoint_evidence_publication_spine/workstreams/P319-W01-publication-spine-index/p319_publication_spine_table.csv",
    "p330_report": "problem_330_cross_family_endpoint_publication_boundary_independent_replay/workstreams/P330-W01-cross-family-boundary-replay/p330_cross_family_boundary_replay_report.json",
    "p330_table": "problem_330_cross_family_endpoint_publication_boundary_independent_replay/workstreams/P330-W01-cross-family-boundary-replay/p330_cross_family_boundary_table.csv",
    "p360_report": "problem_360_factor_certificate_public_private_source_union_lean_surface/workstreams/P360-W01-lean-source-union-surface/p360_source_union_surface_report.json",
    "p360_table": "problem_360_factor_certificate_public_private_source_union_lean_surface/workstreams/P360-W01-lean-source-union-surface/p360_source_union_surface.csv",
    "p360_lean": "problem_360_factor_certificate_public_private_source_union_lean_surface/workstreams/P360-W01-lean-source-union-surface/P360SourceUnionSurface.lean",
    "p364_report": "problem_364_endpoint_positive_constructor_deletion_rollup_lean_surface/workstreams/P364-W01-endpoint-positive-constructor-deletion-rollup-lean-surface/p364_endpoint_positive_constructor_deletion_rollup_report.json",
    "p364_table": "problem_364_endpoint_positive_constructor_deletion_rollup_lean_surface/workstreams/P364-W01-endpoint-positive-constructor-deletion-rollup-lean-surface/p364_endpoint_positive_constructor_deletion_rollup_table.csv",
    "p371_report": "problem_371_supplied_bit_mixed_radix_source_boundary_lean_surface/workstreams/P371-W01-supplied-bit-mixed-radix-denial-surface/p371_denial_surface_report.json",
    "p371_table": "problem_371_supplied_bit_mixed_radix_source_boundary_lean_surface/workstreams/P371-W01-supplied-bit-mixed-radix-denial-surface/p371_endpoint_verdict_crosswalk.csv",
    "p371_lean": "problem_371_supplied_bit_mixed_radix_source_boundary_lean_surface/workstreams/P371-W01-supplied-bit-mixed-radix-denial-surface/p371_denial_surface.lean",
    "p372_report": "problem_372_prime_lattice_forbidden_label_independent_lean_surface/workstreams/P372-W01-forbidden-label-independent-lean-surface/p372_forbidden_label_independent_report.json",
    "p372_label_summary": "problem_372_prime_lattice_forbidden_label_independent_lean_surface/workstreams/P372-W01-forbidden-label-independent-lean-surface/p372_label_summary.csv",
    "p372_row_crosswalk": "problem_372_prime_lattice_forbidden_label_independent_lean_surface/workstreams/P372-W01-forbidden-label-independent-lean-surface/p372_row_id_crosswalk.csv",
    "p372_lean": "problem_372_prime_lattice_forbidden_label_independent_lean_surface/workstreams/P372-W01-forbidden-label-independent-lean-surface/p372_forbidden_label_independent_surface.lean",
}

EXPECTED_FAMILY_TOTALS = {
    "problem_319": {"positive": 25, "denied": 381},
    "problem_330": {"positive": 0, "denied": 0},
    "problem_360": {"positive": 3, "denied": 39},
    "problem_364": {"positive": 45, "denied": 875},
    "problem_371": {"positive": 90, "denied": 4929},
    "problem_372": {"positive": 7, "denied": 149},
}

P371_THEOREMS = {
    "endpoint_allowed_singleton_direct_divisibility": [
        "endpoint_permission_requires_singleton_direct_divisibility",
        "endpoint_permission_requires_payload_or_witness",
        "endpoint_permission_has_allowed_verdict",
    ],
    "endpoint_denied_source_only": [
        "endpoint_denied_source_only_class_denied",
        "public_source_only_denied",
        "independent_source_denied_denied",
    ],
    "endpoint_denied_positive_width": [
        "endpoint_denied_positive_width_class_denied",
        "positive_width_denied",
    ],
    "endpoint_denied_missing_payload": [
        "endpoint_denied_missing_payload_class_denied",
        "missing_payload_denied",
    ],
    "endpoint_denied_unsupported": [
        "endpoint_denied_unsupported_class_denied",
        "unsupported_endpoint_denied",
    ],
}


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
        writer.writerow({name: row.get(name, "") for name in fieldnames})
    return out.getvalue()


def json_text(obj: object) -> str:
    return json.dumps(obj, indent=2, sort_keys=True) + "\n"


def parse_key_value(source_row_or_class_key: str, key: str) -> str:
    for part in source_row_or_class_key.split(";"):
        part = part.strip()
        prefix = key + "="
        if part.startswith(prefix):
            return part[len(prefix) :]
    return ""


def source_class(source_row_or_class_key: str) -> str:
    return source_row_or_class_key.rsplit(":", 1)[-1] if ":" in source_row_or_class_key else source_row_or_class_key


def path_inventory() -> dict[str, dict[str, object]]:
    inventory: dict[str, dict[str, object]] = {}
    for key, rel_path in sorted(INPUT_PATHS.items()):
        path = abs_path(rel_path)
        inventory[key] = {
            "path": rel_path,
            "exists": path.exists(),
            "sha256": sha256_path(path) if path.exists() else None,
        }
    return inventory


def validate_p376(p376_report: dict, ledger_rows: list[dict[str, str]]) -> tuple[list[dict[str, object]], dict[str, object]]:
    checks: list[dict[str, object]] = []

    def add(name: str, observed: object, expected: object) -> None:
        checks.append({"name": name, "observed": observed, "expected": expected, "passed": observed == expected})

    ledger = p376_report["ledger"]
    add("p376_status", p376_report.get("status"), "passed")
    add("p376_schema_version", p376_report.get("schema_version"), "p376_cross_family_positive_control_ledger_v1")
    add("p376_report_row_count", ledger.get("row_count"), 101)
    add("p376_csv_row_count", len(ledger_rows), 101)
    add("p376_duplicate_positive_control_identity_keys", ledger.get("duplicate_positive_control_identity_keys"), [])
    add("p376_unsupported_promotion_rows", ledger.get("unsupported_promotion_rows"), [])
    fail_closed = ledger.get("fail_closed_join_counters", {})
    add("p376_inferred_cross_family_identities", fail_closed.get("cross_family_identities_inferred"), 0)
    add("p376_p319_fail_closed_gap_rows", fail_closed.get("p319_fail_closed_gap_rows"), 58)
    add("p376_p330_ambiguous_attachments", fail_closed.get("p330_ambiguous_attachments"), 8)
    add("p376_p330_fail_closed_missing_attachments", fail_closed.get("p330_fail_closed_missing_attachments"), 104)
    add("p376_p371_allowed_rows", ledger.get("conserved_totals", {}).get("p371_allowed_rows"), 90)
    add("p376_p372_finite_positive_controls", ledger.get("conserved_totals", {}).get("p372_finite_positive_controls"), 7)

    pos = defaultdict(int)
    denied = defaultdict(int)
    for row in ledger_rows:
        pos[row["source_problem"]] += int(row["positive_control_count"])
        denied[row["source_problem"]] += int(row["denied_count"])
        add(f"ledger_row_zero_unsupported_promotions:{row['family_id']}", row["unsupported_promotion_flag"], "false")
    for family, totals in sorted(EXPECTED_FAMILY_TOTALS.items()):
        add(f"family_positive_total:{family}", pos[family], totals["positive"])
        add(f"family_denied_total:{family}", denied[family], totals["denied"])

    expected_sha = p376_report.get("input_sha256", {})
    actual_paths = path_inventory()
    drift = []
    for key, expected in expected_sha.items():
        if key in actual_paths and actual_paths[key]["sha256"] != expected:
            drift.append(key)
    add("p376_input_source_path_drift", drift, [])

    summary = {
        "row_count": len(ledger_rows),
        "family_totals": {family: {"positive": pos[family], "denied": denied[family]} for family in sorted(EXPECTED_FAMILY_TOTALS)},
        "fail_closed_join_counters": fail_closed,
        "source_path_drift": drift,
    }
    return checks, summary


def build_lookups() -> dict[str, object]:
    p319_report = load_json(INPUT_PATHS["p319_report"])
    p330_table = load_csv(INPUT_PATHS["p330_table"])
    p360_report = load_json(INPUT_PATHS["p360_report"])
    p364_table = load_csv(INPUT_PATHS["p364_table"])
    p371_report = load_json(INPUT_PATHS["p371_report"])
    p371_table = load_csv(INPUT_PATHS["p371_table"])
    p372_report = load_json(INPUT_PATHS["p372_report"])
    p372_labels = load_csv(INPUT_PATHS["p372_label_summary"])

    p319_by_row = {str(row["row_index"]): row for row in p319_report["spine_rows"]}
    p330_by_row = {row["row_index"]: row for row in p330_table}
    p364_by_key = {(row["source"], row["row_class"], row["constructor_or_class"]): row for row in p364_table}
    p371_by_verdict = {row["endpoint_verdict"]: row for row in p371_table}
    p372_by_label = {row["mutation_label"]: row for row in p372_labels}

    return {
        "p319_report": p319_report,
        "p330_table": p330_table,
        "p330_by_row": p330_by_row,
        "p360_report": p360_report,
        "p364_by_key": p364_by_key,
        "p371_report": p371_report,
        "p371_by_verdict": p371_by_verdict,
        "p372_report": p372_report,
        "p372_by_label": p372_by_label,
        "p319_by_row": p319_by_row,
    }


def labels_for_row(row: dict[str, str], lookups: dict[str, object]) -> tuple[list[str], list[str], str, str]:
    source = row["source_problem"]
    key = row["source_row_or_class_key"]
    labels: list[str] = []
    citations: list[str] = []
    status = "explicit_source_key_only_no_cross_family_identity_inferred"
    reason = "P376 endpoint/factor promotion counters are zero; row is retained as finite predecessor bookkeeping only."

    if source == "problem_319":
        idx = parse_key_value(key, "row_index")
        spine = lookups["p319_by_row"].get(idx, {})  # type: ignore[index,union-attr]
        labels.extend(spine.get("p306_theorem_names", []))
        constructor_class = spine.get("p304_constructor_class", "")
        if constructor_class:
            labels.append(f"p304_constructor_class:{constructor_class}")
        citations.extend([INPUT_PATHS["p319_report"], INPUT_PATHS["p319_table"]])
        if not labels:
            status = "structural_or_missing_label_fail_closed"
            reason = "P319 row is represented by explicit row_index/family key; missing theorem labels remain fail-closed."
    elif source == "problem_330":
        idx = parse_key_value(key, "row_index")
        replay = lookups["p330_by_row"].get(idx, {})  # type: ignore[index,union-attr]
        for prefix in ("P314", "P311", "P315", "P323"):
            field = f"{prefix}_attachment_status"
            if replay.get(field):
                labels.append(f"{prefix}:{replay[field]}")
        citations.extend([INPUT_PATHS["p330_report"], INPUT_PATHS["p330_table"]])
        status = "boundary_replay_attachments_fail_closed"
        reason = "P330 explicitly records missing or ambiguous attachments as fail-closed and has zero exact attachments."
    elif source == "problem_360":
        class_name = parse_key_value(key, "lean_row_class")
        labels.extend(lookups["p360_report"]["lean_surface"]["theorem_names"])  # type: ignore[index]
        labels.append(f"P360SourceUnionSurface.rowClass:{class_name}")
        citations.extend([INPUT_PATHS["p360_report"], INPUT_PATHS["p360_table"], INPUT_PATHS["p360_lean"]])
        status = "explicit_lean_row_class"
    elif source == "problem_364":
        parts = key.split(":")
        table_key = tuple(parts[:3]) if len(parts) >= 3 else ("", "", source_class(key))
        rollup = lookups["p364_by_key"].get(table_key, {})  # type: ignore[index,union-attr]
        theorem = rollup.get("theorem_or_guard", "")
        if theorem:
            labels.append(theorem)
        citations.extend([INPUT_PATHS["p364_report"], INPUT_PATHS["p364_table"]])
        if rollup.get("support_status", "").endswith("denied") or "guard_counter" in key:
            status = "explicit_constructor_class_fail_closed"
        else:
            status = "explicit_constructor_class_positive_control"
    elif source == "problem_371":
        verdict = key
        labels.extend(P371_THEOREMS.get(verdict, []))
        citations.extend([INPUT_PATHS["p371_report"], INPUT_PATHS["p371_table"], INPUT_PATHS["p371_lean"]])
        status = "explicit_endpoint_verdict_class"
    elif source == "problem_372":
        label = key
        summary = lookups["p372_by_label"].get(label, {})  # type: ignore[index,union-attr]
        for field in ("p250_theorem_names", "p315_theorem_names"):
            if summary.get(field):
                labels.extend([part for part in summary[field].split(";") if part])
        labels.append(f"P372ForbiddenLabelIndependentSurface.labelRole:{summary.get('role', 'missing')}")
        citations.extend([INPUT_PATHS["p372_report"], INPUT_PATHS["p372_label_summary"], INPUT_PATHS["p372_row_crosswalk"], INPUT_PATHS["p372_lean"]])
        status = "explicit_prime_lattice_label_class"

    if "ambiguous" in row["join_status"]:
        status = "ambiguous_attachment_fail_closed"
    elif "missing_fail_closed" in row["join_status"] or "no_exact_match_fail_closed" in row["join_status"]:
        if source in {"problem_319", "problem_330"}:
            status = "missing_or_gap_attachment_fail_closed"

    labels = sorted(dict.fromkeys(labels))
    citations = sorted(dict.fromkeys(citations))
    return labels, citations, status, reason


def build_index_rows(ledger_rows: list[dict[str, str]], lookups: dict[str, object]) -> list[dict[str, object]]:
    index_rows: list[dict[str, object]] = []
    for row in ledger_rows:
        labels, citations, attachment_status, no_promotion_reason = labels_for_row(row, lookups)
        index_rows.append(
            {
                "family_id": row["family_id"],
                "source_problem": row["source_problem"],
                "source_row_or_class_key": row["source_row_or_class_key"],
                "role": row["role"],
                "positive_control_count": int(row["positive_control_count"]),
                "denied_count": int(row["denied_count"]),
                "join_status": row["join_status"],
                "unsupported_promotion_flag": row["unsupported_promotion_flag"],
                "predecessor_theorem_or_lean_source_labels": ";".join(labels),
                "citation_paths": ";".join(citations),
                "fail_closed_attachment_status": attachment_status,
                "endpoint_promotion_count": int(row["endpoint_promotion_count"]),
                "factor_promotion_count": int(row["factor_promotion_count"]),
                "no_promotion_reason": no_promotion_reason,
            }
        )
    return index_rows


def coverage_counters(index_rows: list[dict[str, object]], ledger_rows: list[dict[str, str]]) -> dict[str, object]:
    labels_by_source = Counter()
    missing_by_source = Counter()
    structural_by_source = Counter()
    fail_closed_by_status = Counter()
    for row in index_rows:
        source = str(row["source_problem"])
        labels = str(row["predecessor_theorem_or_lean_source_labels"])
        status = str(row["fail_closed_attachment_status"])
        if labels:
            labels_by_source[source] += 1
        else:
            missing_by_source[source] += 1
        if "structural" in status or "missing" in status or "gap" in status:
            structural_by_source[source] += 1
        if "fail_closed" in status:
            fail_closed_by_status[status] += 1
    citation_keys = [
        f"{row['family_id']}|{row['source_problem']}|{row['source_row_or_class_key']}"
        for row in index_rows
    ]
    p376_keys = [
        f"{row['family_id']}|{row['source_problem']}|{row['source_row_or_class_key']}"
        for row in ledger_rows
    ]
    return {
        "rows_with_direct_or_source_labels": sum(labels_by_source.values()),
        "rows_missing_explicit_labels": sum(missing_by_source.values()),
        "rows_with_intentionally_structural_or_fail_closed_labels": sum(structural_by_source.values()),
        "label_rows_by_source_problem": dict(sorted(labels_by_source.items())),
        "missing_label_rows_by_source_problem": dict(sorted(missing_by_source.items())),
        "structural_or_fail_closed_rows_by_source_problem": dict(sorted(structural_by_source.items())),
        "fail_closed_attachment_status_counts": dict(sorted(fail_closed_by_status.items())),
        "duplicate_citation_keys": [key for key, count in Counter(citation_keys).items() if count > 1],
        "row_drops": sorted(set(p376_keys) - set(citation_keys)),
        "silent_row_additions": sorted(set(citation_keys) - set(p376_keys)),
    }


def lean_source() -> str:
    return """import Std

namespace P403PositiveControlTheoremIndex

inductive SourceProblem where
  | p319 | p330 | p360 | p364 | p371 | p372
  deriving DecidableEq, Repr

inductive RowClass where
  | sourceFamilyPositiveControlsAndDenials
  | boundaryReplayFailClosedAttachmentStatus
  | publicPayloadPositiveControl
  | deniedOrFailClosedPublicPayloadClass
  | retainedPositiveConstructorClass
  | deniedOrNonPositiveConstructorClass
  | suppliedBitAllowedPositiveControl
  | suppliedBitDeniedEndpointClass
  | primeLatticeFinitePredecessorPositiveControl
  | primeLatticeForbiddenOrDeniedLabel
  deriving DecidableEq, Repr

inductive AttachmentStatus where
  | explicitSourceKey
  | explicitLeanRowClass
  | explicitConstructorClass
  | explicitEndpointVerdictClass
  | explicitPrimeLatticeLabelClass
  | missingFailClosed
  | ambiguousFailClosed
  | structuralFailClosed
  deriving DecidableEq, Repr

structure TheoremIndexRow where
  source : SourceProblem
  rowClass : RowClass
  attachment : AttachmentStatus
  positiveControl : Bool
  deniedOrFailClosed : Bool
  endpointPromotion : Bool
  factorPromotion : Bool
  deriving DecidableEq, Repr

def validP403Row (row : TheoremIndexRow) : Prop :=
  row.endpointPromotion = false /\\ row.factorPromotion = false

def failClosedAttachment (row : TheoremIndexRow) : Prop :=
  row.attachment = AttachmentStatus.missingFailClosed \\/
    row.attachment = AttachmentStatus.ambiguousFailClosed \\/
    row.attachment = AttachmentStatus.structuralFailClosed

def unsupportedPromotion (row : TheoremIndexRow) : Prop :=
  row.endpointPromotion = true \\/ row.factorPromotion = true

theorem valid_row_cannot_promote_unsupported_endpoint
    (row : TheoremIndexRow) (h : validP403Row row) :
    row.endpointPromotion = false := by
  exact h.left

theorem valid_row_cannot_promote_unsupported_factor
    (row : TheoremIndexRow) (h : validP403Row row) :
    row.factorPromotion = false := by
  exact h.right

theorem valid_row_has_no_unsupported_promotion
    (row : TheoremIndexRow) (h : validP403Row row) :
    Not (unsupportedPromotion row) := by
  intro hp
  cases hp with
  | inl hend =>
      have hfalse : row.endpointPromotion = false := h.left
      rw [hend] at hfalse
      contradiction
  | inr hfac =>
      have hfalse : row.factorPromotion = false := h.right
      rw [hfac] at hfalse
      contradiction

theorem missing_attachment_remains_fail_closed
    (row : TheoremIndexRow)
    (h : row.attachment = AttachmentStatus.missingFailClosed) :
    failClosedAttachment row := by
  exact Or.inl h

theorem ambiguous_attachment_remains_fail_closed
    (row : TheoremIndexRow)
    (h : row.attachment = AttachmentStatus.ambiguousFailClosed) :
    failClosedAttachment row := by
  exact Or.inr (Or.inl h)

theorem structural_attachment_remains_fail_closed
    (row : TheoremIndexRow)
    (h : row.attachment = AttachmentStatus.structuralFailClosed) :
    failClosedAttachment row := by
  exact Or.inr (Or.inr h)

theorem fail_closed_attachment_is_not_promotion_evidence
    (row : TheoremIndexRow)
    (hvalid : validP403Row row)
    (_hclosed : failClosedAttachment row) :
    row.endpointPromotion = false /\\ row.factorPromotion = false := by
  exact hvalid

end P403PositiveControlTheoremIndex
"""


def proof_escape_scan(path: Path) -> list[str]:
    pattern = re.compile(r"s[o]rry|adm[i]t|ax[i]om|const[a]nt|uns[a]fe")
    hits: list[str] = []
    for lineno, line in enumerate(path.read_text().splitlines(), start=1):
        if pattern.search(line):
            hits.append(f"{path}:{lineno}:{line}")
    return hits


def run_lean() -> dict[str, object]:
    cmd = ["lean", rel(LEAN_PATH)]
    proc = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True)
    return {
        "command": " ".join(cmd),
        "returncode": proc.returncode,
        "status": "passed" if proc.returncode == 0 else "failed",
        "stdout": proc.stdout,
        "stderr": proc.stderr,
    }


def build_result_md(report: dict[str, object]) -> str:
    counters = report["counters"]  # type: ignore[index]
    validation = report["validation"]  # type: ignore[index]
    self_test = report["self_test"]  # type: ignore[index]
    lean_status = self_test.get("lean_check", {}).get("status", "not_run")
    scan_hits = self_test.get("proof_escape_scan", {}).get("hits", [])
    return f"""# P403-W01 Result

Status: {report["status"]}.

## Commands

- `python3 {rel(SCRIPT_PATH)} --self-test`
- `python3 {rel(SCRIPT_PATH)} --self-test --update-manifest`
- `lean {rel(LEAN_PATH)}`
- `rg -n "s[o]rry|adm[i]t|ax[i]om|const[a]nt|uns[a]fe" {rel(WORKSTREAM_DIR)}`
- `python3 -m json.tool {rel(REPORT_PATH)} >/dev/null`
- `python3 -m json.tool {rel(MANIFEST_PATH)} >/dev/null`

## Result

P403-W01 built a deterministic theorem/citation bridge over the fixed P376
ledger. The bridge validates P376 before attaching labels, represents all
{counters["row_count"]} ledger rows exactly once, preserves P376 family totals,
and records fail-closed status for missing or ambiguous attachments.

The generated Std-only Lean file imports only `Std` and proves that a valid
P403 theorem-index row cannot promote unsupported endpoint or factor evidence,
and that missing, ambiguous, or structural attachments remain fail-closed.

## Key Counters

- P376 validation checks failed: {validation["failed_check_count"]}
- row drops: {counters["theorem_label_coverage"]["row_drops"]}
- silent row additions: {counters["theorem_label_coverage"]["silent_row_additions"]}
- duplicate citation keys: {counters["theorem_label_coverage"]["duplicate_citation_keys"]}
- unsupported endpoint/factor promotions: {counters["unsupported_endpoint_or_factor_promotions"]}
- inferred cross-family identities: {counters["inferred_cross_family_identities"]}
- rows with direct or source labels: {counters["theorem_label_coverage"]["rows_with_direct_or_source_labels"]}
- rows missing explicit labels: {counters["theorem_label_coverage"]["rows_missing_explicit_labels"]}
- structural/fail-closed label rows: {counters["theorem_label_coverage"]["rows_with_intentionally_structural_or_fail_closed_labels"]}
- Lean check: {lean_status}
- proof-placeholder scan hits: {len(scan_hits)}

## Claim Boundary

This artifact is finite local cross-family endpoint positive-control
theorem-index evidence over named predecessor artifacts only. It does not claim
endpoint discovery, factor recovery, hidden leakage, relation generation,
public-N factoring, asymptotic speed-up, Coppersmith/lattice/GNFS progress, GPU
or remote compute relevance, paid/private resource use, bounties,
leaderboards, routine tuning, or practical RSA breakage.

## Paper Effect

Adds an appendix-ready theorem/citation table and checked no-promotion Lean
surface. It strengthens the paper boundary by making P376 positive controls
citeable without turning them into unsupported factorization evidence.
"""


def build_artifacts(manifest_updated: bool = False) -> dict[str, str]:
    p376_report = load_json(INPUT_PATHS["p376_report"])
    ledger_rows = load_csv(INPUT_PATHS["p376_table"])
    validation_checks, p376_summary = validate_p376(p376_report, ledger_rows)
    if any(not check["passed"] for check in validation_checks):
        raise SystemExit("P376 validation failed; refusing to attach theorem labels")

    lookups = build_lookups()
    index_rows = build_index_rows(ledger_rows, lookups)
    fieldnames = [
        "family_id",
        "source_problem",
        "source_row_or_class_key",
        "role",
        "positive_control_count",
        "denied_count",
        "join_status",
        "unsupported_promotion_flag",
        "predecessor_theorem_or_lean_source_labels",
        "citation_paths",
        "fail_closed_attachment_status",
        "endpoint_promotion_count",
        "factor_promotion_count",
        "no_promotion_reason",
    ]
    table = csv_text(index_rows, fieldnames)
    lean = lean_source()

    family_pos = defaultdict(int)
    family_denied = defaultdict(int)
    unsupported_promotions = 0
    finite_positive_control_promotions = 0
    for row in index_rows:
        family_pos[str(row["source_problem"])] += int(row["positive_control_count"])
        family_denied[str(row["source_problem"])] += int(row["denied_count"])
        row_promotions = int(row["endpoint_promotion_count"]) + int(row["factor_promotion_count"])
        if row["unsupported_promotion_flag"] == "true":
            unsupported_promotions += row_promotions
        else:
            finite_positive_control_promotions += row_promotions

    coverage = coverage_counters(index_rows, ledger_rows)
    zero_counter_status = {
        "duplicate_citation_keys": len(coverage["duplicate_citation_keys"]) == 0,
        "unsupported_endpoint_or_factor_promotions": unsupported_promotions == 0,
        "inferred_cross_family_identities": p376_summary["fail_closed_join_counters"]["cross_family_identities_inferred"] == 0,
        "source_path_drift": p376_summary["source_path_drift"] == [],
        "row_drops": coverage["row_drops"] == [],
        "silent_row_additions": coverage["silent_row_additions"] == [],
    }
    report: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "problem_id": PROBLEM_ID,
        "work_order_id": WORK_ORDER_ID,
        "status": "passed",
        "duplicate_or_supersession_assessment": {
            "status": "not_duplicate_within_allowed_delta",
            "basis": "Graph flags P376 as duplicate-packaging risk because it already emits the ledger; P403-W01 validates P376 and adds a theorem/citation table plus P403-owned Std-only no-promotion surface, not a P383 join audit.",
        },
        "input_paths": INPUT_PATHS,
        "input_sha256": {key: item["sha256"] for key, item in path_inventory().items()},
        "output_paths": {
            "script": rel(SCRIPT_PATH),
            "report": rel(REPORT_PATH),
            "table": rel(TABLE_PATH),
            "lean_surface": rel(LEAN_PATH),
            "result": rel(RESULT_PATH),
            "manifest": rel(MANIFEST_PATH),
        },
        "p376_validation_summary": p376_summary,
        "validation": {
            "failed_check_count": sum(1 for check in validation_checks if not check["passed"]),
            "checks": validation_checks,
        },
        "counters": {
            "row_count": len(index_rows),
            "family_totals": {
                family: {"positive": family_pos[family], "denied": family_denied[family]}
                for family in sorted(EXPECTED_FAMILY_TOTALS)
            },
            "theorem_label_coverage": coverage,
            "unsupported_endpoint_or_factor_promotions": unsupported_promotions,
            "finite_positive_control_endpoint_or_factor_counts": finite_positive_control_promotions,
            "inferred_cross_family_identities": p376_summary["fail_closed_join_counters"]["cross_family_identities_inferred"],
            "zero_counter_status": zero_counter_status,
        },
        "lean_surface": {
            "path": rel(LEAN_PATH),
            "import_policy": "Std only",
            "theorem_names": [
                "valid_row_cannot_promote_unsupported_endpoint",
                "valid_row_cannot_promote_unsupported_factor",
                "valid_row_has_no_unsupported_promotion",
                "missing_attachment_remains_fail_closed",
                "ambiguous_attachment_remains_fail_closed",
                "structural_attachment_remains_fail_closed",
                "fail_closed_attachment_is_not_promotion_evidence",
            ],
        },
        "claim_boundary": "Finite local theorem/citation bridge over the fixed P376 positive-control ledger and named P319/P330/P360/P364/P371/P372 predecessor artifacts only; no endpoint discovery, factor recovery, hidden leakage, relation generation, public-N factoring, asymptotic speed-up, Coppersmith/lattice/GNFS progress, GPU or remote compute relevance, paid/private resource use, bounties, leaderboards, routine tuning, or practical RSA breakage is claimed.",
        "blockers": [],
        "self_test": {
            "status": "not_run",
            "manifest_updated": manifest_updated,
        },
    }
    result = build_result_md({**report, "self_test": {"lean_check": {"status": "not_run"}, "proof_escape_scan": {"hits": []}}})
    return {
        "table": table,
        "lean": lean,
        "report": json_text(report),
        "result": result,
    }


def write_outputs(artifacts: dict[str, str]) -> None:
    TABLE_PATH.write_text(artifacts["table"])
    LEAN_PATH.write_text(artifacts["lean"])
    REPORT_PATH.write_text(artifacts["report"])
    report = json.loads(artifacts["report"])
    RESULT_PATH.write_text(build_result_md(report))


def update_report_self_test(manifest_updated: bool) -> dict[str, object]:
    report = json.loads(REPORT_PATH.read_text())
    lean = run_lean()
    scan_hits = proof_escape_scan(LEAN_PATH)
    generated_again = build_artifacts(manifest_updated=manifest_updated)
    deterministic = (
        generated_again["table"] == TABLE_PATH.read_text()
        and generated_again["lean"] == LEAN_PATH.read_text()
        and json.loads(generated_again["report"])["counters"] == report["counters"]
    )
    parseable = True
    try:
        json.loads(REPORT_PATH.read_text())
        list(csv.DictReader(io.StringIO(TABLE_PATH.read_text())))
    except Exception:
        parseable = False
    compact = {
        "report_bytes": REPORT_PATH.stat().st_size,
        "report_limit": 120000,
        "table_bytes": TABLE_PATH.stat().st_size,
        "table_limit": 90000,
        "lean_bytes": LEAN_PATH.stat().st_size,
        "lean_limit": 20000,
    }
    manifest_consistency = "not_run_without_update_manifest"
    if manifest_updated:
        manifest = json.loads(MANIFEST_PATH.read_text())
        entry = next((item for item in manifest.get("artifacts", []) if item.get("work_order_id") == WORK_ORDER_ID), None)
        manifest_consistency = "passed" if entry and entry.get("output_sha256", {}).get("report") == sha256_path(REPORT_PATH) else "failed"
    checks = {
        "deterministic_output": deterministic,
        "json_table_parseability": parseable,
        "all_source_paths_exist": all(item["exists"] for item in path_inventory().values()),
        "exact_p376_counters": report["validation"]["failed_check_count"] == 0,
        "exact_family_totals": report["counters"]["family_totals"] == EXPECTED_FAMILY_TOTALS,
        "theorem_label_coverage_inventory": report["counters"]["theorem_label_coverage"]["row_drops"] == []
        and report["counters"]["theorem_label_coverage"]["silent_row_additions"] == [],
        "zero_unsupported_promotions": report["counters"]["unsupported_endpoint_or_factor_promotions"] == 0,
        "zero_inferred_cross_family_identities": report["counters"]["inferred_cross_family_identities"] == 0,
        "zero_counter_status_all_clear": all(report["counters"]["zero_counter_status"].values()),
        "lean_check": lean["status"] == "passed",
        "proof_placeholder_scan": scan_hits == [],
        "compact_output_size": compact["report_bytes"] < compact["report_limit"]
        and compact["table_bytes"] < compact["table_limit"]
        and compact["lean_bytes"] < compact["lean_limit"],
        "manifest_consistency": manifest_consistency == "passed" if manifest_updated else True,
    }
    report["self_test"] = {
        "status": "passed" if all(checks.values()) else "failed",
        "checks": checks,
        "lean_check": lean,
        "proof_escape_scan": {"hits": scan_hits},
        "compact_output_size": compact,
        "manifest_updated": manifest_updated,
        "manifest_consistency": manifest_consistency,
    }
    REPORT_PATH.write_text(json_text(report))
    RESULT_PATH.write_text(build_result_md(report))
    return report


def update_manifest(report: dict[str, object]) -> None:
    MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)
    manifest = json.loads(MANIFEST_PATH.read_text()) if MANIFEST_PATH.exists() else {"artifacts": []}
    entry = {
        "work_order_id": WORK_ORDER_ID,
        "problem_id": PROBLEM_ID,
        "status": report["status"],
        "input_paths": INPUT_PATHS,
        "input_sha256": report["input_sha256"],
        "output_paths": report["output_paths"],
        "output_sha256": {
            "script": sha256_path(SCRIPT_PATH),
            "report": sha256_path(REPORT_PATH),
            "table": sha256_path(TABLE_PATH),
            "lean_surface": sha256_path(LEAN_PATH),
            "result": sha256_path(RESULT_PATH),
        },
        "row_counts": {
            "p376_ledger_rows": 101,
            "p403_theorem_index_rows": report["counters"]["row_count"],
        },
        "family_totals": report["counters"]["family_totals"],
        "theorem_label_coverage": report["counters"]["theorem_label_coverage"],
        "zero_counter_status": report["counters"]["zero_counter_status"],
        "lean_theorem_names": report["lean_surface"]["theorem_names"],
        "duplicate_or_supersession_assessment": report["duplicate_or_supersession_assessment"],
        "self_test_status": report["self_test"]["status"],
        "blockers": report.get("blockers", []),
        "commands": [
            f"python3 {rel(SCRIPT_PATH)} --self-test",
            f"python3 {rel(SCRIPT_PATH)} --self-test --update-manifest",
            f"lean {rel(LEAN_PATH)}",
        ],
    }
    manifest["artifacts"] = [item for item in manifest.get("artifacts", []) if item.get("work_order_id") != WORK_ORDER_ID]
    manifest["artifacts"].append(entry)
    manifest["artifacts"].sort(key=lambda item: item.get("work_order_id", ""))
    manifest["problem"] = PROBLEM_ID
    MANIFEST_PATH.write_text(json_text(manifest))


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--update-manifest", action="store_true")
    args = parser.parse_args(argv)

    artifacts = build_artifacts(manifest_updated=args.update_manifest)
    write_outputs(artifacts)
    report = update_report_self_test(manifest_updated=False)
    if args.update_manifest:
        update_manifest(report)
        report = update_report_self_test(manifest_updated=True)
        update_manifest(report)
    if args.self_test and report["self_test"]["status"] != "passed":
        print(json_text({"status": "failed", "self_test": report["self_test"]}), file=sys.stderr)
        return 1
    print(json_text({"status": report["status"], "self_test": report["self_test"]["status"], "report": rel(REPORT_PATH)}), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
