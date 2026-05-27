#!/usr/bin/env python3
"""Replay two P045 lambda/cofactor rows for the P074 finite gate."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
CATALOGUE = (
    ROOT
    / "problem_45_bare_lambda_cofactor_ambiguity_gate"
    / "workstreams"
    / "P045-W01-bare-lambda-cofactor-catalogue"
    / "catalogue.json"
)
DEFAULT_REPORT = Path(__file__).with_name("replay_report.json")
SELECTED_ROW_IDS = [
    "p030_replay_valid_lambda_cofactor_65",
    "generated_001_small_divisor_candidate",
]


def sha256_path(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_catalogue(path: Path) -> dict[str, Any]:
    with path.open() as f:
        data = json.load(f)
    if not isinstance(data, dict) or not isinstance(data.get("rows"), list):
        raise ValueError(f"{path} does not contain a top-level rows list")
    return data


def square_check(d: int) -> tuple[bool, int | None]:
    if d < 0:
        return False, None
    r = math.isqrt(d)
    if r * r == d:
        return True, r
    return False, None


def bool_mismatch(name: str, expected: Any, observed: Any) -> dict[str, Any] | None:
    if expected is None:
        return None
    if expected == observed:
        return None
    return {"field": name, "expected": expected, "observed": observed}


def find_rows(catalogue: dict[str, Any]) -> list[dict[str, Any]]:
    by_id = {row.get("row_id"): row for row in catalogue["rows"]}
    missing = [row_id for row_id in SELECTED_ROW_IDS if row_id not in by_id]
    if missing:
        raise ValueError(f"missing selected row ids: {missing}")
    return [by_id[row_id] for row_id in SELECTED_ROW_IDS]


def require_int(row: dict[str, Any], field: str, blockers: list[str]) -> int | None:
    value = row.get(field)
    if isinstance(value, bool) or not isinstance(value, int):
        blockers.append(f"{row.get('row_id')}: missing integer field {field}")
        return None
    return value


def replay_row(row: dict[str, Any]) -> dict[str, Any]:
    blockers: list[str] = []
    mismatches: list[dict[str, Any]] = []

    row_id = row.get("row_id")
    n = require_int(row, "N", blockers)
    lam = require_int(row, "lambda", blockers)
    c = require_int(row, "candidate_cofactor_value", blockers)
    discriminant = require_int(row, "discriminant_value", blockers)

    if None in (n, lam, c, discriminant):
        return {
            "row_id": row_id,
            "status": "blocked",
            "missing_field_blockers": blockers,
            "mismatches": mismatches,
        }

    assert n is not None and lam is not None and c is not None
    assert discriminant is not None

    candidate_phi = lam * c
    candidate_sum = n - candidate_phi + 1
    recomputed_discriminant = candidate_sum * candidate_sum - 4 * n
    square_ok, root = square_check(recomputed_discriminant)

    recovered = row.get("recovered")
    parity_ok = False
    product_ok = False
    recovered_pair: dict[str, int] | None = None
    if square_ok and root is not None:
        parity_ok = ((candidate_sum - root) % 2 == 0) and (
            (candidate_sum + root) % 2 == 0
        )
        if parity_ok:
            p = (candidate_sum - root) // 2
            q = (candidate_sum + root) // 2
            recovered_pair = {"p": p, "q": q}
            product_ok = p * q == n

    observed_reason = "accepted"
    if not square_ok:
        observed_reason = "discriminant_not_square"
    elif not parity_ok:
        observed_reason = "parity_check_failed"
    elif not product_ok:
        observed_reason = "factor_side_condition_mismatch"

    observed_outcome = "accepted" if observed_reason == "accepted" else "rejected"

    stored_phi = row.get("candidate_phi", row.get("phi"))
    for mismatch in [
        bool_mismatch("candidate_phi", stored_phi, candidate_phi),
        bool_mismatch("candidate_sum", row.get("candidate_sum"), candidate_sum),
        bool_mismatch("discriminant_value", row.get("discriminant_value"), recomputed_discriminant),
        bool_mismatch("square_check", row.get("square_check"), square_ok),
        bool_mismatch("parity_check", row.get("parity_check"), parity_ok),
        bool_mismatch("product_check", row.get("product_check"), product_ok),
        bool_mismatch("reason_code", row.get("reason_code"), observed_reason),
        bool_mismatch("p030_outcome", row.get("p030_outcome"), observed_outcome),
    ]:
        if mismatch is not None:
            mismatches.append(mismatch)

    if recovered is not None and recovered_pair != recovered:
        mismatches.append(
            {
                "field": "recovered",
                "expected": recovered,
                "observed": recovered_pair,
            }
        )

    return {
        "row_id": row_id,
        "row_type": row.get("row_type"),
        "status": "ok" if not blockers else "blocked",
        "selected_fields": {
            "N": n,
            "lambda": lam,
            "candidate_cofactor_value": c,
            "true_cofactor": row.get("true_cofactor"),
        },
        "observed": {
            "candidate_phi": candidate_phi,
            "candidate_sum": candidate_sum,
            "discriminant_value": recomputed_discriminant,
            "square_check": square_ok,
            "parity_check": parity_ok,
            "product_check": product_ok,
            "reason_code": observed_reason,
            "p030_outcome": observed_outcome,
            "recovered": recovered_pair,
        },
        "catalogue": {
            "candidate_phi": stored_phi,
            "candidate_sum": row.get("candidate_sum"),
            "discriminant_value": row.get("discriminant_value"),
            "square_check": row.get("square_check"),
            "parity_check": row.get("parity_check"),
            "product_check": row.get("product_check"),
            "reason_code": row.get("reason_code"),
            "p030_outcome": row.get("p030_outcome"),
            "recovered": recovered,
        },
        "missing_field_blockers": blockers,
        "mismatches": mismatches,
    }


def build_report(catalogue_path: Path) -> dict[str, Any]:
    catalogue = load_catalogue(catalogue_path)
    rows = [replay_row(row) for row in find_rows(catalogue)]
    mismatch_count = sum(len(row["mismatches"]) for row in rows)
    blockers = [b for row in rows for b in row["missing_field_blockers"]]
    return {
        "schema": "p074_lambda_cofactor_gate_replay_v1",
        "source_catalogue": str(catalogue_path),
        "source_catalogue_sha256": sha256_path(catalogue_path),
        "selected_row_ids": SELECTED_ROW_IDS,
        "rows": rows,
        "summary": {
            "rows": len(rows),
            "mismatches": mismatch_count,
            "missing_field_blockers": blockers,
            "status": "passed" if mismatch_count == 0 and not blockers else "blocked",
        },
        "claim_boundary": (
            "Replay covers only named toy rows with explicitly supplied lambda "
            "and candidate cofactor fields; it is not public-N or bare-lambda recovery."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--catalogue", type=Path, default=CATALOGUE)
    parser.add_argument("--output", type=Path, default=DEFAULT_REPORT)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()

    report = build_report(args.catalogue)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")

    if args.self_test and report["summary"]["status"] != "passed":
        print(json.dumps(report["summary"], indent=2, sort_keys=True))
        return 1
    print(
        json.dumps(
            {
                "output": str(args.output),
                "rows": report["summary"]["rows"],
                "mismatches": report["summary"]["mismatches"],
                "status": report["summary"]["status"],
            },
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
