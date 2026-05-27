#!/usr/bin/env python3
"""CPU-local source/precondition gate for supplied public k*N certificates.

The validator is intentionally table-driven. It checks only finite supplied
rows and emits metadata shaped for P028's existing Lean transfer theorem; it
does not search for multipliers or prove a new theorem.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any


WORKSTREAM_DIR = Path(__file__).resolve().parent
DEFAULT_FIXTURES = WORKSTREAM_DIR / "fixtures.json"
DEFAULT_PRECONDITIONS = WORKSTREAM_DIR / "lean_preconditions.json"

ADMISSIBLE_SOURCE_LABELS = {
    "p028_fixture_public",
    "public_test_fixture_mutation",
    "declared_public_constant",
}

INADMISSIBLE_SOURCE_REASONS = {
    "hidden_factor_derived": "inadmissible_hidden_factor_source",
    "search_derived_or_undeclared": "inadmissible_search_or_undeclared_source",
}

P028_TRANSFER_THEOREM = "squareCongruenceMulLeftTransfer"
P028_BRANCH_THEOREMS = {
    "minus": "kNTransferGcdMinusFactor",
    "plus": "kNTransferGcdPlusFactor",
}


def square_congruence(modulus: int, x: int, y: int) -> bool:
    return modulus > 0 and (x * x) % modulus == (y * y) % modulus


def source_status(case: dict[str, Any]) -> tuple[bool | None, str | None]:
    label = case.get("k_source_label")
    declared = case.get("k_source_admissible")
    if not isinstance(label, str) or not isinstance(declared, bool):
        return None, "malformed_source_metadata"
    if label in ADMISSIBLE_SOURCE_LABELS:
        return True, None
    if label in INADMISSIBLE_SOURCE_REASONS:
        return False, INADMISSIBLE_SOURCE_REASONS[label]
    return False, "inadmissible_unknown_source"


def branch_report(n: int, x: int, y: int) -> dict[str, dict[str, Any]]:
    minus_gcd = math.gcd(x - y, n)
    plus_gcd = math.gcd(x + y, n)
    return {
        "minus": {
            "gcd": minus_gcd,
            "lower_premise": 1 < minus_gcd,
            "upper_premise": minus_gcd < n,
            "nontrivial": 1 < minus_gcd < n,
        },
        "plus": {
            "gcd": plus_gcd,
            "lower_premise": 1 < plus_gcd,
            "upper_premise": plus_gcd < n,
            "nontrivial": 1 < plus_gcd < n,
        },
    }


def evaluate(case: dict[str, Any]) -> dict[str, Any]:
    name = str(case.get("name", "<unnamed>"))
    k = int(case["k"])
    n = int(case["N"])
    x = int(case["x"])
    y = int(case["y"])

    source_admissible, source_reason = source_status(case)
    result: dict[str, Any] = {
        "name": name,
        "k": k,
        "N": n,
        "x": x,
        "y": y,
        "k_source_label": case.get("k_source_label"),
        "computed_source_admissible": source_admissible,
        "mode": case.get("mode"),
        "selected_branch": case.get("selected_branch"),
        "kN_modulus": k * n if k > 0 and n > 0 else None,
        "mod_N_congruence": square_congruence(n, x, y),
        "kN_congruence": square_congruence(k * n, x, y)
        if k > 0 and n > 0
        else False,
        "branches": branch_report(n, x, y) if n > 1 else None,
    }

    if source_reason is not None:
        result.update(
            {
                "gate_disposition": "reject",
                "factor_branch_ready": False,
                "rejection_reason": source_reason,
            }
        )
        return result

    if source_admissible is not True:
        result.update(
            {
                "gate_disposition": "reject",
                "factor_branch_ready": False,
                "rejection_reason": "inadmissible_unknown_source",
            }
        )
        return result

    if k <= 0:
        result.update(
            {
                "gate_disposition": "reject",
                "factor_branch_ready": False,
                "rejection_reason": "nonpositive_k",
            }
        )
        return result

    if n <= 1:
        result.update(
            {
                "gate_disposition": "reject",
                "factor_branch_ready": False,
                "rejection_reason": "invalid_N",
            }
        )
        return result

    if not result["kN_congruence"]:
        reason = (
            "kN_congruence_failed_mod_N_only"
            if result["mod_N_congruence"]
            else "kN_congruence_failed"
        )
        result.update(
            {
                "gate_disposition": "reject",
                "factor_branch_ready": False,
                "rejection_reason": reason,
            }
        )
        return result

    if not result["mod_N_congruence"]:
        result.update(
            {
                "gate_disposition": "reject",
                "factor_branch_ready": False,
                "rejection_reason": "transfer_failed",
            }
        )
        return result

    mode = case.get("mode")
    selected = case.get("selected_branch")
    if mode == "transfer_only" and selected is None:
        result.update(
            {
                "gate_disposition": "accept_transfer_only",
                "factor_branch_ready": False,
                "rejection_reason": None,
            }
        )
        return result

    if mode != "selected_branch" or selected not in ("minus", "plus"):
        result.update(
            {
                "gate_disposition": "reject",
                "factor_branch_ready": False,
                "rejection_reason": "malformed_branch_selection",
            }
        )
        return result

    assert result["branches"] is not None
    factor_ready = bool(result["branches"][selected]["nontrivial"])
    result.update(
        {
            "gate_disposition": "accept_branch_ready"
            if factor_ready
            else "accept_transfer_only",
            "factor_branch_ready": factor_ready,
            "rejection_reason": None,
        }
    )
    return result


def load_cases(path: Path) -> list[dict[str, Any]]:
    payload = json.loads(path.read_text())
    cases = payload.get("cases")
    if not isinstance(cases, list):
        raise ValueError("fixtures must contain a cases list")
    if len(cases) < 12:
        raise AssertionError(f"expected at least 12 cases, found {len(cases)}")
    names = [case.get("name") for case in cases]
    if len(set(names)) != len(names):
        raise AssertionError("fixture names must be unique")
    return cases


def validate(path: Path) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    results: list[dict[str, Any]] = []
    mismatches: list[dict[str, Any]] = []
    for case in load_cases(path):
        result = evaluate(case)
        results.append(result)
        checks = {
            "gate_disposition": (
                result["gate_disposition"],
                case.get("expected_gate_disposition"),
            ),
            "factor_branch_ready": (
                result["factor_branch_ready"],
                case.get("expected_factor_branch_ready"),
            ),
            "rejection_reason": (
                result["rejection_reason"],
                case.get("expected_rejection_reason"),
            ),
            "k_source_admissible": (
                result["computed_source_admissible"],
                case.get("k_source_admissible"),
            ),
        }
        failed = {
            key: {"computed": got, "expected": expected}
            for key, (got, expected) in checks.items()
            if got != expected
        }
        if failed:
            mismatches.append({"name": case.get("name"), "failed": failed})
    return results, mismatches


def emit_preconditions(
    results: list[dict[str, Any]], output_path: Path
) -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    for result in results:
        if result["gate_disposition"] == "reject":
            continue
        selected = result["selected_branch"]
        branch_premises = None
        branch_theorem = None
        if selected in P028_BRANCH_THEOREMS:
            branch = result["branches"][selected]
            branch_premises = {
                "selected_branch": selected,
                "gcd_value": branch["gcd"],
                "lower_premise": branch["lower_premise"],
                "upper_premise": branch["upper_premise"],
                "factor_branch_ready": result["factor_branch_ready"],
            }
            branch_theorem = P028_BRANCH_THEOREMS[selected]
        rows.append(
            {
                "case": result["name"],
                "theorem_target": P028_TRANSFER_THEOREM,
                "branch_theorem_target": branch_theorem,
                "k": result["k"],
                "N": result["N"],
                "x": result["x"],
                "y": result["y"],
                "transfer_premise_status": result["kN_congruence"],
                "source_admissible": result["computed_source_admissible"],
                "gate_disposition": result["gate_disposition"],
                "selected_branch_premises": branch_premises,
            }
        )

    payload = {
        "schema": "P033-W01 Lean-ready precondition metadata",
        "claim_boundary": "Accepted supplied public rows only; relies on P028 theorem targets and does not run Lean in P033-W01.",
        "theorem_target": P028_TRANSFER_THEOREM,
        "rows": rows,
    }
    output_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    return payload


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--fixtures", type=Path, default=DEFAULT_FIXTURES)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--emit-preconditions", action="store_true")
    parser.add_argument("--preconditions-output", type=Path, default=DEFAULT_PRECONDITIONS)
    args = parser.parse_args()

    results, mismatches = validate(args.fixtures)
    if args.emit_preconditions:
        payload = emit_preconditions(results, args.preconditions_output)
        print(
            json.dumps(
                {
                    "status": "wrote_preconditions",
                    "path": str(args.preconditions_output),
                    "accepted_rows": len(payload["rows"]),
                },
                indent=2,
                sort_keys=True,
            )
        )
    elif args.self_test:
        print(
            json.dumps(
                {
                    "status": "pass" if not mismatches else "fail",
                    "case_count": len(results),
                    "mismatch_count": len(mismatches),
                    "mismatches": mismatches,
                    "results": results,
                },
                indent=2,
                sort_keys=True,
            )
        )
    else:
        print(json.dumps(results, indent=2, sort_keys=True))

    if mismatches:
        raise SystemExit(1)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
