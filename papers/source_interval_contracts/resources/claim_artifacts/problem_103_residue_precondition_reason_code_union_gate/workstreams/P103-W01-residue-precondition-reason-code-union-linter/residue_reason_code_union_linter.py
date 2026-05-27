#!/usr/bin/env python3
"""Fail-closed P103 reason-code union linter for retained residue reports."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
WORKSTREAM_ID = "P103-W01-residue-precondition-reason-code-union-linter"
WORKSTREAM_DIR = ROOT / "problem_103_residue_precondition_reason_code_union_gate" / "workstreams" / WORKSTREAM_ID
REPORT_PATH = WORKSTREAM_DIR / "residue_precondition_reason_code_union_report.json"
SCHEMA_NOTE_PATH = WORKSTREAM_DIR / "NORMALIZED_REASON_CODE_SCHEMA.md"

P076_PATH = ROOT / "problem_76_nonunit_product_residue_gcd_precondition_gate" / "workstreams" / "P076-W01-nonunit-product-residue-gcd-precondition-gate" / "nonunit_product_residue_gcd_gate_report.json"
P083_W01_PATH = ROOT / "problem_83_noncoprime_residue_modulus_overlap_gate" / "workstreams" / "P083-W01-lcm-overlap-residue-gate" / "lcm_overlap_residue_report.json"
P083_W02_PATH = ROOT / "problem_83_noncoprime_residue_modulus_overlap_gate" / "workstreams" / "P083-W02-manuscript-table-boundary-note" / "p083_w02_summary.json"
P086_PATH = ROOT / "problem_86_modular_sqrt_nonunit_crt_precondition_gate" / "workstreams" / "P086-W01-sqrt-nonunit-crt-precondition-replay" / "sqrt_nonunit_crt_precondition_replay.json"

EXPECTED = {
    "P076": {
        "row_count": 26,
        "nonunit_rows": 16,
        "unit_rows": 10,
        "classification_mismatch_count": 0,
    },
    "P083_W01": {
        "counted_rows": 216,
        "nonunit_counted_rows": 0,
        "mismatch_count": 0,
        "max_naive_overcount_ratio": 8.0,
    },
    "P086": {
        "row_count": 44,
        "coprime_crt_sqrt_branch_ambiguity_rows": 24,
        "nonunit_direct_gcd_baseline_rows": 20,
        "classification_mismatch_count": 0,
    },
}

REASON_CODE_SCHEMA = {
    "unit_public_product_ambiguity": "P076 gcd(N,M)=1 unit-product rows inherited from the P022/P070 phi(M) ambiguity baseline.",
    "nonunit_direct_gcd": "Rows whose retained source evidence has gcd(N,M)>1 or equivalent nonunit public-modulus evidence; treated only as direct gcd/precondition baselines.",
    "coprime_crt_sqrt_branch_ambiguity": "P086 gcd(N,M)=1 modular-square-root rows with retained CRT branch ambiguity evidence.",
    "lcm_overlap_no_double_counting": "P083 counted rows whose retained lcm fields check direct-lcm and overlap-aware composed counts without mismatch.",
    "skipped_nonunit_baseline": "Reserved for retained skipped nonunit baseline rows; expected count is zero in the named P083 W01 input.",
    "unsupported_source": "Fail-closed label for rows missing required retained fields or exposing an unrecognized classification contract.",
}


class LintError(Exception):
    pass


def rel(path: Path) -> str:
    return path.resolve().relative_to(ROOT).as_posix()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_json(path: Path) -> Any:
    if not path.exists():
        raise LintError(f"missing input: {rel(path)}")
    try:
        with path.open("r", encoding="utf-8") as fh:
            return json.load(fh)
    except json.JSONDecodeError as exc:
        raise LintError(f"invalid JSON in {rel(path)}: {exc}") from exc


def require_mapping(obj: Any, path: Path) -> dict[str, Any]:
    if not isinstance(obj, dict):
        raise LintError(f"top-level JSON is not an object: {rel(path)}")
    return obj


def require_list(container: dict[str, Any], key: str, path: Path) -> list[Any]:
    value = container.get(key)
    if not isinstance(value, list):
        raise LintError(f"{rel(path)} lacks list field {key!r}")
    return value


def require_dict(container: dict[str, Any], key: str, path: Path) -> dict[str, Any]:
    value = container.get(key)
    if not isinstance(value, dict):
        raise LintError(f"{rel(path)} lacks object field {key!r}")
    return value


def row_blockers(row: dict[str, Any], required: list[str], source: str, idx: int) -> list[str]:
    return [f"{source}[{idx}] missing {key}" for key in required if key not in row]


def mismatch_true(flags: Any) -> bool:
    if isinstance(flags, bool):
        return flags
    if isinstance(flags, dict):
        return any(bool(v) for v in flags.values())
    return bool(flags)


def synth_id(source: str, idx: int) -> str:
    return f"{source}:rows:{idx:04d}"


def append_p076_rows(report: dict[str, Any], rows: list[dict[str, Any]], blockers: list[str]) -> None:
    path = rel(P076_PATH)
    for idx, row in enumerate(rows):
        if not isinstance(row, dict):
            blockers.append(f"P076[{idx}] row is not an object")
            continue
        missing = row_blockers(row, ["sample_id", "classification", "baseline_label", "gcd_N_M", "mismatch_flags", "N", "M"], "P076", idx)
        blockers.extend(missing)

        classification = row.get("classification")
        gcd_value = row.get("gcd_N_M")
        normalized = "unsupported_source"
        if not missing:
            if classification == "unit_product_ambiguity" and gcd_value == 1:
                normalized = "unit_public_product_ambiguity"
            elif classification == "direct_gcd_baseline" and isinstance(gcd_value, int) and gcd_value > 1:
                normalized = "nonunit_direct_gcd"
            else:
                blockers.append(f"P076[{idx}] unsupported classification/gcd combination: {classification!r}, gcd_N_M={gcd_value!r}")

        report["normalized_rows"].append(
            {
                "normalized_row_id": synth_id("P076", idx),
                "source_problem": "P076",
                "source_path": path,
                "source_section": "rows",
                "source_row_index": idx,
                "stable_identity": {
                    "sample_id": row.get("sample_id"),
                    "N": row.get("N"),
                    "M": row.get("M"),
                },
                "source_classification": classification,
                "original_reason_or_baseline": row.get("baseline_label"),
                "normalized_reason_code": normalized,
                "gcd_fields": {
                    "gcd_N_M": gcd_value,
                    "gcd_divides_M": row.get("gcd_divides_M"),
                    "gcd_divides_N": row.get("gcd_divides_N"),
                    "gcd_less_than_N": row.get("gcd_less_than_N"),
                    "fixture_gcd_metadata": row.get("fixture_gcd_metadata"),
                },
                "lcm_fields": None,
                "lcm_overlap_status": "not_applicable",
                "inherited_mismatch_status": {
                    "has_mismatch": mismatch_true(row.get("mismatch_flags")),
                    "flags": row.get("mismatch_flags"),
                },
                "source_field_blockers": missing,
            }
        )


def append_p083_rows(report: dict[str, Any], rows: list[dict[str, Any]], blockers: list[str]) -> None:
    path = rel(P083_W01_PATH)
    required = [
        "sample_id",
        "configuration",
        "family",
        "gcd_N_lcm",
        "gcd_checks",
        "lcm",
        "component_moduli",
        "direct_lcm_count",
        "overlap_aware_composed_count",
        "mismatch",
        "mismatch_count",
        "naive_overcount_ratio",
        "source_labels",
        "verification",
    ]
    for idx, row in enumerate(rows):
        if not isinstance(row, dict):
            blockers.append(f"P083_W01[{idx}] row is not an object")
            continue
        missing = row_blockers(row, required, "P083_W01", idx)
        blockers.extend(missing)
        normalized = "unsupported_source"
        if not missing:
            verification = row.get("verification")
            if (
                row.get("gcd_N_lcm") == 1
                and row.get("mismatch") is False
                and row.get("mismatch_count") == 0
                and isinstance(verification, dict)
                and verification.get("direct_equals_overlap_aware_composed") is True
            ):
                normalized = "lcm_overlap_no_double_counting"
            else:
                blockers.append(f"P083_W01[{idx}] unsupported lcm-overlap status")

        report["normalized_rows"].append(
            {
                "normalized_row_id": synth_id("P083_W01", idx),
                "source_problem": "P083",
                "source_path": path,
                "source_section": "rows",
                "source_row_index": idx,
                "stable_identity": {
                    "sample_id": row.get("sample_id"),
                    "configuration": row.get("configuration"),
                    "family": row.get("family"),
                    "lcm": row.get("lcm"),
                },
                "source_classification": "lcm_overlap_counted_row",
                "original_reason_or_baseline": row.get("family"),
                "normalized_reason_code": normalized,
                "gcd_fields": {
                    "gcd_N_lcm": row.get("gcd_N_lcm"),
                    "gcd_checks": row.get("gcd_checks"),
                },
                "lcm_fields": {
                    "lcm": row.get("lcm"),
                    "component_moduli": row.get("component_moduli"),
                    "component_moduli_are_pairwise_coprime": row.get("component_moduli_are_pairwise_coprime"),
                    "direct_lcm_count": row.get("direct_lcm_count"),
                    "overlap_aware_composed_count": row.get("overlap_aware_composed_count"),
                    "naive_component_product_count": row.get("naive_component_product_count"),
                    "naive_overcount_difference": row.get("naive_overcount_difference"),
                    "naive_overcount_ratio": row.get("naive_overcount_ratio"),
                    "source_labels": row.get("source_labels"),
                    "source_label_requirement_met": row.get("source_label_requirement_met"),
                },
                "lcm_overlap_status": {
                    "direct_equals_overlap_aware_composed": (row.get("verification") or {}).get("direct_equals_overlap_aware_composed")
                    if isinstance(row.get("verification"), dict)
                    else None,
                    "product_only_lcm_count_equals_phi_lcm": (row.get("verification") or {}).get("product_only_lcm_count_equals_phi_lcm")
                    if isinstance(row.get("verification"), dict)
                    else None,
                },
                "inherited_mismatch_status": {
                    "has_mismatch": bool(row.get("mismatch")) or row.get("mismatch_count") not in (0, None),
                    "mismatch": row.get("mismatch"),
                    "mismatch_count": row.get("mismatch_count"),
                    "mismatch_examples": row.get("mismatch_examples"),
                },
                "source_field_blockers": missing,
            }
        )


def append_p086_rows(report: dict[str, Any], rows: list[dict[str, Any]], blockers: list[str]) -> None:
    path = rel(P086_PATH)
    for idx, row in enumerate(rows):
        if not isinstance(row, dict):
            blockers.append(f"P086[{idx}] row is not an object")
            continue
        missing = row_blockers(row, ["sample_id", "classification", "reason_code", "gcd_N_M", "mismatch_flags", "mismatch_flag", "N", "modulus_data"], "P086", idx)
        blockers.extend(missing)
        classification = row.get("classification")
        gcd_value = row.get("gcd_N_M")
        normalized = "unsupported_source"
        if not missing:
            if classification == "coprime_crt_sqrt_branch_ambiguity" and gcd_value == 1:
                normalized = "coprime_crt_sqrt_branch_ambiguity"
            elif classification == "nonunit_direct_gcd_baseline" and isinstance(gcd_value, int) and gcd_value > 1:
                normalized = "nonunit_direct_gcd"
            else:
                blockers.append(f"P086[{idx}] unsupported classification/gcd combination: {classification!r}, gcd_N_M={gcd_value!r}")

        modulus_data = row.get("modulus_data") if isinstance(row.get("modulus_data"), dict) else {}
        report["normalized_rows"].append(
            {
                "normalized_row_id": synth_id("P086", idx),
                "source_problem": "P086",
                "source_path": path,
                "source_section": "rows",
                "source_row_index": idx,
                "stable_identity": {
                    "sample_id": row.get("sample_id"),
                    "N": row.get("N"),
                    "M": modulus_data.get("M"),
                },
                "source_classification": classification,
                "original_reason_or_baseline": row.get("reason_code"),
                "normalized_reason_code": normalized,
                "gcd_fields": {
                    "gcd_N_M": gcd_value,
                    "gcd_divides_M": row.get("gcd_divides_M"),
                    "gcd_divides_N": row.get("gcd_divides_N"),
                    "fixture_gcd_metadata": row.get("fixture_gcd_metadata"),
                    "modulus_data": row.get("modulus_data"),
                },
                "lcm_fields": None,
                "lcm_overlap_status": "not_applicable",
                "inherited_mismatch_status": {
                    "has_mismatch": bool(row.get("mismatch_flag")) or mismatch_true(row.get("mismatch_flags")),
                    "mismatch_flag": row.get("mismatch_flag"),
                    "flags": row.get("mismatch_flags"),
                },
                "source_field_blockers": missing,
            }
        )


def compare_aggregates(report: dict[str, Any], blockers: list[str]) -> None:
    p076 = report["source_aggregates"].get("P076", {})
    p083 = report["source_aggregates"].get("P083_W01", {})
    p083_w02 = report["p083_w02_aggregate_summary"].get("aggregate", {})
    p086 = report["source_aggregates"].get("P086", {})

    checks: dict[str, dict[str, Any]] = {}

    def add_check(name: str, actual: Any, expected: Any) -> None:
        passed = actual == expected
        checks[name] = {"actual": actual, "expected": expected, "passed": passed}
        if not passed:
            blockers.append(f"aggregate check failed: {name}: expected {expected!r}, got {actual!r}")

    for key, expected in EXPECTED["P076"].items():
        add_check(f"P076.{key}", p076.get(key), expected)
    for key, expected in EXPECTED["P083_W01"].items():
        add_check(f"P083_W01.{key}", p083.get(key), expected)
    for key, expected in EXPECTED["P086"].items():
        add_check(f"P086.{key}", p086.get(key), expected)

    w02_pairs = {
        "counted_rows": "counted_rows",
        "nonunit_counted_rows": "nonunit_counted_rows",
        "direct_lcm_composed_mismatch_count": "mismatch_count",
        "max_naive_overcount_ratio": "max_naive_overcount_ratio",
        "max_naive_overcount_difference": "max_naive_overcount_difference",
        "product_only_phi_lcm_mismatch_count": "product_only_phi_mismatch_count",
        "singleton_or_high_shrinkage_source_label_violations": "singleton_or_high_shrinkage_source_label_violations",
        "skipped_direct_gcd_baseline_rows": "skipped_direct_gcd_baseline_rows",
        "sample_count": "sample_count",
    }
    for w02_key, w01_key in w02_pairs.items():
        add_check(f"P083_W02_agrees.{w02_key}", p083_w02.get(w02_key), p083.get(w01_key))

    verification = report["p083_w02_aggregate_summary"].get("verification", {})
    add_check("P083_W02.verification.passed", verification.get("passed"), True)
    aggregate_matches = verification.get("aggregate_matches_w01_report")
    if isinstance(aggregate_matches, dict):
        aggregate_matches_pass = all(value is True for value in aggregate_matches.values())
    else:
        aggregate_matches_pass = aggregate_matches is True
    add_check("P083_W02.verification.aggregate_matches_w01_report", aggregate_matches_pass, True)

    report["aggregate_expectation_checks"] = checks


def compute_counts(report: dict[str, Any], blockers: list[str]) -> None:
    rows = report["normalized_rows"]
    source_counts = Counter(row["source_problem"] for row in rows)
    reason_counts = Counter(row["normalized_reason_code"] for row in rows)
    classification_counts = Counter(str(row.get("source_classification")) for row in rows)
    original_label_counts = Counter(str(row.get("original_reason_or_baseline")) for row in rows)
    mismatch_rows = [row["normalized_row_id"] for row in rows if row["inherited_mismatch_status"].get("has_mismatch")]
    blocker_rows = [row["normalized_row_id"] for row in rows if row.get("source_field_blockers")]

    exclusivity_failures: list[str] = []
    for row in rows:
        reason = row["normalized_reason_code"]
        source = row["source_problem"]
        gcd_fields = row.get("gcd_fields") or {}
        if source in {"P076", "P086"}:
            gcd_value = gcd_fields.get("gcd_N_M")
            if isinstance(gcd_value, int) and gcd_value > 1 and reason != "nonunit_direct_gcd":
                exclusivity_failures.append(f"{row['normalized_row_id']} nonunit gcd_N_M={gcd_value} labelled {reason}")
            if gcd_value == 1 and reason == "nonunit_direct_gcd":
                exclusivity_failures.append(f"{row['normalized_row_id']} gcd_N_M=1 labelled nonunit_direct_gcd")
        if source == "P083":
            if reason != "lcm_overlap_no_double_counting":
                exclusivity_failures.append(f"{row['normalized_row_id']} P083 row labelled {reason}")
            if gcd_fields.get("gcd_N_lcm") != 1:
                exclusivity_failures.append(f"{row['normalized_row_id']} P083 gcd_N_lcm={gcd_fields.get('gcd_N_lcm')!r}")
        if source == "P086" and row.get("source_classification") == "coprime_crt_sqrt_branch_ambiguity" and reason != "coprime_crt_sqrt_branch_ambiguity":
            exclusivity_failures.append(f"{row['normalized_row_id']} P086 coprime CRT row labelled {reason}")

    if exclusivity_failures:
        blockers.extend(exclusivity_failures)

    report["aggregate_counts"] = {
        "by_source_problem": dict(sorted(source_counts.items())),
        "by_normalized_reason_code": dict(sorted(reason_counts.items())),
        "by_original_classification": dict(sorted(classification_counts.items())),
        "by_original_reason_or_baseline": dict(sorted(original_label_counts.items())),
        "source_field_blocker_rows": blocker_rows,
        "source_field_blocker_count": len(blocker_rows),
        "inherited_mismatch_drift": {
            "count": len(mismatch_rows),
            "row_ids": mismatch_rows,
        },
        "classification_exclusivity": {
            "failure_count": len(exclusivity_failures),
            "failures": exclusivity_failures,
        },
    }


def build_report() -> dict[str, Any]:
    p076 = require_mapping(load_json(P076_PATH), P076_PATH)
    p083 = require_mapping(load_json(P083_W01_PATH), P083_W01_PATH)
    p083_w02 = require_mapping(load_json(P083_W02_PATH), P083_W02_PATH)
    p086 = require_mapping(load_json(P086_PATH), P086_PATH)

    source_inputs = [
        {"source": "P076", "path": rel(P076_PATH), "sha256": sha256_file(P076_PATH)},
        {"source": "P083_W01", "path": rel(P083_W01_PATH), "sha256": sha256_file(P083_W01_PATH)},
        {"source": "P083_W02", "path": rel(P083_W02_PATH), "sha256": sha256_file(P083_W02_PATH)},
        {"source": "P086", "path": rel(P086_PATH), "sha256": sha256_file(P086_PATH)},
    ]
    blockers: list[str] = []
    report: dict[str, Any] = {
        "schema_version": "p103_residue_reason_code_union_v1",
        "artifact": "residue_precondition_reason_code_union_report",
        "workstream_id": WORKSTREAM_ID,
        "claim_boundary": "Finite retained toy RSA-style semiprime rows from named P076/P083/P086 local JSON reports only; no practical RSA break or new leakage method is claimed.",
        "command_lines": {
            "self_test": f"python3 {rel(Path(__file__).resolve())} --self-test",
            "write_json": f"python3 {rel(Path(__file__).resolve())} --write-json",
        },
        "source_inputs": source_inputs,
        "normalized_reason_code_schema": REASON_CODE_SCHEMA,
        "source_aggregates": {
            "P076": require_dict(p076, "aggregate", P076_PATH),
            "P083_W01": require_dict(p083, "aggregate", P083_W01_PATH),
            "P086": require_dict(p086, "aggregate", P086_PATH),
        },
        "p083_w02_aggregate_summary": {
            "path": rel(P083_W02_PATH),
            "aggregate": require_dict(p083_w02, "aggregate", P083_W02_PATH),
            "verification": require_dict(p083_w02, "verification", P083_W02_PATH),
            "manuscript_row_count": len(require_list(p083_w02, "manuscript_rows", P083_W02_PATH)),
        },
        "normalized_rows": [],
    }

    append_p076_rows(report, require_list(p076, "rows", P076_PATH), blockers)
    append_p083_rows(report, require_list(p083, "rows", P083_W01_PATH), blockers)
    skipped = p083.get("skipped_rows")
    if not isinstance(skipped, list):
        blockers.append(f"{rel(P083_W01_PATH)} lacks list field 'skipped_rows'")
    elif skipped:
        blockers.append(f"P083_W01 has unexpected skipped_rows count {len(skipped)}")
    append_p086_rows(report, require_list(p086, "rows", P086_PATH), blockers)

    compare_aggregates(report, blockers)
    compute_counts(report, blockers)
    report["source_field_blockers"] = blockers
    report["pass"] = len(blockers) == 0
    return report


def write_schema_note(report: dict[str, Any]) -> None:
    lines = [
        "# Normalized Reason-Code Schema",
        "",
        "This note describes the compact P103 table emitted by `residue_reason_code_union_linter.py`.",
        "Rows are finite retained rows from the named local P076, P083, and P086 JSON reports.",
        "",
        "## Reason Codes",
        "",
    ]
    for code, meaning in report["normalized_reason_code_schema"].items():
        lines.append(f"- `{code}`: {meaning}")
    lines.extend(
        [
            "",
            "## Row Identity",
            "",
            "Each row uses a synthesized `normalized_row_id` of the form `<source>:rows:<zero-padded-index>`, plus `source_path` and `source_row_index` so the retained source row can be inspected without regenerated data.",
            "",
            "## Required Retained Fields",
            "",
            "- P076 rows require `sample_id`, `classification`, `baseline_label`, `gcd_N_M`, `mismatch_flags`, `N`, and `M`.",
            "- P083 W01 counted rows require lcm/gcd/mismatch fields: `sample_id`, `configuration`, `family`, `gcd_N_lcm`, `gcd_checks`, `lcm`, `component_moduli`, direct/composed counts, `mismatch`, `mismatch_count`, `naive_overcount_ratio`, `source_labels`, and `verification`.",
            "- P083 W02 is used only for aggregate and manuscript-packaging cross-checks against W01.",
            "- P086 rows require `sample_id`, `classification`, `reason_code`, `gcd_N_M`, `mismatch_flags`, `mismatch_flag`, `N`, and `modulus_data`.",
            "",
            "## Claim Boundary",
            "",
            report["claim_boundary"],
            "",
        ]
    )
    SCHEMA_NOTE_PATH.write_text("\n".join(lines), encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="fail if retained-field union checks do not pass")
    parser.add_argument("--write-json", action="store_true", help="write the compact JSON report and schema note")
    args = parser.parse_args(argv)

    try:
        report = build_report()
    except LintError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if args.write_json:
        WORKSTREAM_DIR.mkdir(parents=True, exist_ok=True)
        REPORT_PATH.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        write_schema_note(report)

    if args.self_test and not report["pass"]:
        print(json.dumps({"pass": False, "blockers": report["source_field_blockers"]}, indent=2), file=sys.stderr)
        return 1

    print(
        json.dumps(
            {
                "pass": report["pass"],
                "row_count": len(report["normalized_rows"]),
                "reason_counts": report["aggregate_counts"]["by_normalized_reason_code"],
                "inherited_mismatch_drift": report["aggregate_counts"]["inherited_mismatch_drift"]["count"],
                "source_field_blocker_count": report["aggregate_counts"]["source_field_blocker_count"],
            },
            sort_keys=True,
        )
    )
    return 0 if report["pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
