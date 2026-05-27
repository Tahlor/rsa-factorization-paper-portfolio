#!/usr/bin/env python3
"""Deterministic CPU validator for P030-W01 supplied leak records."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any


WORKSTREAM = Path(__file__).resolve().parent
DEFAULT_FIXTURES = WORKSTREAM / "fixtures.json"
DEFAULT_RESULTS = WORKSTREAM / "results.json"


def fail(reason: str, recovered: dict[str, int] | None = None) -> dict[str, Any]:
    return {"accepted": False, "reason": reason, "recovered": recovered or {}}


def validate_record(record: dict[str, Any]) -> dict[str, Any]:
    kind = record.get("kind")
    required = ["N", "phi", "s", "D", "g", "p", "q"]
    if kind == "lambda_with_cofactor":
        required.extend(["lambda", "cofactor"])
    missing = [name for name in required if name not in record]
    if missing:
        return fail("missing_fields")

    N = int(record["N"])
    phi = int(record["phi"])
    s = int(record["s"])
    D = int(record["D"])
    g = int(record["g"])
    supplied_p = int(record["p"])
    supplied_q = int(record["q"])

    if kind not in {"phi", "lambda_with_cofactor"}:
        return fail("unknown_kind")
    if kind == "lambda_with_cofactor":
        if phi != int(record["lambda"]) * int(record["cofactor"]):
            return fail("lambda_cofactor_phi_mismatch")

    if s != N - phi + 1:
        return fail("sum_bridge_mismatch")
    if s * s < 4 * N:
        return fail("negative_discriminant")
    computed_D = s * s - 4 * N
    if D != computed_D:
        return fail("discriminant_mismatch")

    sqrt_D = math.isqrt(D)
    if sqrt_D * sqrt_D != D:
        return fail("discriminant_not_square")
    if g * g != D:
        return fail("sqrt_witness_mismatch")
    if g > s:
        return fail("sqrt_order_mismatch")
    if (s - g) % 2 != 0 or (s + g) % 2 != 0:
        return fail("parity_mismatch")

    recovered_p = (s - g) // 2
    recovered_q = (s + g) // 2
    recovered = {"p": recovered_p, "q": recovered_q}
    if (supplied_p, supplied_q) != (recovered_p, recovered_q):
        return fail("factor_side_condition_mismatch", recovered)
    if supplied_p * supplied_q != N:
        return fail("factor_product_mismatch", recovered)
    if supplied_p <= 1 or supplied_q <= 1:
        return fail("factor_bound_mismatch", recovered)

    return {"accepted": True, "reason": "accepted", "recovered": recovered}


def run(fixtures_path: Path) -> dict[str, Any]:
    payload = json.loads(fixtures_path.read_text())
    rows = []
    mismatches = []
    for record in payload["records"]:
        result = validate_record(record)
        expected = record["expect"]
        row = {
            "id": record["id"],
            "kind": record["kind"],
            "accepted": result["accepted"],
            "reason": result["reason"],
        }
        if result["recovered"]:
            row["recovered"] = result["recovered"]
        rows.append(row)
        if result["accepted"] != expected["accepted"] or result["reason"] != expected["reason"]:
            mismatches.append(
                {
                    "id": record["id"],
                    "expected": expected,
                    "observed": {
                        "accepted": result["accepted"],
                        "reason": result["reason"],
                    },
                }
            )

    summary = {
        "records": len(rows),
        "accepted": sum(1 for row in rows if row["accepted"]),
        "rejected": sum(1 for row in rows if not row["accepted"]),
        "mismatches": len(mismatches),
    }
    return {
        "schema": "p030_phi_lambda_bridge_results_v1",
        "fixtures": str(fixtures_path),
        "summary": summary,
        "rows": rows,
        "mismatches": mismatches,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--fixtures", type=Path, default=DEFAULT_FIXTURES)
    parser.add_argument("--output", type=Path, default=DEFAULT_RESULTS)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()

    results = run(args.fixtures)
    args.output.write_text(json.dumps(results, indent=2, sort_keys=True) + "\n")
    print(
        "records={records} accepted={accepted} rejected={rejected} mismatches={mismatches}".format(
            **results["summary"]
        )
    )
    return 1 if args.self_test and results["summary"]["mismatches"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
