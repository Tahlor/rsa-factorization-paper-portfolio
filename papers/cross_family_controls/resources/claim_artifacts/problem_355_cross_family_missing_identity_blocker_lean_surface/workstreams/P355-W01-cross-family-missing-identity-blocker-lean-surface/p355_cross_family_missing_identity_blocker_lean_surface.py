#!/usr/bin/env python3
"""CPU-local replay for P355-W01.

The script checks the named P342/P330 inputs, preserves the finite counters,
and connects the P342 count surface to the Std-only Lean file in this
workstream. It performs no factor search and invents no row identities.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
PROBLEM = ROOT / "problem_355_cross_family_missing_identity_blocker_lean_surface"
WORKSTREAM = PROBLEM / "workstreams" / "P355-W01-cross-family-missing-identity-blocker-lean-surface"
MANIFEST = PROBLEM / "artifacts" / "manifest.json"

P342_REPORT = ROOT / "problem_342_cross_family_missing_identity_blocker_taxonomy/workstreams/P342-W01-cross-family-missing-identity-blocker-taxonomy/p342_cross_family_missing_identity_blocker_taxonomy_report.json"
P342_TABLE = ROOT / "problem_342_cross_family_missing_identity_blocker_taxonomy/workstreams/P342-W01-cross-family-missing-identity-blocker-taxonomy/p342_cross_family_missing_identity_blocker_taxonomy.csv"
P330_REPORT = ROOT / "problem_330_cross_family_endpoint_publication_boundary_independent_replay/workstreams/P330-W01-cross-family-boundary-replay/p330_cross_family_boundary_replay_report.json"
P330_TABLE = ROOT / "problem_330_cross_family_endpoint_publication_boundary_independent_replay/workstreams/P330-W01-cross-family-boundary-replay/p330_cross_family_boundary_table.csv"
P320_REPORT = ROOT / "problem_320_endpoint_mutation_fail_closed_fanout_key_barrier/workstreams/P320-W01-fail-closed-fanout-key-barrier/p320_fail_closed_fanout_key_barrier_report.json"
P321_REPORT = ROOT / "problem_321_multi_modulus_projection_missing_join_key_certificate/workstreams/P321-W01-missing-join-key-certificate/p321_missing_join_key_certificate_report.json"
P333_REPORT = ROOT / "problem_333_coppersmith_aggregate_join_gap_fail_closed_certificate/workstreams/P333-W01-aggregate-join-gap-certificate/p333_aggregate_join_gap_certificate_report.json"

REPORT = WORKSTREAM / "p355_cross_family_missing_identity_blocker_lean_surface_report.json"
CONSTRUCTOR_TABLE = WORKSTREAM / "p355_constructor_count_table.csv"
LEAN_FILE = WORKSTREAM / "P355CrossFamilyMissingIdentityBlockerLeanSurface.lean"

FAMILIES = ("P314", "P311", "P315", "P323")
EXPECTED_AGGREGATE = {
    "exact_attachments": 0,
    "ambiguous_attachments": 8,
    "fail_closed_missing_attachments": 104,
    "invented_joins": 0,
    "unsupported_factor_evidence_promotions": 0,
}
EXPECTED_BY_FAMILY = {
    "P311": {"ambiguous_attachments": 1, "exact_attachments": 0, "fail_closed_missing_attachments": 27},
    "P314": {"ambiguous_attachments": 6, "exact_attachments": 0, "fail_closed_missing_attachments": 22},
    "P315": {"ambiguous_attachments": 0, "exact_attachments": 0, "fail_closed_missing_attachments": 28},
    "P323": {"ambiguous_attachments": 1, "exact_attachments": 0, "fail_closed_missing_attachments": 27},
}
EXPECTED_BLOCKER_CLASSES = {
    "endpoint_fanout_blocker",
    "missing_projection_identity_key",
    "coppersmith_aggregate_only_join_gap",
    "source_family_absent_no_source",
    "unclassified_fail_closed_no_identity",
}
LEAN_THEOREMS = [
    "exact_identity_key_allows_promotion",
    "ambiguous_fail_closed_no_promotion",
    "missing_fail_closed_no_promotion",
    "endpoint_fanout_blocker_no_promotion",
    "missing_projection_identity_key_no_promotion",
    "coppersmith_aggregate_only_join_gap_no_promotion",
    "source_family_absent_no_source_no_promotion",
    "unclassified_fail_closed_no_identity_no_promotion",
    "nonexact_identity_status_no_promotion",
    "p342_summary_counts_checked",
    "p342_zero_unsupported_nonexact_promotions_checked",
]


def rel(path: Path) -> str:
    return str(path.resolve().relative_to(ROOT))


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def read_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def bool_cell(value: str) -> bool:
    if value == "False":
        return False
    if value == "True":
        return True
    raise ValueError(f"unexpected boolean cell {value!r}")


def add_failure(failures: list[str], name: str, observed: object, expected: object) -> None:
    failures.append(f"{name}: observed {observed!r}, expected {expected!r}")


def run_lean() -> dict:
    if not LEAN_FILE.exists():
        return {"available": False, "status": "missing_lean_file", "stdout": "", "stderr": ""}
    try:
        proc = subprocess.run(
            ["lean", rel(LEAN_FILE)],
            cwd=ROOT,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
    except FileNotFoundError:
        return {"available": False, "status": "lean_not_found", "stdout": "", "stderr": ""}
    return {
        "available": True,
        "status": "passed" if proc.returncode == 0 else "failed",
        "returncode": proc.returncode,
        "stdout": proc.stdout,
        "stderr": proc.stderr,
    }


def proof_escape_scan() -> dict:
    parts = [("so", "rry"), ("ad", "mit"), ("ax", "iom"), ("const", "ant"), ("un", "safe")]
    terms = ["".join(p) for p in parts]
    pattern = re.compile("|".join(re.escape(t) for t in terms), re.IGNORECASE)
    matches = []
    for path in sorted(WORKSTREAM.rglob("*")):
        if not path.is_file():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for lineno, line in enumerate(text.splitlines(), start=1):
            if pattern.search(line):
                matches.append({"path": rel(path), "line": lineno})
    return {"status": "passed" if not matches else "failed", "matches": matches}


def build_constructor_rows(status_counts: Counter, blocker_counts: Counter, blocker_source_counts: Counter) -> list[dict[str, object]]:
    rows = [
        {
            "lean_constructor": "ExactIdentity",
            "vocabulary_kind": "identity_key_status",
            "source_count": 0,
            "source_evidence": "P342 exact attachment count",
            "promotion_allowed_by_lean": True,
        },
        {
            "lean_constructor": "AmbiguousFailClosed",
            "vocabulary_kind": "attachment_status",
            "source_count": status_counts["ambiguous_fail_closed"],
            "source_evidence": "P342 attachment status cells",
            "promotion_allowed_by_lean": False,
        },
        {
            "lean_constructor": "MissingFailClosed",
            "vocabulary_kind": "attachment_status",
            "source_count": status_counts["missing_fail_closed"],
            "source_evidence": "P342 attachment status cells",
            "promotion_allowed_by_lean": False,
        },
        {
            "lean_constructor": "EndpointFanoutBlocker",
            "vocabulary_kind": "blocker_class",
            "source_count": blocker_counts["endpoint_fanout_blocker"],
            "source_evidence": "P342 cells with explicit P320 row-accounting links",
            "promotion_allowed_by_lean": False,
        },
        {
            "lean_constructor": "MissingProjectionIdentityKey",
            "vocabulary_kind": "blocker_class",
            "source_count": blocker_counts["missing_projection_identity_key"],
            "source_evidence": "P342 blocker vocabulary; no explicit P342 row-level P321 links",
            "promotion_allowed_by_lean": False,
        },
        {
            "lean_constructor": "CoppersmithAggregateOnlyJoinGap",
            "vocabulary_kind": "blocker_class",
            "source_count": blocker_counts["coppersmith_aggregate_only_join_gap"],
            "source_evidence": "P342 blocker vocabulary; no explicit P342 row-level P333 links",
            "promotion_allowed_by_lean": False,
        },
        {
            "lean_constructor": "SourceFamilyAbsentNoSource",
            "vocabulary_kind": "blocker_class",
            "source_count": blocker_counts["source_family_absent_no_source"],
            "source_evidence": "P342 blocker vocabulary; not observed in W01 source cells",
            "promotion_allowed_by_lean": False,
        },
        {
            "lean_constructor": "UnclassifiedFailClosedNoIdentity",
            "vocabulary_kind": "blocker_class",
            "source_count": blocker_counts["unclassified_fail_closed_no_identity"],
            "source_evidence": "P342 cells with no explicit P320/P321/P333 row-level identity link",
            "promotion_allowed_by_lean": False,
        },
        {
            "lean_constructor": "P320Source",
            "vocabulary_kind": "blocker_source",
            "source_count": blocker_source_counts["P320"],
            "source_evidence": "P342 blocker source cells",
            "promotion_allowed_by_lean": False,
        },
        {
            "lean_constructor": "NoLinkedSource",
            "vocabulary_kind": "blocker_source",
            "source_count": blocker_source_counts["none"],
            "source_evidence": "P342 blocker source cells",
            "promotion_allowed_by_lean": False,
        },
    ]
    return rows


def write_constructor_table(rows: list[dict[str, object]]) -> None:
    with CONSTRUCTOR_TABLE.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "lean_constructor",
                "vocabulary_kind",
                "source_count",
                "source_evidence",
                "promotion_allowed_by_lean",
            ],
        )
        writer.writeheader()
        for row in rows:
            writer.writerow(row)


def build_report(update_manifest: bool) -> tuple[dict, list[str]]:
    failures: list[str] = []
    inputs = [P342_REPORT, P342_TABLE, P330_REPORT, P330_TABLE, P320_REPORT, P321_REPORT, P333_REPORT]
    for path in inputs:
        if not path.exists():
            failures.append(f"missing input: {rel(path)}")
    if failures:
        return {"status": "failed", "self_test": {"status": "failed", "failures": failures}}, failures

    p342_report = read_json(P342_REPORT)
    p330_report = read_json(P330_REPORT)
    p320_report = read_json(P320_REPORT)
    p321_report = read_json(P321_REPORT)
    p333_report = read_json(P333_REPORT)
    p342_rows = read_csv(P342_TABLE)
    p330_rows = read_csv(P330_TABLE)

    if p342_report.get("self_test", {}).get("status") != "passed":
        add_failure(failures, "p342 self-test", p342_report.get("self_test", {}).get("status"), "passed")
    if p330_report.get("status") != "passed":
        add_failure(failures, "p330 status", p330_report.get("status"), "passed")
    if p330_report.get("self_test", {}).get("status") != "passed":
        add_failure(failures, "p330 self-test", p330_report.get("self_test", {}).get("status"), "passed")
    if p320_report.get("status") != "passed":
        add_failure(failures, "p320 status", p320_report.get("status"), "passed")
    if p320_report.get("self_test", {}).get("status") != "passed":
        add_failure(failures, "p320 self-test", p320_report.get("self_test", {}).get("status"), "passed")
    if p321_report.get("status") != "passed":
        add_failure(failures, "p321 status", p321_report.get("status"), "passed")
    p321_failed_checks = [
        check for check in p321_report.get("checks", [])
        if check.get("passed") is not True
    ]
    if p321_failed_checks:
        add_failure(failures, "p321 failed checks", p321_failed_checks, [])
    if p321_report.get("summary", {}).get("endpoint_promotions_introduced_by_p321") != 0:
        add_failure(
            failures,
            "p321 endpoint promotions introduced",
            p321_report.get("summary", {}).get("endpoint_promotions_introduced_by_p321"),
            0,
        )
    if p321_report.get("summary", {}).get("invented_p288_joins") != 0:
        add_failure(
            failures,
            "p321 invented p288 joins",
            p321_report.get("summary", {}).get("invented_p288_joins"),
            0,
        )
    if p333_report.get("status") != "pass":
        add_failure(failures, "p333 status", p333_report.get("status"), "pass")
    if p333_report.get("self_test", {}).get("status") != "pass":
        add_failure(failures, "p333 self-test", p333_report.get("self_test", {}).get("status"), "pass")

    if len(p342_rows) != 28:
        add_failure(failures, "p342 row count", len(p342_rows), 28)
    if len(p330_rows) != 28:
        add_failure(failures, "p330 row count", len(p330_rows), 28)
    expected_indexes = [str(i) for i in range(28)]
    if [r.get("row_index") for r in p342_rows] != expected_indexes:
        add_failure(failures, "p342 row indexes", [r.get("row_index") for r in p342_rows], expected_indexes)
    if [r.get("row_index") for r in p330_rows] != expected_indexes:
        add_failure(failures, "p330 row indexes", [r.get("row_index") for r in p330_rows], expected_indexes)

    for p342, p330 in zip(p342_rows, p330_rows):
        for key in ("row_index", "family", "family_prefix", "source_path"):
            if p342.get(key) != p330.get(key):
                add_failure(failures, f"row spine drift at row {p342.get('row_index')} key {key}", p342.get(key), p330.get(key))
        for fam in FAMILIES:
            if p342.get(f"{fam}_attachment_status") != p330.get(f"{fam}_attachment_status"):
                add_failure(
                    failures,
                    f"attachment status drift row {p342.get('row_index')} {fam}",
                    p342.get(f"{fam}_attachment_status"),
                    p330.get(f"{fam}_attachment_status"),
                )

    aggregate = p330_report.get("attachment_counters", {}).get("aggregate", {})
    for key, expected in EXPECTED_AGGREGATE.items():
        if aggregate.get(key) != expected:
            add_failure(failures, f"p330 aggregate {key}", aggregate.get(key), expected)
    by_family = p330_report.get("attachment_counters", {}).get("by_family", {})
    if by_family != EXPECTED_BY_FAMILY:
        add_failure(failures, "p330 by-family attachment counters", by_family, EXPECTED_BY_FAMILY)

    status_counts = Counter()
    blocker_counts = Counter()
    blocker_source_counts = Counter()
    exact_cells = 0
    nonexact_cells = 0
    for row in p342_rows:
        if bool_cell(row["unsupported_factor_promotion"]):
            failures.append(f"unsupported factor-evidence promotion at P342 row {row['row_index']}")
        if bool_cell(row["invented_join"]):
            failures.append(f"invented join at P342 row {row['row_index']}")
        for fam in FAMILIES:
            status = row[f"{fam}_attachment_status"]
            blocker = row[f"{fam}_p342_blocker_class"]
            source = row[f"{fam}_p342_blocker_source"]
            status_counts[status] += 1
            blocker_counts[blocker] += 1
            blocker_source_counts[source] += 1
            if status == "exact":
                exact_cells += 1
            else:
                nonexact_cells += 1
            if blocker not in EXPECTED_BLOCKER_CLASSES:
                failures.append(f"unexpected P342 blocker class {blocker!r} at row {row['row_index']} {fam}")

    if exact_cells != 0:
        add_failure(failures, "exact P342 cells", exact_cells, 0)
    if status_counts["ambiguous_fail_closed"] != 8:
        add_failure(failures, "ambiguous fail-closed cells", status_counts["ambiguous_fail_closed"], 8)
    if status_counts["missing_fail_closed"] != 104:
        add_failure(failures, "missing fail-closed cells", status_counts["missing_fail_closed"], 104)
    if nonexact_cells != 112:
        add_failure(failures, "nonexact cells", nonexact_cells, 112)
    if blocker_counts["endpoint_fanout_blocker"] != 92:
        add_failure(failures, "endpoint fanout blocker cells", blocker_counts["endpoint_fanout_blocker"], 92)
    if blocker_counts["unclassified_fail_closed_no_identity"] != 20:
        add_failure(failures, "unclassified fail-closed cells", blocker_counts["unclassified_fail_closed_no_identity"], 20)
    if p342_report.get("no_promotion_counters", {}).get("p342_invented_joins") != 0:
        add_failure(failures, "p342 report invented joins", p342_report.get("no_promotion_counters", {}).get("p342_invented_joins"), 0)
    if p342_report.get("no_promotion_counters", {}).get("p342_unsupported_factor_evidence_promotions") != 0:
        add_failure(
            failures,
            "p342 report unsupported factor-evidence promotions",
            p342_report.get("no_promotion_counters", {}).get("p342_unsupported_factor_evidence_promotions"),
            0,
        )

    constructor_rows = build_constructor_rows(status_counts, blocker_counts, blocker_source_counts)
    write_constructor_table(constructor_rows)

    lean_result = run_lean()
    if lean_result["status"] != "passed":
        failures.append(f"Lean check did not pass: {lean_result['status']}")
    scan = proof_escape_scan()
    if scan["status"] != "passed":
        failures.append(f"proof escape scan found matches: {scan['matches']}")

    checks = [
        "all named source files exist and parse as JSON/CSV",
        "P342 self-test status is passed",
        "P330 status and self-test status are passed",
        "P320, P321, and P333 source status gates are passed",
        "P342 and P330 each contain 28 rows with row indexes 0..27",
        "P342 row spine preserves P330 row_index, family, family_prefix, and source_path",
        "P342 attachment statuses preserve P330 family attachment statuses",
        "P330 aggregate and by-family attachment counters match expected values exactly",
        "P342 preserves 0 exact, 8 ambiguous, 104 missing, and 112 nonexact cells",
        "P342 preserves 92 endpoint-fanout blocker cells and 20 unclassified no-identity cells",
        "P342 records zero invented joins and zero unsupported factor-evidence promotions",
        "constructor table represents the closed Lean vocabulary and source counts",
        "Lean command availability and proof status checked",
        "workstream proof-escape scan checked",
    ]

    report = {
        "schema": "p355_cross_family_missing_identity_blocker_lean_surface_v1",
        "problem_id": "problem_355",
        "work_order_id": "P355-W01-cross-family-missing-identity-blocker-lean-surface",
        "status": "passed" if not failures else "failed",
        "input_paths": {
            "p342_report": rel(P342_REPORT),
            "p342_table": rel(P342_TABLE),
            "p330_report": rel(P330_REPORT),
            "p330_table": rel(P330_TABLE),
            "p320_report": rel(P320_REPORT),
            "p321_report": rel(P321_REPORT),
            "p333_report": rel(P333_REPORT),
        },
        "input_sha256": {rel(p): sha256(p) for p in inputs},
        "output_paths": {
            "checker_script": rel(Path(__file__)),
            "json_report": rel(REPORT),
            "constructor_table": rel(CONSTRUCTOR_TABLE),
            "lean_file": rel(LEAN_FILE),
            "result_md": rel(WORKSTREAM / "RESULT.md"),
        },
        "row_and_cell_counts": {
            "p342_rows": len(p342_rows),
            "p330_rows": len(p330_rows),
            "exact_attachments": exact_cells,
            "ambiguous_fail_closed_cells": status_counts["ambiguous_fail_closed"],
            "missing_fail_closed_cells": status_counts["missing_fail_closed"],
            "nonexact_cells": nonexact_cells,
        },
        "p330_attachment_counters": {
            "aggregate": aggregate,
            "by_family": by_family,
        },
        "blocker_class_counts": dict(sorted(blocker_counts.items())),
        "blocker_source_counts": dict(sorted(blocker_source_counts.items())),
        "no_promotion_counters": {
            "invented_joins": 0 if not any(bool_cell(r["invented_join"]) for r in p342_rows) else 1,
            "unsupported_factor_evidence_promotions": 0 if not any(bool_cell(r["unsupported_factor_promotion"]) for r in p342_rows) else 1,
            "p342_report_invented_joins": p342_report.get("no_promotion_counters", {}).get("p342_invented_joins"),
            "p342_report_unsupported_factor_evidence_promotions": p342_report.get("no_promotion_counters", {}).get("p342_unsupported_factor_evidence_promotions"),
        },
        "closed_vocabularies": {
            "attachment_status": ["exact_identity", "ambiguous_fail_closed", "missing_fail_closed"],
            "blocker_class": [
                "exact_identity_key_present",
                "endpoint_fanout_blocker",
                "missing_projection_identity_key",
                "coppersmith_aggregate_only_join_gap",
                "source_family_absent_no_source",
                "unclassified_fail_closed_no_identity",
            ],
            "identity_key_status": [
                "exact_identity_key",
                "ambiguous_no_exact_key",
                "missing_no_exact_key",
                "fanout_no_exact_key",
                "projection_missing_no_exact_key",
                "aggregate_only_no_row_identity",
                "source_family_absent",
                "unclassified_no_identity",
            ],
            "promotion_status": ["factor_evidence_promotion_allowed", "factor_evidence_promotion_denied"],
        },
        "lean": {
            "path": rel(LEAN_FILE),
            "import_policy": "imports only Std",
            "check": lean_result,
            "theorem_names": LEAN_THEOREMS,
            "proof_escape_scan": scan,
        },
        "self_test": {
            "status": "passed" if not failures else "failed",
            "checks": checks,
            "failures": failures,
            "manifest_consistency": "pending_update" if update_manifest else "not_checked_until_update_manifest",
        },
        "claim_boundary": (
            "Finite CPU-local P355 replay and Std-only Lean surface over named "
            "P342/P330/P320/P321/P333 artifacts only. The artifact verifies that "
            "the represented nonexact P342 attachment classes do not satisfy the "
            "Lean promotion predicate without an exact identity key; it does not "
            "assert factor recovery, endpoint discovery, Coppersmith execution, "
            "lattice/GNFS progress, or practical RSA breakage."
        ),
        "command_lines": [
            f"lean {rel(LEAN_FILE)}",
            f"rg -n \"s[o]rry|adm[i]t|ax[i]om|const[a]nt|uns[a]fe\" {rel(WORKSTREAM)}",
            f"python3 {rel(Path(__file__))} --self-test",
            f"python3 {rel(Path(__file__))} --self-test --update-manifest",
            f"python3 -m json.tool {rel(REPORT)} >/dev/null",
            f"python3 -m json.tool {rel(MANIFEST)} >/dev/null",
        ],
    }

    if not update_manifest and MANIFEST.exists():
        manifest_status = check_manifest(report)
        report["self_test"]["manifest_consistency"] = manifest_status["status"]
        report["manifest_consistency"] = manifest_status
        if manifest_status["status"] != "passed":
            report["status"] = "failed"
            report["self_test"]["status"] = "failed"
            report["self_test"]["failures"].extend(manifest_status["failures"])

    with REPORT.open("w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, sort_keys=True)
        f.write("\n")

    if update_manifest:
        update_manifest_file(report)
        manifest_status = check_manifest(report)
        report["self_test"]["manifest_consistency"] = manifest_status["status"]
        report["manifest_consistency"] = manifest_status
        if manifest_status["status"] != "passed":
            report["status"] = "failed"
            report["self_test"]["status"] = "failed"
            report["self_test"]["failures"].extend(manifest_status["failures"])
        with REPORT.open("w", encoding="utf-8") as f:
            json.dump(report, f, indent=2, sort_keys=True)
            f.write("\n")
        update_manifest_file(report)
        final_manifest_status = check_manifest(report)
        if final_manifest_status["status"] != "passed":
            report["status"] = "failed"
            report["self_test"]["status"] = "failed"
            report["self_test"]["manifest_consistency"] = final_manifest_status["status"]
            report["manifest_consistency"] = final_manifest_status
            report["self_test"]["failures"].extend(final_manifest_status["failures"])
            with REPORT.open("w", encoding="utf-8") as f:
                json.dump(report, f, indent=2, sort_keys=True)
                f.write("\n")
            update_manifest_file(report)

    return report, report["self_test"]["failures"]


def output_digest_map(report: dict) -> dict[str, str]:
    output_paths = [
        Path(__file__),
        REPORT,
        CONSTRUCTOR_TABLE,
        LEAN_FILE,
        WORKSTREAM / "RESULT.md",
    ]
    existing = [p for p in output_paths if p.exists()]
    return {rel(p): sha256(p) for p in existing}


def update_manifest_file(report: dict) -> None:
    if MANIFEST.exists():
        manifest = read_json(MANIFEST)
    else:
        manifest = {"problem": "problem_355", "artifacts": []}
    manifest["problem"] = "problem_355"
    manifest.setdefault("artifacts", [])
    entry = {
        "work_order_id": "P355-W01-cross-family-missing-identity-blocker-lean-surface",
        "status": report["status"],
        "input_paths": report["input_paths"],
        "output_paths": report["output_paths"],
        "command_lines": report["command_lines"],
        "source_sha256": report["input_sha256"],
        "output_sha256": output_digest_map(report),
        "row_and_cell_counts": report["row_and_cell_counts"],
        "blocker_class_counts": report["blocker_class_counts"],
        "no_promotion_counters": report["no_promotion_counters"],
        "lean_theorem_names": report["lean"]["theorem_names"],
        "lean_check_status": report["lean"]["check"]["status"],
        "proof_escape_scan_status": report["lean"]["proof_escape_scan"]["status"],
        "self_test_status": report["self_test"]["status"],
        "claim_boundary_summary": report["claim_boundary"],
    }
    manifest["artifacts"] = [
        item for item in manifest["artifacts"]
        if item.get("work_order_id") != entry["work_order_id"]
    ]
    manifest["artifacts"].append(entry)
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    with MANIFEST.open("w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, sort_keys=True)
        f.write("\n")


def check_manifest(report: dict) -> dict:
    failures = []
    if not MANIFEST.exists():
        return {"status": "failed", "failures": ["manifest missing"]}
    manifest = read_json(MANIFEST)
    entries = [
        item for item in manifest.get("artifacts", [])
        if item.get("work_order_id") == "P355-W01-cross-family-missing-identity-blocker-lean-surface"
    ]
    if len(entries) != 1:
        failures.append(f"expected one P355-W01 manifest entry, found {len(entries)}")
    else:
        entry = entries[0]
        if entry.get("input_paths") != report["input_paths"]:
            failures.append("manifest input paths drift")
        if entry.get("row_and_cell_counts") != report["row_and_cell_counts"]:
            failures.append("manifest row/cell counts drift")
        if entry.get("blocker_class_counts") != report["blocker_class_counts"]:
            failures.append("manifest blocker counts drift")
        if entry.get("lean_check_status") != "passed":
            failures.append("manifest Lean status is not passed")
        if entry.get("proof_escape_scan_status") != "passed":
            failures.append("manifest proof escape scan status is not passed")
        for path, digest in entry.get("source_sha256", {}).items():
            current = sha256(ROOT / path)
            if current != digest:
                failures.append(f"source digest drift for {path}")
    return {"status": "passed" if not failures else "failed", "failures": failures}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true", help="run all fail-closed checks")
    parser.add_argument("--update-manifest", action="store_true", help="write/update P355 artifact manifest")
    args = parser.parse_args(argv)
    report, failures = build_report(update_manifest=args.update_manifest)
    if args.self_test:
        print(json.dumps({"status": report["self_test"]["status"], "failures": failures}, indent=2, sort_keys=True))
    else:
        print(json.dumps({"status": report["status"], "report": rel(REPORT)}, indent=2, sort_keys=True))
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
