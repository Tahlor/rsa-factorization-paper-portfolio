#!/usr/bin/env python3
"""Replay P016-W02 final-row ambiguity fixtures and emit Lean witnesses.

This script performs only CPU-local validation over the existing P016-W02 JSON
certificate. It does not generate new semiprimes, modulus families, or search
rows.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[3]
WORKSTREAM = Path(__file__).resolve().parent
SOURCE_CERTIFICATE = (
    REPO_ROOT
    / "problem_16_modular_square_root_lift_gate"
    / "workstreams"
    / "P016-W02-final-row-ambiguity-certificate"
    / "final_row_ambiguity_certificate.json"
)
LEAN_OUT = WORKSTREAM / "final_row_public_predicate_witnesses.lean"
SUMMARY_OUT = WORKSTREAM / "replay_summary.json"
COVERAGE_OUT = WORKSTREAM / "coverage_table.md"


def square_residue_witnesses(modulus: int) -> dict[int, int]:
    witnesses: dict[int, int] = {}
    for y in range(modulus):
        witnesses.setdefault((y * y) % modulus, y)
    return witnesses


def public_residue(n_value: int, modulus: int, residue: int) -> int:
    return (residue * residue - n_value) % modulus


def allowed_public_residues(n_value: int, modulus: int, square_residues: set[int]) -> list[int]:
    return [
        residue
        for residue in range(modulus)
        if public_residue(n_value, modulus, residue) in square_residues
    ]


def safe_name(text: str) -> str:
    return (
        text.replace("^", "_pow_")
        .replace("*", "_")
        .replace("-", "_")
        .replace("/", "_")
        .replace(" ", "_")
    )


def load_certificate(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def verify_rows(certificate: dict[str, Any]) -> tuple[list[dict[str, Any]], list[str]]:
    rows = certificate["rows"]
    mismatches: list[str] = []
    verified_rows: list[dict[str, Any]] = []

    for idx, row in enumerate(rows):
        n_value = int(row["N"])
        modulus = int(row["M"])
        r_true = int(row["true_midpoint_residue"])
        r_witness = int(row["witness_residue"])
        recorded_true = int(row["compatible_square_residues"]["true_midpoint"])
        recorded_witness = int(row["compatible_square_residues"]["witness"])

        square_witnesses = square_residue_witnesses(modulus)
        square_residues = set(square_witnesses)
        allowed_residues = allowed_public_residues(n_value, modulus, square_residues)
        true_public_residue = public_residue(n_value, modulus, r_true)
        witness_public_residue = public_residue(n_value, modulus, r_witness)

        row_mismatches: list[str] = []
        for flag_name, flag_value in sorted(row["verification_flags"].items()):
            if flag_value is not True:
                row_mismatches.append(f"verification flag {flag_name} is {flag_value!r}")
        if len(allowed_residues) != int(row["allowed_count"]):
            row_mismatches.append(
                "allowed_count recomputed "
                f"{len(allowed_residues)} != recorded {row['allowed_count']}"
            )
        expected_density = len(allowed_residues) / modulus
        if abs(expected_density - float(row["density"])) > 1e-15:
            row_mismatches.append(
                f"density recomputed {expected_density} != recorded {row['density']}"
            )
        if true_public_residue != recorded_true:
            row_mismatches.append(
                f"true public residue recomputed {true_public_residue} != recorded {recorded_true}"
            )
        if witness_public_residue != recorded_witness:
            row_mismatches.append(
                "witness public residue recomputed "
                f"{witness_public_residue} != recorded {recorded_witness}"
            )
        if recorded_true not in square_residues:
            row_mismatches.append(f"true residue {recorded_true} is not a square modulo {modulus}")
        if recorded_witness not in square_residues:
            row_mismatches.append(
                f"witness residue {recorded_witness} is not a square modulo {modulus}"
            )
        if r_true % modulus == r_witness % modulus:
            row_mismatches.append("true and witness residues are not distinct modulo M")

        base = (
            f"row_{idx:02d}_{safe_name(row['modulus_family'])}"
            f"_bits{row['bit_size']}_sample{row['sample_id']}"
        )
        row_record = {
            "index": idx,
            "name": base,
            "N": n_value,
            "M": modulus,
            "modulus_family": row["modulus_family"],
            "bit_size": row["bit_size"],
            "sample_id": row["sample_id"],
            "true_midpoint_residue": r_true,
            "witness_residue": r_witness,
            "true_public_residue": true_public_residue,
            "witness_public_residue": witness_public_residue,
            "true_square_witness": square_witnesses.get(recorded_true),
            "witness_square_witness": square_witnesses.get(recorded_witness),
            "mismatches": row_mismatches,
        }
        verified_rows.append(row_record)
        for mismatch in row_mismatches:
            mismatches.append(f"{base}: {mismatch}")

    return verified_rows, mismatches


def emit_lean(rows: list[dict[str, Any]], path: Path) -> None:
    lines = [
        "/-",
        "Generated by replay_emit_final_row_ambiguity.py from the P016-W02",
        "final-row ambiguity certificate. This finite file states only public",
        "predicate non-singleton witnesses for named certificate rows.",
        "-/",
        "",
        "namespace P062W01",
        "",
        "def IsSquareMod (M x : Nat) : Prop :=",
        "  exists y : Nat, y < M /\\ (y * y) % M = x % M",
        "",
        "def PublicPredicate (N M r : Nat) : Prop :=",
        "  IsSquareMod M ((r * r + M - (N % M)) % M)",
        "",
    ]

    for row in rows:
        name = row["name"]
        n_value = row["N"]
        modulus = row["M"]
        r_true = row["true_midpoint_residue"]
        r_witness = row["witness_residue"]
        y_true = row["true_square_witness"]
        y_witness = row["witness_square_witness"]
        if y_true is None or y_witness is None:
            raise ValueError(f"cannot emit Lean witness for {name}: missing square witness")

        lines.extend(
            [
                f"theorem {name}_true_public_predicate :",
                f"    PublicPredicate {n_value} {modulus} {r_true} := by",
                "  dsimp [PublicPredicate, IsSquareMod]",
                f"  exact Exists.intro {y_true} (And.intro (by native_decide) (by native_decide))",
                "",
                f"theorem {name}_witness_public_predicate :",
                f"    PublicPredicate {n_value} {modulus} {r_witness} := by",
                "  dsimp [PublicPredicate, IsSquareMod]",
                f"  exact Exists.intro {y_witness} (And.intro (by native_decide) (by native_decide))",
                "",
                f"theorem {name}_public_predicate_nonunique :",
                f"    PublicPredicate {n_value} {modulus} {r_true} /\\",
                f"    PublicPredicate {n_value} {modulus} {r_witness} /\\",
                f"    {r_true} % {modulus} != {r_witness} % {modulus} := by",
                f"  exact And.intro {name}_true_public_predicate",
                f"    (And.intro {name}_witness_public_predicate (by native_decide))",
                "",
            ]
        )

    lines.extend(["end P062W01", ""])
    path.write_text("\n".join(lines), encoding="utf-8")


def emit_coverage(rows: list[dict[str, Any]], path: Path) -> None:
    lines = [
        "# P062-W01 Fixture Coverage",
        "",
        "| row | bit_size | sample_id | modulus_family | M | N | true r | witness r | true square | witness square | theorem |",
        "| ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |",
    ]
    for row in rows:
        lines.append(
            "| {index} | {bit_size} | {sample_id} | `{modulus_family}` | {M} | {N} | "
            "{true_midpoint_residue} | {witness_residue} | {true_public_residue} | "
            "{witness_public_residue} | `{name}_public_predicate_nonunique` |".format(**row)
        )
    lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")


def write_summary(certificate: dict[str, Any], rows: list[dict[str, Any]], mismatches: list[str]) -> None:
    summary = {
        "source_certificate": str(SOURCE_CERTIFICATE.relative_to(REPO_ROOT)),
        "row_count": len(rows),
        "metadata_row_count": certificate["metadata"]["row_count"],
        "modulus_families": certificate["metadata"]["modulus_families"],
        "sample_grid": certificate["metadata"]["sample_grid"],
        "all_verification_flags_true": not mismatches,
        "fixture_mismatch_count": len(mismatches),
        "fixture_mismatches": mismatches,
        "lean_output": str(LEAN_OUT.relative_to(REPO_ROOT)),
        "coverage_output": str(COVERAGE_OUT.relative_to(REPO_ROOT)),
        "checked_theorem_count": len(rows) * 3,
        "nonunique_theorems": [f"{row['name']}_public_predicate_nonunique" for row in rows],
        "smallest_row_theorem": f"{rows[0]['name']}_public_predicate_nonunique",
        "claim_boundary": (
            "finite public-predicate non-singleton witnesses for the named P016-W02 rows only"
        ),
    }
    SUMMARY_OUT.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true", help="validate source rows and emit outputs")
    parser.add_argument("--no-emit", action="store_true", help="validate without writing generated outputs")
    args = parser.parse_args()

    certificate = load_certificate(SOURCE_CERTIFICATE)
    rows, mismatches = verify_rows(certificate)

    expected_rows = int(certificate["metadata"]["row_count"])
    if len(rows) != expected_rows:
        mismatches.append(f"row count {len(rows)} != metadata row count {expected_rows}")

    if not args.no_emit:
        emit_lean(rows, LEAN_OUT)
        emit_coverage(rows, COVERAGE_OUT)
        write_summary(certificate, rows, mismatches)

    report = {
        "row_count": len(rows),
        "modulus_families": certificate["metadata"]["modulus_families"],
        "sample_grid": certificate["metadata"]["sample_grid"],
        "fixture_mismatch_count": len(mismatches),
        "all_verification_flags_true": not mismatches,
    }
    print(json.dumps(report, indent=2, sort_keys=True))
    if args.self_test and mismatches:
        for mismatch in mismatches:
            print(f"MISMATCH: {mismatch}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
