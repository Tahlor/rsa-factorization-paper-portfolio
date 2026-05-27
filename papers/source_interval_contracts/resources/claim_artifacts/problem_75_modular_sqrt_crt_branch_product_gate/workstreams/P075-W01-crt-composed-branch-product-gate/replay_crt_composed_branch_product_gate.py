#!/usr/bin/env python3
"""Replay the P075-W01 CRT-composed branch-product gate fixture."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


WORKSTREAM = Path(__file__).resolve().parent
REPO = WORKSTREAM.parents[2]
P016_CERT = REPO / "problem_16_modular_square_root_lift_gate/workstreams/P016-W02-final-row-ambiguity-certificate/final_row_ambiguity_certificate.json"
P062_COVERAGE = REPO / "problem_62_modular_sqrt_lift_ambiguity_lean_gate/workstreams/P062-W01-final-row-ambiguity-lean-gate/coverage_table.md"
P062_LEAN = REPO / "problem_62_modular_sqrt_lift_ambiguity_lean_gate/workstreams/P062-W01-final-row-ambiguity-lean-gate/final_row_public_predicate_witnesses.lean"
P062_REPLAY = REPO / "problem_62_modular_sqrt_lift_ambiguity_lean_gate/workstreams/P062-W01-final-row-ambiguity-lean-gate/replay_summary.json"
RESULT_JSON = WORKSTREAM / "crt_composed_branch_product_replay.json"

N = 3_803_090_353
M_A = 256
M_B = 243
M_PRODUCT = M_A * M_B

EXPECTED_ROWS = {
    "row_a": {
        "p016_source_row_index": 7,
        "p062_coverage_row": 0,
        "p062_row": "row_00_pow2_to_2_pow_8_bits32_sample0",
        "modulus_family": "pow2_to_2^8",
        "M": M_A,
        "N": N,
        "true_residue": 57,
        "witness_residue": 31,
        "true_square_residue": 0,
        "witness_square_residue": 16,
        "theorem": "row_00_pow2_to_2_pow_8_bits32_sample0_public_predicate_nonunique",
    },
    "row_b": {
        "p016_source_row_index": 22,
        "p062_coverage_row": 2,
        "p062_row": "row_02_pow3_to_3_pow_5_bits32_sample0",
        "modulus_family": "pow3_to_3^5",
        "M": M_B,
        "N": N,
        "true_residue": 31,
        "witness_residue": 4,
        "true_square_residue": 90,
        "witness_square_residue": 117,
        "theorem": "row_02_pow3_to_3_pow_5_bits32_sample0_public_predicate_nonunique",
    },
}

EXPECTED_CRT_RESIDUES = {
    "true_true": 61753,
    "true_witness": 13369,
    "witness_true": 31,
    "witness_witness": 13855,
}


def public_square_residue(n: int, m: int, r: int) -> int:
    return (r * r + m - (n % m)) % m


def square_witnesses(m: int, x: int) -> list[int]:
    return [y for y in range(m) if (y * y) % m == x % m]


def crt_pair(a_mod_256: int, b_mod_243: int) -> int:
    """Return the least residue modulo 256 * 243 with the two given residues."""
    inv_256_mod_243 = pow(M_A, -1, M_B)
    inv_243_mod_256 = pow(M_B, -1, M_A)
    return (
        a_mod_256 * M_B * inv_243_mod_256
        + b_mod_243 * M_A * inv_256_mod_243
    ) % M_PRODUCT


def load_p016_rows() -> dict[int, dict[str, Any]]:
    cert = json.loads(P016_CERT.read_text())
    return {int(row["source_row_index"]): row for row in cert["rows"]}


def parse_p062_coverage() -> dict[int, dict[str, Any]]:
    rows: dict[int, dict[str, Any]] = {}
    for line in P062_COVERAGE.read_text().splitlines():
        if not line.startswith("| "):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if not cells or not cells[0].isdigit():
            continue
        row = int(cells[0])
        rows[row] = {
            "row": row,
            "bit_size": int(cells[1]),
            "sample_id": int(cells[2]),
            "modulus_family": cells[3].strip("`"),
            "M": int(cells[4]),
            "N": int(cells[5]),
            "true_residue": int(cells[6]),
            "witness_residue": int(cells[7]),
            "true_square_residue": int(cells[8]),
            "witness_square_residue": int(cells[9]),
            "theorem": cells[10].strip("`"),
        }
    return rows


def add_mismatch(mismatches: list[dict[str, Any]], where: str, field: str, expected: Any, actual: Any) -> None:
    if expected != actual:
        mismatches.append({"where": where, "field": field, "expected": expected, "actual": actual})


def replay() -> dict[str, Any]:
    mismatches: list[dict[str, Any]] = []
    p016_rows = load_p016_rows()
    p062_rows = parse_p062_coverage()
    p062_replay = json.loads(P062_REPLAY.read_text())

    source_checks: dict[str, Any] = {}
    for label, expected in EXPECTED_ROWS.items():
        p016_row = p016_rows.get(expected["p016_source_row_index"])
        p062_row = p062_rows.get(expected["p062_coverage_row"])
        if p016_row is None:
            mismatches.append({"where": label, "field": "p016_source_row_index", "expected": expected["p016_source_row_index"], "actual": None})
            continue
        if p062_row is None:
            mismatches.append({"where": label, "field": "p062_coverage_row", "expected": expected["p062_coverage_row"], "actual": None})
            continue

        p016_actuals = {
            "N": p016_row["N"],
            "M": p016_row["M"],
            "modulus_family": p016_row["modulus_family"],
            "true_residue": p016_row["true_midpoint_residue"],
            "witness_residue": p016_row["witness_residue"],
            "true_square_residue": p016_row["compatible_square_residues"]["true_midpoint"],
            "witness_square_residue": p016_row["compatible_square_residues"]["witness"],
        }
        p062_actuals = {
            "N": p062_row["N"],
            "M": p062_row["M"],
            "modulus_family": p062_row["modulus_family"],
            "true_residue": p062_row["true_residue"],
            "witness_residue": p062_row["witness_residue"],
            "true_square_residue": p062_row["true_square_residue"],
            "witness_square_residue": p062_row["witness_square_residue"],
            "theorem": p062_row["theorem"],
        }

        for field, actual in p016_actuals.items():
            add_mismatch(mismatches, f"{label}.p016", field, expected[field], actual)
        for field, actual in p062_actuals.items():
            add_mismatch(mismatches, f"{label}.p062", field, expected[field], actual)
        add_mismatch(
            mismatches,
            f"{label}.p062_replay",
            "theorem_list_contains",
            True,
            expected["theorem"] in p062_replay["nonunique_theorems"],
        )
        add_mismatch(
            mismatches,
            f"{label}.p062_lean",
            "theorem_text_contains",
            True,
            expected["theorem"] in P062_LEAN.read_text(),
        )

        source_checks[label] = {
            "expected": expected,
            "p016_actual": p016_actuals,
            "p062_actual": p062_actuals,
        }

    row_a = EXPECTED_ROWS["row_a"]
    row_b = EXPECTED_ROWS["row_b"]
    branch_inputs = {
        "true_true": (row_a["true_residue"], row_b["true_residue"]),
        "true_witness": (row_a["true_residue"], row_b["witness_residue"]),
        "witness_true": (row_a["witness_residue"], row_b["true_residue"]),
        "witness_witness": (row_a["witness_residue"], row_b["witness_residue"]),
    }
    branches: dict[str, Any] = {}
    for name, (a_residue, b_residue) in branch_inputs.items():
        residue = crt_pair(a_residue, b_residue)
        add_mismatch(mismatches, f"crt.{name}", "residue", EXPECTED_CRT_RESIDUES[name], residue)
        public_residue = public_square_residue(N, M_PRODUCT, residue)
        witnesses = square_witnesses(M_PRODUCT, public_residue)
        branches[name] = {
            "residue_mod_62208": residue,
            "residue_mod_256": residue % M_A,
            "residue_mod_243": residue % M_B,
            "expected_residue_mod_62208": EXPECTED_CRT_RESIDUES[name],
            "public_square_residue_mod_62208": public_residue,
            "square_root_witness_mod_62208": witnesses[0] if witnesses else None,
            "square_root_witness_count_mod_62208": len(witnesses),
            "satisfies_public_predicate": bool(witnesses),
        }

    distinct_residues = len({branch["residue_mod_62208"] for branch in branches.values()}) == len(branches)
    satisfying_branch_count = sum(1 for branch in branches.values() if branch["satisfies_public_predicate"])
    add_mismatch(mismatches, "crt", "all_four_distinct_mod_62208", True, distinct_residues)
    add_mismatch(mismatches, "public_predicate", "at_least_two_satisfying_branches", True, satisfying_branch_count >= 2)
    add_mismatch(mismatches, "public_predicate", "all_four_satisfying_branches", True, satisfying_branch_count == 4)

    return {
        "work_order_id": "P075-W01-crt-composed-branch-product-gate",
        "claim_boundary": "finite public modular-square-root compatibility rows only; no factor recovery or asymptotic claim",
        "sources": {
            "p016_certificate": str(P016_CERT.relative_to(REPO)),
            "p062_coverage": str(P062_COVERAGE.relative_to(REPO)),
            "p062_lean": str(P062_LEAN.relative_to(REPO)),
            "p062_replay_summary": str(P062_REPLAY.relative_to(REPO)),
        },
        "parameters": {"N": N, "row_a_modulus": M_A, "row_b_modulus": M_B, "product_modulus": M_PRODUCT},
        "source_checks": source_checks,
        "branch_residues": branches,
        "all_four_branch_residues_distinct_mod_62208": distinct_residues,
        "satisfying_branch_count": satisfying_branch_count,
        "mismatch_count": len(mismatches),
        "mismatches": mismatches,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true", help="fail if replay checks produce any mismatch")
    args = parser.parse_args()

    result = replay()
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(f"wrote {RESULT_JSON}")
    print(f"mismatch_count={result['mismatch_count']}")
    print(f"satisfying_branch_count={result['satisfying_branch_count']}")
    if args.self_test and result["mismatch_count"] != 0:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
