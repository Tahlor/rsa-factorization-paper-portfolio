#!/usr/bin/env python3
"""CPU-local replay for P082-W01 square-congruence endpoint classification.

The replay embeds the two compact P073/P036 fixtures named by the work order.
It recomputes square-congruence validity, minus/plus gcd endpoints using Lean
Nat-subtraction semantics for the minus branch, endpoint classes, row reason
codes, and expected-vs-observed mismatches.  It does not generate relations or
search for dependencies.
"""

from __future__ import annotations

import argparse
import json
import math
from dataclasses import dataclass
from pathlib import Path
from typing import Any


WORK_ORDER_ID = "P082-W01-square-congruence-endpoint-classifier"
REPORT_PATH = Path(__file__).with_name("square_endpoint_replay_report.json")


@dataclass(frozen=True)
class Fixture:
    row_id: str
    source: str
    N: int
    x: int
    y: int
    expected_square_congruence_valid: bool
    expected_minus_gcd: int
    expected_plus_gcd: int
    expected_minus_endpoint_class: str
    expected_plus_endpoint_class: str
    expected_selected_branch: str | None
    expected_reason_code: str


FIXTURES = [
    Fixture(
        row_id="32-0",
        source="P073/P036/P014",
        N=2386591561,
        x=781904,
        y=20160,
        expected_square_congruence_valid=True,
        expected_minus_gcd=47609,
        expected_plus_gcd=50129,
        expected_minus_endpoint_class="nontrivial",
        expected_plus_endpoint_class="nontrivial",
        expected_selected_branch="minus",
        expected_reason_code="selected_branch_nontrivial_factor",
    ),
    Fixture(
        row_id="32:0:uniform_residue_blake2b",
        source="P073/P036/P018",
        N=3297186733,
        x=238837180,
        y=238837180,
        expected_square_congruence_valid=True,
        expected_minus_gcd=3297186733,
        expected_plus_gcd=1,
        expected_minus_endpoint_class="trivial_N",
        expected_plus_endpoint_class="trivial_one",
        expected_selected_branch=None,
        expected_reason_code="both_branches_gcd_trivial",
    ),
]


def nat_sub(a: int, b: int) -> int:
    return max(a - b, 0)


def endpoint_class(N: int, d: int) -> str:
    if d == 1:
        return "trivial_one"
    if d == N:
        return "trivial_N"
    if 1 < d < N:
        return "nontrivial"
    return "out_of_bounds"


def row_reason(minus_class: str, plus_class: str, selected_branch: str | None) -> str:
    selected_class = None
    if selected_branch == "minus":
        selected_class = minus_class
    elif selected_branch == "plus":
        selected_class = plus_class

    if selected_class == "nontrivial":
        return "selected_branch_nontrivial_factor"
    if minus_class in {"trivial_one", "trivial_N"} and plus_class in {
        "trivial_one",
        "trivial_N",
    }:
        return "both_branches_gcd_trivial"
    if "nontrivial" in {minus_class, plus_class}:
        return "nonselected_branch_nontrivial_factor"
    return "endpoint_out_of_bounds"


def mismatch_list(expected: dict[str, Any], observed: dict[str, Any]) -> list[str]:
    mismatches = []
    for key, expected_value in expected.items():
        if observed.get(key) != expected_value:
            mismatches.append(
                f"{key}: expected {expected_value!r}, observed {observed.get(key)!r}"
            )
    return mismatches


def replay_fixture(fixture: Fixture) -> dict[str, Any]:
    N = fixture.N
    x_mod_N = fixture.x % N
    y_mod_N = fixture.y % N
    x_square_mod_N = (x_mod_N * x_mod_N) % N
    y_square_mod_N = (y_mod_N * y_mod_N) % N
    minus_gcd = math.gcd(nat_sub(fixture.x, fixture.y), N)
    plus_gcd = math.gcd(fixture.x + fixture.y, N)
    minus_class = endpoint_class(N, minus_gcd)
    plus_class = endpoint_class(N, plus_gcd)

    observed = {
        "square_congruence_valid": x_square_mod_N == y_square_mod_N,
        "x_mod_N": x_mod_N,
        "y_mod_N": y_mod_N,
        "x_square_mod_N": x_square_mod_N,
        "y_square_mod_N": y_square_mod_N,
        "minus_gcd": minus_gcd,
        "plus_gcd": plus_gcd,
        "minus_endpoint_class": minus_class,
        "plus_endpoint_class": plus_class,
        "selected_branch": fixture.expected_selected_branch,
        "reason_code": row_reason(
            minus_class, plus_class, fixture.expected_selected_branch
        ),
    }
    expected = {
        "square_congruence_valid": fixture.expected_square_congruence_valid,
        "minus_gcd": fixture.expected_minus_gcd,
        "plus_gcd": fixture.expected_plus_gcd,
        "minus_endpoint_class": fixture.expected_minus_endpoint_class,
        "plus_endpoint_class": fixture.expected_plus_endpoint_class,
        "selected_branch": fixture.expected_selected_branch,
        "reason_code": fixture.expected_reason_code,
    }
    return {
        "row_id": fixture.row_id,
        "source": fixture.source,
        "parameters": {
            "N": fixture.N,
            "x": fixture.x,
            "y": fixture.y,
            "minus_branch_subtraction": "Nat.sub/max(x-y,0)",
        },
        "expected": expected,
        "observed": observed,
        "mismatches": mismatch_list(expected, observed),
    }


def build_report() -> dict[str, Any]:
    rows = [replay_fixture(fixture) for fixture in FIXTURES]
    mismatch_count = sum(len(row["mismatches"]) for row in rows)
    return {
        "schema_version": 1,
        "work_order_id": WORK_ORDER_ID,
        "scope": (
            "Named finite supplied square-congruence fixture rows only; no "
            "relation generation or dependency search."
        ),
        "source_paths": [
            "problem_73_dependency_mask_minimality_gate/workstreams/"
            "P073-W01-supplied-mask-minimality-gate/"
            "supplied_mask_minimality_report.json"
        ],
        "rows": rows,
        "summary": {
            "rows_checked": len(rows),
            "expected_vs_observed_mismatch_count": mismatch_count,
            "zero_mismatches": mismatch_count == 0,
            "row_ids": [fixture.row_id for fixture in FIXTURES],
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--output", type=Path, default=REPORT_PATH)
    args = parser.parse_args()

    report = build_report()
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(json.dumps(report["summary"], indent=2, sort_keys=True))

    if args.self_test and not report["summary"]["zero_mismatches"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
