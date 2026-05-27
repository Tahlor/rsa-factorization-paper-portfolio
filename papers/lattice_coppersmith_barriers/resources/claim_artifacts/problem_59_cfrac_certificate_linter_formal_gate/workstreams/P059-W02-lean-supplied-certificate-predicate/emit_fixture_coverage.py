#!/usr/bin/env python3
"""Emit a compact W01 fixture coverage table for the P059 W02 Lean file."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
WORKSTREAM = Path(__file__).resolve().parent
FIXTURE_PATH = (
    ROOT
    / "problem_59_cfrac_certificate_linter_formal_gate"
    / "workstreams"
    / "P059-W01-cfrac-certificate-linter-fixtures"
    / "cfrac_certificate_linter_fixtures.json"
)
OUTPUT_PATH = WORKSTREAM / "fixture_coverage.md"

LEAN_THEOREMS = {
    "w04_compact_repair_32-0_factor_recovery_sample_0": [
        "w04_compact_repair_32_0_sample_0_accepts"
    ],
    "w04_compact_repair_32-0_factor_recovery_sample_2": [
        "w04_compact_repair_32_0_sample_2_accepts"
    ],
    "w04_corrected_certificate_0_32-0": [
        "w04_corrected_certificate_0_32_0_accepts"
    ],
    "w04_corrected_certificate_16334_40-0": [
        "w04_corrected_certificate_16334_40_0_accepts"
    ],
    "w04_corrected_certificate_19051_48-0": [
        "w04_corrected_certificate_19051_48_0_accepts"
    ],
    "w04_corrected_certificate_19570_56-0": [
        "w04_corrected_certificate_19570_56_0_accepts"
    ],
    "w03_original_malformed_32-0_factor_recovery_sample_0": [
        "w03_original_malformed_32_0_sample_0_square_mismatch",
        "w03_original_malformed_32_0_sample_0_not_accepted",
    ],
    "w03_original_malformed_32-1_factor_recovery_sample_0": [
        "w03_original_malformed_32_1_sample_0_square_mismatch",
        "w03_original_malformed_32_1_sample_0_not_accepted",
    ],
    "w04_compact_trivial_32-0_factor_recovery_sample_1": [
        "w04_compact_trivial_32_0_sample_1_strict_bounds_reject",
        "w04_compact_trivial_32_0_sample_1_not_accepted",
    ],
    "deliberate_mismatched_declared_gcd": [
        "deliberate_declared_gcd_mismatch_reject",
        "deliberate_declared_gcd_mismatch_not_accepted",
    ],
    "deliberate_failed_strict_nontrivial_bounds": [
        "deliberate_failed_strict_bounds_reject",
        "deliberate_failed_strict_bounds_not_accepted",
    ],
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_cases() -> list[dict]:
    data = json.loads(FIXTURE_PATH.read_text())
    return list(data["cases"])


def branch_repr(row: dict) -> str:
    branch = row.get("branch")
    if branch == "minus":
        return "Branch.minus"
    if branch == "plus":
        return "Branch.plus"
    return "not encoded"


def row_status(row: dict) -> tuple[str, str]:
    theorem_names = LEAN_THEOREMS.get(row["id"], [])
    if theorem_names:
        return "Lean theorem", ", ".join(f"`{name}`" for name in theorem_names)
    if not row.get("lean_ready"):
        return "schema boundary only", "missing field or branch outside the Lean branch type"
    return "covered by W01 replay", "not selected for W02 theorem table"


def render_table(cases: list[dict]) -> str:
    lines = [
        "# P059-W02 Fixture Coverage",
        "",
        f"W01 fixture SHA256: `{sha256(FIXTURE_PATH)}`",
        "",
        "| row id | class | expected | branch | N | x | y | declared d | W02 mapping |",
        "| --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- |",
    ]
    for row in cases:
        status, detail = row_status(row)
        lines.append(
            "| {id} | {row_class} | {expected}/{reason} | {branch} | {N} | {x} | "
            "{y} | {d} | {status}: {detail} |".format(
                id=row["id"],
                row_class=row["row_class"],
                expected=row["expected_outcome"],
                reason=row["expected_reason_code"],
                branch=branch_repr(row),
                N=row["N"],
                x=row["x"],
                y=row["y"],
                d=row["declared_d"],
                status=status,
                detail=detail,
            )
        )
    lines.append("")
    return "\n".join(lines)


def self_test(cases: list[dict]) -> dict:
    accepted = [row for row in cases if row["expected_outcome"] == "accept"]
    theorem_rows = [row for row in cases if row["id"] in LEAN_THEOREMS]
    missing = [
        row["id"]
        for row in accepted
        if row.get("lean_ready") and row["id"] not in LEAN_THEOREMS
    ]
    required = {
        "w04_compact_repair_32-0_factor_recovery_sample_0",
        "w04_corrected_certificate_0_32-0",
        "w03_original_malformed_32-0_factor_recovery_sample_0",
        "w04_compact_trivial_32-0_factor_recovery_sample_1",
    }
    missing_required = sorted(required.difference(row["id"] for row in theorem_rows))
    result = {
        "fixture_rows": len(cases),
        "accepted_rows": len(accepted),
        "lean_theorem_rows": len(theorem_rows),
        "accepted_lean_ready_without_theorem": missing,
        "missing_required_rows": missing_required,
        "fixture_sha256": sha256(FIXTURE_PATH),
        "output_path": str(OUTPUT_PATH.relative_to(ROOT)),
    }
    if missing or missing_required:
        raise SystemExit(json.dumps(result, indent=2, sort_keys=True))
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    cases = load_cases()
    OUTPUT_PATH.write_text(render_table(cases))
    if args.self_test:
        print(json.dumps(self_test(cases), indent=2, sort_keys=True))
    else:
        print(str(OUTPUT_PATH.relative_to(ROOT)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
