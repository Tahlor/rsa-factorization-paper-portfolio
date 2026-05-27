#!/usr/bin/env python3
"""Deterministic CPU-local fixture validator for P028-W01."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path


WORKSTREAM_DIR = Path(__file__).resolve().parent
DEFAULT_FIXTURES = WORKSTREAM_DIR / "fixtures.json"
EXPECTED_NAMES = [
    "accepted_nontrivial_gcd_transfer",
    "accepted_transfer_only_trivial_gcd_branches",
    "rejected_invalid_kN_transfer",
]


def square_congruence(modulus: int, x: int, y: int) -> bool:
    if modulus <= 0:
        return x * x == y * y
    return (x * x) % modulus == (y * y) % modulus


def evaluate(case: dict) -> dict:
    k = int(case["k"])
    n = int(case["N"])
    x = int(case["x"])
    y = int(case["y"])

    if k <= 0:
        return {"accepted": False, "reason": "k_side_condition_failed"}
    if n <= 1:
        return {"accepted": False, "reason": "N_side_condition_failed"}

    modulus = k * n
    if not square_congruence(modulus, x, y):
        return {
            "accepted": False,
            "reason": "kN_congruence_failed",
            "kN_modulus": modulus,
            "left_mod_kN": (x * x) % modulus,
            "right_mod_kN": (y * y) % modulus,
            "mod_N_congruence": square_congruence(n, x, y),
        }

    if not square_congruence(n, x, y):
        return {"accepted": False, "reason": "transfer_failed"}

    minus_gcd = math.gcd(x - y, n)
    plus_gcd = math.gcd(x + y, n)
    branches = {
        "minus": {
            "gcd": minus_gcd,
            "nontrivial": 1 < minus_gcd < n,
        },
        "plus": {
            "gcd": plus_gcd,
            "nontrivial": 1 < plus_gcd < n,
        },
    }
    return {
        "accepted": True,
        "reason": "ok",
        "kN_modulus": modulus,
        "left_mod_kN": (x * x) % modulus,
        "right_mod_kN": (y * y) % modulus,
        "left_mod_N": (x * x) % n,
        "right_mod_N": (y * y) % n,
        "branches": branches,
    }


def validate_fixtures(path: Path) -> list[dict]:
    payload = json.loads(path.read_text())
    cases = payload.get("cases")
    if not isinstance(cases, list):
        raise ValueError("fixtures must contain a cases list")
    names = [case.get("name") for case in cases]
    if names != EXPECTED_NAMES:
        raise ValueError(f"expected exactly these cases in order: {EXPECTED_NAMES}")

    results = []
    for case in cases:
        result = evaluate(case)
        expect = case.get("expect")
        if expect == "accept" and not result["accepted"]:
            raise AssertionError(f"{case['name']} unexpectedly rejected: {result}")
        if expect == "reject" and result["accepted"]:
            raise AssertionError(f"{case['name']} unexpectedly accepted: {result}")
        if expect == "reject" and result["reason"] != case.get("expect_reason"):
            raise AssertionError(
                f"{case['name']} rejected for {result['reason']}, "
                f"expected {case.get('expect_reason')}"
            )
        if expect == "accept":
            has_nontrivial = any(
                branch["nontrivial"] for branch in result["branches"].values()
            )
            if has_nontrivial != bool(case.get("expect_nontrivial")):
                raise AssertionError(
                    f"{case['name']} nontrivial branch expectation failed: {result}"
                )
            selected = case.get("selected_branch")
            if selected and not result["branches"][selected]["nontrivial"]:
                raise AssertionError(
                    f"{case['name']} selected branch is not nontrivial: {result}"
                )
        results.append({"name": case["name"], **result})
    return results


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("fixtures", nargs="?", type=Path, default=DEFAULT_FIXTURES)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()

    results = validate_fixtures(args.fixtures)
    if args.self_test:
        print(json.dumps({"status": "pass", "cases": results}, indent=2, sort_keys=True))
    else:
        print(json.dumps(results, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
