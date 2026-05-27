#!/usr/bin/env python3
"""Replay the P055 close-prime square-method report with exact integers."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path


WORKSTREAM = Path(
    "problem_78_close_prime_square_method_first_success_lean_gate/"
    "workstreams/P078-W01-close-prime-first-success-lean-replay"
)
SOURCE_REPORT = Path(
    "problem_55_close_prime_square_method_fermat_gate/"
    "workstreams/P055-W01-close-prime-square-method-fermat-gate/"
    "close_prime_square_gate_report.json"
)
OUTPUT_REPORT = WORKSTREAM / "p055_replay_report.json"

RECURRENCE_DECISION = (
    "fermat_equivalent: first square occurs at k=A-ceil_sqrt_N and candidate "
    "count equals inclusive Fermat replay"
)

BOUNDED_CLAIM = (
    "Exact CPU replay over the five P055 deterministic close-prime toy-family "
    "rows recomputes ceil_sqrt_N, Fermat offset, first recurrence-square offset, "
    "and recurrence candidate counts with zero mismatches against the P055 "
    "recurrence fields; this supports only the finite P055 recurrence bridge."
)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def ceil_sqrt(n: int) -> int:
    if n < 0:
        raise ValueError("ceil_sqrt is defined here only for nonnegative integers")
    root = math.isqrt(n)
    while root * root < n:
        root += 1
    while root > 0 and (root - 1) * (root - 1) >= n:
        root -= 1
    return root


def is_square(n: int) -> bool:
    if n < 0:
        return False
    root = math.isqrt(n)
    while root * root < n:
        root += 1
    while root > 0 and (root - 1) * (root - 1) >= n:
        root -= 1
    return root * root == n


def first_recurrence_square_offset(n: int, start: int, limit: int) -> int | None:
    for k in range(limit + 1):
        d_k = (start + k) * (start + k) - n
        if is_square(d_k):
            return k
    return None


def replay_row(row: dict) -> dict:
    n = int(row["N"])
    a = int(row["A"])
    half_gap = int(row["half_gap"])
    source = {
        "ceil_sqrt_N": row["ceil_sqrt_N"],
        "fermat_offset": row["fermat_offset"],
        "recurrence_candidates": row["recurrence_candidates"],
        "certificate_ok": row["certificate_ok"],
        "recurrence_decision": row["recurrence_decision"],
        "strict_reduction_over_fermat": row["strict_reduction_over_fermat"],
    }

    recomputed_ceil = ceil_sqrt(n)
    recomputed_offset = a - recomputed_ceil
    first_k = first_recurrence_square_offset(n, recomputed_ceil, recomputed_offset)
    recomputed = {
        "ceil_sqrt_N": recomputed_ceil,
        "fermat_offset": recomputed_offset,
        "first_square_offset": first_k,
        "recurrence_candidates": None if first_k is None else first_k + 1,
        "certificate_ok": (a * a == n + half_gap * half_gap),
        "recurrence_decision": RECURRENCE_DECISION
        if first_k == recomputed_offset
        else "mismatch: first recurrence square did not occur at Fermat offset",
        "strict_reduction_over_fermat": False
        if first_k == recomputed_offset
        else None,
    }

    comparisons = {
        "ceil_sqrt_N": recomputed["ceil_sqrt_N"] == source["ceil_sqrt_N"],
        "fermat_offset": recomputed["fermat_offset"] == source["fermat_offset"],
        "recurrence_candidates": recomputed["recurrence_candidates"]
        == source["recurrence_candidates"],
        "certificate_ok": recomputed["certificate_ok"] == source["certificate_ok"],
        "recurrence_decision": recomputed["recurrence_decision"]
        == source["recurrence_decision"],
        "strict_reduction_over_fermat": recomputed["strict_reduction_over_fermat"]
        == source["strict_reduction_over_fermat"],
    }
    mismatches = [
        {
            "field": field,
            "source": source[field],
            "recomputed": recomputed[field],
        }
        for field, ok in comparisons.items()
        if not ok
    ]
    if first_k != recomputed_offset:
        mismatches.append(
            {
                "field": "first_square_offset",
                "source": source["fermat_offset"],
                "recomputed": first_k,
            }
        )

    return {
        "family": row["family"],
        "bits": row["bits"],
        "N": n,
        "A": a,
        "half_gap": half_gap,
        "source": source,
        "recomputed": recomputed,
        "comparisons": comparisons,
        "mismatches": mismatches,
    }


def build_report() -> dict:
    source_digest = sha256_file(SOURCE_REPORT)
    with SOURCE_REPORT.open("r", encoding="utf-8") as handle:
        source_report = json.load(handle)

    rows = [replay_row(row) for row in source_report["rows"]]
    mismatch_count = sum(len(row["mismatches"]) for row in rows)
    families = sorted(row["family"] for row in rows)

    return {
        "problem_id": "problem_78",
        "work_order_id": "P078-W01-close-prime-first-success-lean-replay",
        "generated_at": "deterministic_no_runtime_timestamp",
        "source_report": str(SOURCE_REPORT),
        "source_report_sha256": source_digest,
        "row_count": len(rows),
        "families": families,
        "mismatch_count": mismatch_count,
        "first_success_offsets": {
            row["family"]: row["recomputed"]["first_square_offset"] for row in rows
        },
        "command_lines": [
            "python3 "
            "problem_78_close_prime_square_method_first_success_lean_gate/"
            "workstreams/P078-W01-close-prime-first-success-lean-replay/"
            "replay_p055_close_prime_square_gate.py --write-json"
        ],
        "bounded_claim_statement": BOUNDED_CLAIM,
        "rows": rows,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-json", action="store_true")
    args = parser.parse_args()

    report = build_report()
    if args.write_json:
        OUTPUT_REPORT.write_text(
            json.dumps(report, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
    print(
        json.dumps(
            {
                "row_count": report["row_count"],
                "families": report["families"],
                "mismatch_count": report["mismatch_count"],
                "output": str(OUTPUT_REPORT) if args.write_json else None,
            },
            sort_keys=True,
        )
    )
    return 0 if report["mismatch_count"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
