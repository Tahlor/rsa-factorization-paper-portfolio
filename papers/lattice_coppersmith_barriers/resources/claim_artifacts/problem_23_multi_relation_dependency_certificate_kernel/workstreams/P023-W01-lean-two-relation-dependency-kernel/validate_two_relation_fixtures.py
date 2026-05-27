#!/usr/bin/env python3
"""Deterministic CPU validator for P023 two-relation dependency fixtures."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any


HERE = Path(__file__).resolve().parent
DEFAULT_FIXTURES = HERE / "two_relation_fixtures.json"


def _require_int(value: Any, field: str) -> int:
    if not isinstance(value, int) or value < 0:
        raise ValueError(f"{field} must be a nonnegative integer")
    return value


def validate_case(case: dict[str, Any]) -> dict[str, Any]:
    case_id = case.get("case_id", "<missing>")
    n = _require_int(case.get("N"), f"{case_id}.N")
    if n <= 1:
        return {"status": "reject", "reason": "invalid_modulus"}

    rows = case.get("rows")
    if not isinstance(rows, list) or len(rows) != 2:
        return {"status": "reject", "reason": "expected_exactly_two_rows"}

    xs: list[int] = []
    ys: list[int] = []
    for idx, row in enumerate(rows):
        if not isinstance(row, dict):
            return {"status": "reject", "reason": f"row_{idx}_not_object"}
        x = _require_int(row.get("x"), f"{case_id}.rows[{idx}].x")
        y = _require_int(row.get("y"), f"{case_id}.rows[{idx}].y")
        if (x * x) % n != y % n:
            return {
                "status": "reject",
                "reason": "row_congruence_mismatch",
                "row_index": idx,
                "lhs": (x * x) % n,
                "rhs": y % n,
            }
        xs.append(x)
        ys.append(y)

    aggregate_x = _require_int(case.get("aggregate_x"), f"{case_id}.aggregate_x")
    aggregate_y = _require_int(case.get("aggregate_y"), f"{case_id}.aggregate_y")
    product_x = xs[0] * xs[1]
    product_y = ys[0] * ys[1]

    if aggregate_x != product_x:
        return {
            "status": "reject",
            "reason": "aggregate_x_mismatch",
            "expected": product_x,
            "actual": aggregate_x,
        }

    if (aggregate_y * aggregate_y) % n != product_y % n:
        return {
            "status": "reject",
            "reason": "dependency_square_mismatch",
            "lhs": (aggregate_y * aggregate_y) % n,
            "rhs": product_y % n,
        }

    if (aggregate_x * aggregate_x) % n != (aggregate_y * aggregate_y) % n:
        return {
            "status": "reject",
            "reason": "aggregate_square_congruence_mismatch",
            "lhs": (aggregate_x * aggregate_x) % n,
            "rhs": (aggregate_y * aggregate_y) % n,
        }

    branch = case.get("gcd_branch")
    if branch == "minus":
        gcd_input = aggregate_x - aggregate_y if aggregate_x >= aggregate_y else 0
    elif branch == "plus":
        gcd_input = aggregate_x + aggregate_y
    else:
        return {"status": "reject", "reason": "unknown_gcd_branch"}

    gcd_value = math.gcd(gcd_input, n)
    if gcd_value == 1:
        kind = "trivial_one"
    elif gcd_value == n:
        kind = "trivial_N"
    elif 1 < gcd_value < n and n % gcd_value == 0:
        kind = "nontrivial"
    else:
        return {
            "status": "reject",
            "reason": "gcd_not_a_factor_branch",
            "gcd": gcd_value,
        }

    return {"status": "accept", "kind": kind, "gcd": gcd_value}


def run_self_test(path: Path) -> list[dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    cases = payload.get("cases")
    if not isinstance(cases, list) or len(cases) != 3:
        raise AssertionError("fixture file must contain exactly three cases")

    results: list[dict[str, Any]] = []
    for case in cases:
        if not isinstance(case, dict):
            raise AssertionError("each case must be an object")
        actual = validate_case(case)
        expected = case.get("expected")
        if actual != expected:
            raise AssertionError(
                f"{case.get('case_id', '<missing>')} expected {expected}, got {actual}"
            )
        results.append({"case_id": case.get("case_id"), "result": actual})
    return results


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("fixtures", nargs="?", type=Path, default=DEFAULT_FIXTURES)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()

    if args.self_test:
        results = run_self_test(args.fixtures)
        print(json.dumps({"status": "pass", "cases": results}, indent=2, sort_keys=True))
        return 0

    payload = json.loads(args.fixtures.read_text(encoding="utf-8"))
    for case in payload.get("cases", []):
        print(json.dumps({"case_id": case.get("case_id"), "result": validate_case(case)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
