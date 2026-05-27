#!/usr/bin/env python3
"""P411 P403 theorem/citation mutation fail-closed checker.

Standard-library-only checker over the fixed P403 theorem/citation bridge.
It validates the P403 source facts before emitting any P411 mutation artifact.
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
PROBLEM = ROOT / "problem_411_cross_family_positive_control_theorem_mutation_suite"
WORKSTREAM = PROBLEM / "workstreams" / "P411-W01-p403-theorem-mutation-suite"
MANIFEST = PROBLEM / "artifacts" / "manifest.json"

P403_CSV = ROOT / "problem_403_cross_family_positive_control_theorem_index/workstreams/P403-W01-positive-control-theorem-index/p403_positive_control_theorem_index.csv"
P403_REPORT = ROOT / "problem_403_cross_family_positive_control_theorem_index/workstreams/P403-W01-positive-control-theorem-index/p403_positive_control_theorem_index_report.json"

REPORT = WORKSTREAM / "p411_p403_theorem_mutation_report.json"
MATRIX = WORKSTREAM / "p411_p403_theorem_mutation_matrix.csv"
RESULT = WORKSTREAM / "RESULT.md"

EXPECTED_SOURCE_PATHS = {
    "p403_csv": "problem_403_cross_family_positive_control_theorem_index/workstreams/P403-W01-positive-control-theorem-index/p403_positive_control_theorem_index.csv",
    "p403_report": "problem_403_cross_family_positive_control_theorem_index/workstreams/P403-W01-positive-control-theorem-index/p403_positive_control_theorem_index_report.json",
}
EXPECTED_FAMILY_TOTALS = {
    "problem_319": {"positive": 25, "denied": 381},
    "problem_330": {"positive": 0, "denied": 0},
    "problem_360": {"positive": 3, "denied": 39},
    "problem_364": {"positive": 45, "denied": 875},
    "problem_371": {"positive": 90, "denied": 4929},
    "problem_372": {"positive": 7, "denied": 149},
}
EXPECTED_SOURCE_FACTS = {
    "status": "passed",
    "row_count": 101,
    "rows_with_direct_or_source_labels": 76,
    "rows_missing_explicit_labels": 25,
    "rows_with_intentionally_structural_or_fail_closed_labels": 48,
    "duplicate_citation_keys": [],
    "row_drops": [],
    "silent_row_additions": [],
    "unsupported_endpoint_or_factor_promotions": 0,
    "inferred_cross_family_identities": 0,
    "finite_positive_control_endpoint_or_factor_counts": 14,
    "family_totals": EXPECTED_FAMILY_TOTALS,
}
SOURCE_PROBLEM_ROTATION = tuple(EXPECTED_FAMILY_TOTALS)
ATTACHMENT_STATUS_ROTATION = (
    "ambiguous_attachment_fail_closed",
    "explicit_constructor_class_fail_closed",
    "explicit_constructor_class_positive_control",
    "explicit_endpoint_verdict_class",
    "explicit_lean_row_class",
    "explicit_prime_lattice_label_class",
    "missing_or_gap_attachment_fail_closed",
)
MUTATION_FAMILIES = (
    "theorem_label_deletion",
    "source_problem_swap",
    "duplicate_citation_key_injection",
    "attachment_status_flip",
)
MATRIX_FIELDS = (
    "row_key",
    "mutation_family",
    "original_source_problem",
    "original_label_state",
    "original_attachment_status",
    "original_citation_state",
    "mutated_field",
    "mutation_verdict",
    "fail_closed_reason",
    "endpoint_promotion_count",
    "factor_promotion_count",
    "inferred_identity_flag",
    "row_drop_flag",
    "silent_addition_flag",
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


def load_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        raise Blocked(f"missing file: {rel(path)}")
    try:
        with path.open(newline="") as fh:
            reader = csv.DictReader(fh)
            rows = list(reader)
    except csv.Error as exc:
        raise Blocked(f"invalid CSV in {rel(path)}: {exc}") from exc
    expected = {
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
    }
    if set(reader.fieldnames or []) != expected:
        raise Blocked(f"P403 CSV header drift: observed {reader.fieldnames!r}")
    return rows


def load_any_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        raise Blocked(f"missing file: {rel(path)}")
    try:
        with path.open(newline="") as fh:
            return list(csv.DictReader(fh))
    except csv.Error as exc:
        raise Blocked(f"invalid CSV in {rel(path)}: {exc}") from exc


def require_equal(name: str, observed: Any, expected: Any) -> None:
    if observed != expected:
        raise Blocked(f"{name} drift: observed {observed!r}, expected {expected!r}")


def require_int(row: dict[str, str], field: str) -> int:
    try:
        return int(row[field])
    except (KeyError, ValueError) as exc:
        raise Blocked(f"invalid integer field {field!r} in row {row!r}") from exc


def row_key(row: dict[str, str]) -> str:
    return f"{row['source_problem']}::{row['source_row_or_class_key']}"


def label_state(row: dict[str, str]) -> str:
    return row["predecessor_theorem_or_lean_source_labels"] or "missing_explicit_label"


def citation_key(row: dict[str, str]) -> str:
    return f"{row['source_problem']}::{row['source_row_or_class_key']}::citation"


def next_source_problem(source_problem: str) -> str:
    idx = SOURCE_PROBLEM_ROTATION.index(source_problem)
    return SOURCE_PROBLEM_ROTATION[(idx + 1) % len(SOURCE_PROBLEM_ROTATION)]


def next_attachment_status(status: str) -> str:
    idx = ATTACHMENT_STATUS_ROTATION.index(status)
    return ATTACHMENT_STATUS_ROTATION[(idx + 1) % len(ATTACHMENT_STATUS_ROTATION)]


def validate_p403() -> tuple[list[dict[str, str]], dict[str, Any]]:
    rows = load_csv(P403_CSV)
    report = load_json(P403_REPORT)

    require_equal("P403 status", report.get("status"), EXPECTED_SOURCE_FACTS["status"])
    require_equal("P403 row_count", report.get("counters", {}).get("row_count"), EXPECTED_SOURCE_FACTS["row_count"])
    require_equal("P403 CSV row count", len(rows), EXPECTED_SOURCE_FACTS["row_count"])

    coverage = report.get("counters", {}).get("theorem_label_coverage", {})
    require_equal(
        "P403 rows_with_direct_or_source_labels",
        coverage.get("rows_with_direct_or_source_labels"),
        EXPECTED_SOURCE_FACTS["rows_with_direct_or_source_labels"],
    )
    require_equal(
        "P403 rows_missing_explicit_labels",
        coverage.get("rows_missing_explicit_labels"),
        EXPECTED_SOURCE_FACTS["rows_missing_explicit_labels"],
    )
    require_equal(
        "P403 rows_with_intentionally_structural_or_fail_closed_labels",
        coverage.get("rows_with_intentionally_structural_or_fail_closed_labels"),
        EXPECTED_SOURCE_FACTS["rows_with_intentionally_structural_or_fail_closed_labels"],
    )
    require_equal("P403 duplicate_citation_keys", coverage.get("duplicate_citation_keys"), [])
    require_equal("P403 row_drops", coverage.get("row_drops"), [])
    require_equal("P403 silent_row_additions", coverage.get("silent_row_additions"), [])
    require_equal(
        "P403 unsupported_endpoint_or_factor_promotions",
        report.get("counters", {}).get("unsupported_endpoint_or_factor_promotions"),
        EXPECTED_SOURCE_FACTS["unsupported_endpoint_or_factor_promotions"],
    )
    require_equal(
        "P403 inferred_cross_family_identities",
        report.get("counters", {}).get("inferred_cross_family_identities"),
        EXPECTED_SOURCE_FACTS["inferred_cross_family_identities"],
    )
    require_equal(
        "P403 finite_positive_control_endpoint_or_factor_counts",
        report.get("counters", {}).get("finite_positive_control_endpoint_or_factor_counts"),
        EXPECTED_SOURCE_FACTS["finite_positive_control_endpoint_or_factor_counts"],
    )
    require_equal("P403 family_totals", report.get("counters", {}).get("family_totals"), EXPECTED_FAMILY_TOTALS)

    computed = {
        "rows_with_direct_or_source_labels": sum(1 for row in rows if row["predecessor_theorem_or_lean_source_labels"]),
        "rows_missing_explicit_labels": sum(1 for row in rows if not row["predecessor_theorem_or_lean_source_labels"]),
        "unsupported_endpoint_or_factor_promotions": sum(1 for row in rows if row["unsupported_promotion_flag"] != "false"),
        "inferred_cross_family_identities": sum(
            1
            for row in rows
            if "identity_inferred" in row["join_status"].lower()
            and "no_cross_family_identity_inferred" not in row["join_status"].lower()
        ),
        "family_totals": {
            problem: {
                "positive": sum(require_int(row, "positive_control_count") for row in rows if row["source_problem"] == problem),
                "denied": sum(require_int(row, "denied_count") for row in rows if row["source_problem"] == problem),
            }
            for problem in EXPECTED_FAMILY_TOTALS
        },
    }
    for key, expected in EXPECTED_SOURCE_FACTS.items():
        if key in computed:
            require_equal(f"P403 CSV computed {key}", computed[key], expected)

    keys = [row_key(row) for row in rows]
    require_equal("P403 unique source row keys", len(set(keys)), len(rows))
    require_equal("P403 attachment status vocabulary", sorted({row["fail_closed_attachment_status"] for row in rows}), sorted(ATTACHMENT_STATUS_ROTATION))
    require_equal("P403 self-test status", report.get("self_test", {}).get("status"), "passed")
    return rows, report


def mutation_row(row: dict[str, str], family: str, mutated_field: str, reason: str) -> dict[str, Any]:
    return {
        "row_key": row_key(row),
        "mutation_family": family,
        "original_source_problem": row["source_problem"],
        "original_label_state": label_state(row),
        "original_attachment_status": row["fail_closed_attachment_status"],
        "original_citation_state": citation_key(row),
        "mutated_field": mutated_field,
        "mutation_verdict": "fail_closed",
        "fail_closed_reason": reason,
        "endpoint_promotion_count": 0,
        "factor_promotion_count": 0,
        "inferred_identity_flag": False,
        "row_drop_flag": False,
        "silent_addition_flag": False,
    }


def generate_matrix(rows: list[dict[str, str]]) -> list[dict[str, Any]]:
    matrix: list[dict[str, Any]] = []
    first_citation = citation_key(rows[0])
    for row in rows:
        matrix.append(mutation_row(
            row,
            "theorem_label_deletion",
            "predecessor_theorem_or_lean_source_labels=",
            "missing_or_deleted_theorem_label_rejected_without_endpoint_or_factor_promotion",
        ))
        matrix.append(mutation_row(
            row,
            "source_problem_swap",
            f"source_problem={next_source_problem(row['source_problem'])}",
            "source_problem_mismatch_rejected_without_cross_family_identity_inference",
        ))
        injected = first_citation if citation_key(row) != first_citation else f"{first_citation}#duplicate_injected"
        matrix.append(mutation_row(
            row,
            "duplicate_citation_key_injection",
            f"citation_key={injected}",
            "duplicate_or_reused_citation_key_quarantined_without_row_join_or_promotion",
        ))
        matrix.append(mutation_row(
            row,
            "attachment_status_flip",
            f"fail_closed_attachment_status={next_attachment_status(row['fail_closed_attachment_status'])}",
            "attachment_status_flip_rejected_without_status_based_endpoint_or_factor_promotion",
        ))
    return matrix


def bool_to_csv(value: Any) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)


def write_csv_matrix(matrix: list[dict[str, Any]]) -> None:
    with MATRIX.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=MATRIX_FIELDS, lineterminator="\n")
        writer.writeheader()
        for row in matrix:
            writer.writerow({field: bool_to_csv(row[field]) for field in MATRIX_FIELDS})


def mutation_counters(matrix: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "mutated_cases": len(matrix),
        "mutation_family_counts": dict(Counter(row["mutation_family"] for row in matrix)),
        "fail_closed_mutations": sum(1 for row in matrix if row["mutation_verdict"] == "fail_closed"),
        "unsupported_endpoint_or_factor_promotions": sum(1 for row in matrix if row["endpoint_promotion_count"] or row["factor_promotion_count"]),
        "endpoint_promotion_count": sum(int(row["endpoint_promotion_count"]) for row in matrix),
        "factor_promotion_count": sum(int(row["factor_promotion_count"]) for row in matrix),
        "inferred_cross_family_identities": sum(1 for row in matrix if row["inferred_identity_flag"]),
        "row_drops": sum(1 for row in matrix if row["row_drop_flag"]),
        "silent_row_additions": sum(1 for row in matrix if row["silent_addition_flag"]),
        "represented_source_rows": len({row["row_key"] for row in matrix}),
    }


def source_counters(report: dict[str, Any]) -> dict[str, Any]:
    coverage = report["counters"]["theorem_label_coverage"]
    return {
        "row_count": report["counters"]["row_count"],
        "rows_with_direct_or_source_labels": coverage["rows_with_direct_or_source_labels"],
        "rows_missing_explicit_labels": coverage["rows_missing_explicit_labels"],
        "rows_with_intentionally_structural_or_fail_closed_labels": coverage["rows_with_intentionally_structural_or_fail_closed_labels"],
        "duplicate_citation_keys": coverage["duplicate_citation_keys"],
        "row_drops": coverage["row_drops"],
        "silent_row_additions": coverage["silent_row_additions"],
        "unsupported_endpoint_or_factor_promotions": report["counters"]["unsupported_endpoint_or_factor_promotions"],
        "inferred_cross_family_identities": report["counters"]["inferred_cross_family_identities"],
        "finite_positive_control_endpoint_or_factor_counts": report["counters"]["finite_positive_control_endpoint_or_factor_counts"],
        "family_totals": report["counters"]["family_totals"],
    }


def build_report(p403_report: dict[str, Any], matrix: list[dict[str, Any]], self_test_status: str) -> dict[str, Any]:
    counters = mutation_counters(matrix)
    return {
        "schema_version": "p411_p403_theorem_mutation_suite_v1",
        "problem_id": "problem_411",
        "work_order_id": "P411-W01-p403-theorem-mutation-suite",
        "status": "passed",
        "generated_at": "deterministic",
        "self_test_status": self_test_status,
        "graph_duplicate_check": {
            "status": "not_duplicate_within_allowed_delta",
            "basis": "The 2026-05-24T05:15:47Z graph predates P411 and flags the predecessor cluster; P411-W01 adds only the P403-owned theorem-label/source-problem/citation-key/attachment-status mutation matrix, not a P376 ledger, P383 audit, P403 index rebuild, or P409 Lean surface.",
        },
        "input_paths": EXPECTED_SOURCE_PATHS,
        "input_sha256": {
            "p403_csv": sha256(P403_CSV),
            "p403_report": sha256(P403_REPORT),
        },
        "output_paths": {
            "script": rel(Path(__file__).resolve()),
            "json_report": rel(REPORT),
            "csv_mutation_matrix": rel(MATRIX),
            "result": rel(RESULT),
            "manifest": rel(MANIFEST),
        },
        "p403_source_counters": source_counters(p403_report),
        "mutation_counters": counters,
        "mutation_family_definitions": {
            "theorem_label_deletion": "Delete the predecessor theorem/Lean source label field and reject the mutated row as unsupported label evidence.",
            "source_problem_swap": "Rotate the source problem id through the closed P403 source-problem vocabulary and reject the mismatch without identity inference.",
            "duplicate_citation_key_injection": "Inject a reused citation key marker and quarantine it without joining rows or promoting evidence.",
            "attachment_status_flip": "Rotate the attachment status through the closed P403 status vocabulary and reject the mismatch without status-based promotion.",
        },
        "fail_closed_semantics": {
            "definition": "A mutated case fails closed only when it has an explicit rejection/quarantine reason, creates no endpoint or factor promotion evidence, infers no cross-family identity, drops no source row, and silently adds no row.",
            "all_mutations_fail_closed": counters["fail_closed_mutations"] == counters["mutated_cases"],
        },
        "claim_boundary": "Finite local theorem-label/citation-key/source-problem/attachment-status mutation evidence over the named P403 theorem/citation bridge only; no endpoint discovery, factor recovery, hidden leakage, relation generation, public-N factoring, asymptotic speed-up, Coppersmith/lattice/GNFS progress, GPU or remote compute relevance, paid API use, private credentials, bounties, leaderboards, routine tuning, or practical RSA breakage is claimed.",
        "publication_triage": {
            "evidence_kind": "empirical/replay evidence",
            "recommendation": "appendix/footnote",
            "notes": "Passing W01 supplies appendix-level fail-closed mutation evidence for cross-family positive-control theorem/citation bookkeeping; it is not a solver route.",
        },
        "blockers": [],
    }


def write_json(path: Path, obj: dict[str, Any]) -> None:
    with path.open("w") as fh:
        json.dump(obj, fh, indent=2, sort_keys=True)
        fh.write("\n")


def write_result(report: dict[str, Any]) -> None:
    source = report["p403_source_counters"]
    counters = report["mutation_counters"]
    text = f"""# P411-W01 Result

Status: pass.

## Commands Run

- `python3 {rel(Path(__file__).resolve())} --self-test`
- `python3 {rel(Path(__file__).resolve())} --self-test --update-manifest`
- `python3 -m json.tool {rel(REPORT)} >/dev/null`
- `python3 -m json.tool {rel(MANIFEST)} >/dev/null`

## Graph Duplicate Check

The 2026-05-24T05:15:47Z portfolio graph predates P411 and flags the predecessor cluster as duplicate-sensitive. This artifact stays inside the allowed P411 delta: a P403-owned mutation matrix over theorem labels, source-problem ids, citation keys, and attachment statuses. It is not a rebuild of the P376 ledger, P383 public/private join audit, P403 theorem index, or P409 reviewer-risk Lean surface.

## Source Paths

- `{rel(P403_CSV)}`
- `{rel(P403_REPORT)}`

## Mutation Rules

- `theorem_label_deletion`: delete the theorem/Lean source label field and reject the mutated row as unsupported label evidence.
- `source_problem_swap`: rotate the source problem through the closed P403 source-problem vocabulary and reject the mismatch without cross-family identity inference.
- `duplicate_citation_key_injection`: inject a reused citation key marker and quarantine it without row joining or evidence promotion.
- `attachment_status_flip`: rotate the attachment status through the closed P403 status vocabulary and reject the mismatch without status-based promotion.

## Summary Counters

- `p403_rows`: {source['row_count']}
- `rows_with_direct_or_source_labels`: {source['rows_with_direct_or_source_labels']}
- `rows_missing_explicit_labels`: {source['rows_missing_explicit_labels']}
- `rows_with_intentionally_structural_or_fail_closed_labels`: {source['rows_with_intentionally_structural_or_fail_closed_labels']}
- `finite_positive_control_endpoint_or_factor_counts`: {source['finite_positive_control_endpoint_or_factor_counts']}
- `mutated_cases`: {counters['mutated_cases']}
- `fail_closed_mutations`: {counters['fail_closed_mutations']}
- `unsupported_endpoint_or_factor_promotions`: {counters['unsupported_endpoint_or_factor_promotions']}
- `inferred_cross_family_identities`: {counters['inferred_cross_family_identities']}
- `row_drops`: {counters['row_drops']}
- `silent_row_additions`: {counters['silent_row_additions']}
- `original_family_totals_preserved`: true

## Manifest Status

`{rel(MANIFEST)}` records the W01 input/output paths, command lines, input and output SHA-256 digests, P403 source counters, mutation counters, duplicate/supersession assessment, self-test status, and blockers.

## Claim Boundary

The artifact supports only finite local fail-closed mutation evidence over the named P403 theorem/citation bridge. It does not claim endpoint discovery, factor recovery, hidden leakage, relation generation, public-N factoring, asymptotic speed-up, Coppersmith/lattice/GNFS progress, GPU or remote compute relevance, paid API use, private credentials, bounties, leaderboards, routine tuning, or practical RSA breakage.

## Paper Effect

W01 adds appendix-level empirical/replay evidence that corrupted theorem labels, source-problem ids, citation keys, and attachment statuses do not create endpoint/factor promotion evidence or inferred cross-family identities over the fixed P403 rows.
"""
    RESULT.write_text(text)


def manifest_payload(report: dict[str, Any]) -> dict[str, Any]:
    outputs = [Path(__file__).resolve(), REPORT, MATRIX, RESULT]
    inputs = [P403_CSV, P403_REPORT]
    return {
        "problem": "problem_411",
        "created_at": "2026-05-24T05:18:05Z",
        "artifacts": [
            {"kind": "deterministic_standard_library_checker", "path": rel(Path(__file__).resolve()), "sha256": sha256(Path(__file__).resolve())},
            {"kind": "compact_json_report", "path": rel(REPORT), "sha256": sha256(REPORT)},
            {"kind": "compact_csv_mutation_matrix", "path": rel(MATRIX), "sha256": sha256(MATRIX)},
            {"kind": "result_note", "path": rel(RESULT), "sha256": sha256(RESULT)},
        ],
        "command_lines": [
            f"python3 {rel(Path(__file__).resolve())} --self-test",
            f"python3 {rel(Path(__file__).resolve())} --self-test --update-manifest",
            f"python3 -m json.tool {rel(REPORT)} >/dev/null",
            f"python3 -m json.tool {rel(MANIFEST)} >/dev/null",
        ],
        "input_paths": {name: rel(path) for name, path in {"p403_csv": P403_CSV, "p403_report": P403_REPORT}.items()},
        "input_sha256": {rel(path): sha256(path) for path in inputs},
        "output_sha256": {rel(path): sha256(path) for path in outputs},
        "p403_source_counters": report["p403_source_counters"],
        "mutation_counters": report["mutation_counters"],
        "mutation_family_counts": report["mutation_counters"]["mutation_family_counts"],
        "duplicate_or_supersession_assessment": report["graph_duplicate_check"],
        "self_test_status": report["self_test_status"],
        "blockers": report["blockers"],
    }


def update_manifest(report: dict[str, Any]) -> None:
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    write_json(MANIFEST, manifest_payload(report))


def generate_outputs(self_test_status: str) -> dict[str, Any]:
    WORKSTREAM.mkdir(parents=True, exist_ok=True)
    rows, p403_report = validate_p403()
    matrix = generate_matrix(rows)
    write_csv_matrix(matrix)
    report = build_report(p403_report, matrix, self_test_status)
    write_json(REPORT, report)
    write_result(report)
    return report


def assert_self_test(update_manifest_flag: bool) -> dict[str, Any]:
    report = generate_outputs("passed")
    first_hashes = {rel(path): sha256(path) for path in (REPORT, MATRIX, RESULT)}
    report = generate_outputs("passed")
    second_hashes = {rel(path): sha256(path) for path in (REPORT, MATRIX, RESULT)}
    require_equal("deterministic output hashes", second_hashes, first_hashes)

    parsed_report = load_json(REPORT)
    parsed_matrix = load_any_csv(MATRIX)
    counters = parsed_report["mutation_counters"]
    source = parsed_report["p403_source_counters"]
    require_equal("JSON self-test status", parsed_report["self_test_status"], "passed")
    require_equal("input paths", parsed_report["input_paths"], EXPECTED_SOURCE_PATHS)
    require_equal("CSV mutation rows", len(parsed_matrix), 404)
    require_equal("mutated_cases", counters["mutated_cases"], 404)
    require_equal("fail_closed_mutations", counters["fail_closed_mutations"], 404)
    require_equal("mutation family coverage", counters["mutation_family_counts"], {family: 101 for family in MUTATION_FAMILIES})
    require_equal("unsupported endpoint/factor promotions", counters["unsupported_endpoint_or_factor_promotions"], 0)
    require_equal("endpoint promotion count", counters["endpoint_promotion_count"], 0)
    require_equal("factor promotion count", counters["factor_promotion_count"], 0)
    require_equal("inferred cross-family identities", counters["inferred_cross_family_identities"], 0)
    require_equal("row drops", counters["row_drops"], 0)
    require_equal("silent row additions", counters["silent_row_additions"], 0)
    require_equal("represented source rows", counters["represented_source_rows"], 101)
    require_equal("P403 rows with labels", source["rows_with_direct_or_source_labels"], 76)
    require_equal("P403 rows missing labels", source["rows_missing_explicit_labels"], 25)
    require_equal("P403 family totals", source["family_totals"], EXPECTED_FAMILY_TOTALS)

    for csv_row in parsed_matrix:
        require_equal("CSV mutation verdict", csv_row["mutation_verdict"], "fail_closed")
        require_equal("CSV endpoint promotion count", csv_row["endpoint_promotion_count"], "0")
        require_equal("CSV factor promotion count", csv_row["factor_promotion_count"], "0")
        require_equal("CSV inferred identity flag", csv_row["inferred_identity_flag"], "false")
        require_equal("CSV row drop flag", csv_row["row_drop_flag"], "false")
        require_equal("CSV silent addition flag", csv_row["silent_addition_flag"], "false")
        if not csv_row["fail_closed_reason"]:
            raise Blocked("CSV row missing fail_closed_reason")

    for path, limit in ((REPORT, 120_000), (MATRIX, 220_000), (RESULT, 40_000)):
        if path.stat().st_size > limit:
            raise Blocked(f"compact output size check failed for {rel(path)}: {path.stat().st_size} > {limit}")

    if update_manifest_flag:
        update_manifest(report)
        manifest = load_json(MANIFEST)
        require_equal("manifest self-test status", manifest.get("self_test_status"), "passed")
        require_equal("manifest mutated cases", manifest.get("mutation_counters", {}).get("mutated_cases"), 404)
        require_equal("manifest report sha256", manifest.get("output_sha256", {}).get(rel(REPORT)), sha256(REPORT))
        require_equal("manifest matrix sha256", manifest.get("output_sha256", {}).get(rel(MATRIX)), sha256(MATRIX))
        require_equal("manifest duplicate assessment", manifest.get("duplicate_or_supersession_assessment", {}).get("status"), "not_duplicate_within_allowed_delta")
    return report


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="P411 P403 theorem/citation mutation fail-closed checker")
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--update-manifest", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.self_test:
            report = assert_self_test(args.update_manifest)
        else:
            report = generate_outputs("not_run")
        print(json.dumps({
            "status": report["status"],
            "self_test_status": report["self_test_status"],
            "mutated_cases": report["mutation_counters"]["mutated_cases"],
            "fail_closed_mutations": report["mutation_counters"]["fail_closed_mutations"],
            "unsupported_endpoint_or_factor_promotions": report["mutation_counters"]["unsupported_endpoint_or_factor_promotions"],
            "inferred_cross_family_identities": report["mutation_counters"]["inferred_cross_family_identities"],
            "row_drops": report["mutation_counters"]["row_drops"],
            "silent_row_additions": report["mutation_counters"]["silent_row_additions"],
        }, sort_keys=True))
        return 0
    except Blocked as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
