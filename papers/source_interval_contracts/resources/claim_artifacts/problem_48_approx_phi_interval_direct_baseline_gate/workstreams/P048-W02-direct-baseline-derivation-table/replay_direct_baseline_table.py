#!/usr/bin/env python3
"""Replay W01 direct factor-interval baselines for Problem 48.

The replay treats the W01 JSON as authoritative for row fields, then
recomputes only the direct p-interval implied by N, s_low, and s_high.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any, Callable


WORK_ORDER_ID = "P048-W02-direct-baseline-derivation-table"
SOURCE_CATALOGUE_PATH = (
    "problem_48_approx_phi_interval_direct_baseline_gate/workstreams/"
    "P048-W01-approx-phi-interval-catalogue/approx_phi_interval_catalogue.json"
)
DEFAULT_W01_JSON = (
    Path(__file__).resolve().parents[1]
    / "P048-W01-approx-phi-interval-catalogue"
    / "approx_phi_interval_catalogue.json"
)
DEFAULT_OUTPUT = Path(__file__).with_name("direct_baseline_10x_table.json")


def first_true(lo: int, hi: int, predicate: Callable[[int], bool]) -> int | None:
    if lo > hi or not predicate(hi):
        return None
    while lo < hi:
        mid = (lo + hi) // 2
        if predicate(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def last_true(lo: int, hi: int, predicate: Callable[[int], bool]) -> int | None:
    if lo > hi or not predicate(lo):
        return None
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if predicate(mid):
            lo = mid
        else:
            hi = mid - 1
    return lo


def direct_factor_interval(n: int, s_low: int, s_high: int) -> tuple[int | None, int | None]:
    """Return the exact candidate p interval, p <= floor(sqrt(N)).

    For a fixed supplied sum s = p + q, candidate p values are the smaller
    roots of x^2 - sx + N. Over s in [s_low, s_high], the lower endpoint is
    controlled by s_high. The upper endpoint is controlled by s_low unless
    s_low is at or below 2*sqrt(N), in which case every p up to sqrt(N) remains
    possible under the interval inequality.
    """
    sqrt_n = math.isqrt(n)
    if s_high * s_high < 4 * n:
        return None, None

    lower = first_true(1, sqrt_n, lambda x: x * x - s_high * x + n <= 0)
    if lower is None:
        return None, None

    if s_low * s_low <= 4 * n:
        upper = sqrt_n
    else:
        upper = last_true(1, sqrt_n, lambda x: x * x - s_low * x + n >= 0)
    if upper is None or lower > upper:
        return None, None
    return lower, upper


def candidate_space_size(low: int | None, high: int | None) -> int:
    if low is None or high is None or low > high:
        return 0
    return high - low + 1


def direct_ratio(direct_size: int, s_values_tested: int) -> float | None:
    if s_values_tested <= 0:
        return None
    return direct_size / s_values_tested


def replay_row(row: dict[str, Any]) -> dict[str, Any]:
    low, high = direct_factor_interval(int(row["N"]), int(row["s_low"]), int(row["s_high"]))
    size = candidate_space_size(low, high)
    s_values = int(row["s_values_tested"])
    verdict = bool(row["accepted_factor_pairs"]) and s_values > 0 and size >= 10 * s_values
    return {
        "row_id": row["row_id"],
        "direct_factor_interval": {"low": low, "high": high},
        "direct_candidate_space_size": size,
        "beats_direct_10x": verdict,
        "direct_to_s_space_ratio": direct_ratio(size, s_values),
    }


def mismatch_for(row: dict[str, Any], replayed: dict[str, Any]) -> dict[str, Any] | None:
    expected_interval = row["direct_factor_interval"]
    expected_size = row["direct_candidate_space_size"]
    expected_verdict = row["beats_direct_10x"]
    if (
        expected_interval == replayed["direct_factor_interval"]
        and expected_size == replayed["direct_candidate_space_size"]
        and expected_verdict == replayed["beats_direct_10x"]
    ):
        return None
    return {
        "row_id": row["row_id"],
        "expected": {
            "direct_factor_interval": expected_interval,
            "direct_candidate_space_size": expected_size,
            "beats_direct_10x": expected_verdict,
        },
        "replayed": {
            "direct_factor_interval": replayed["direct_factor_interval"],
            "direct_candidate_space_size": replayed["direct_candidate_space_size"],
            "beats_direct_10x": replayed["beats_direct_10x"],
        },
    }


def build_table(catalogue: dict[str, Any]) -> dict[str, Any]:
    rows = catalogue["rows"]
    first_mismatch = None
    replayed_by_id: dict[str, dict[str, Any]] = {}
    for row in rows:
        replayed = replay_row(row)
        replayed_by_id[row["row_id"]] = replayed
        mismatch = mismatch_for(row, replayed)
        if mismatch is not None and first_mismatch is None:
            first_mismatch = mismatch

    beats_rows = [row for row in rows if row["beats_direct_10x"]]
    compact_rows = []
    for row in beats_rows:
        replayed = replayed_by_id[row["row_id"]]
        compact_rows.append(
            {
                "row_id": row["row_id"],
                "bit_size": row.get("bit_size"),
                "sample_id": row["sample_id"],
                "error_radius": row["E"],
                "s_values_tested": row["s_values_tested"],
                "direct_candidate_space_size": replayed["direct_candidate_space_size"],
                "direct_cap_exceeded": row["direct_cap_exceeded"],
                "direct_to_s_space_ratio": replayed["direct_to_s_space_ratio"],
            }
        )

    return {
        "schema": "p048_w02_direct_baseline_10x_table_v1",
        "problem_id": "problem_48",
        "work_order_id": WORK_ORDER_ID,
        "source_catalogue": SOURCE_CATALOGUE_PATH,
        "replay_scope": (
            "Recomputes direct factor interval, direct candidate-space size, "
            "and beats_direct_10x from W01 row fields N, s_low, s_high, "
            "s_values_tested, and accepted_factor_pairs."
        ),
        "summary": {
            "rows_replayed": len(rows),
            "mismatch_count": 0 if first_mismatch is None else 1,
            "first_mismatch": first_mismatch,
            "beats_direct_10x_rows": len(compact_rows),
            "families": sorted({row["sample_id"] for row in compact_rows}),
        },
        "rows": compact_rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=DEFAULT_W01_JSON)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    catalogue = json.loads(args.input.read_text(encoding="utf-8"))
    table = build_table(catalogue)
    args.output.write_text(json.dumps(table, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                "output": str(args.output),
                "rows_replayed": table["summary"]["rows_replayed"],
                "mismatch_count": table["summary"]["mismatch_count"],
                "beats_direct_10x_rows": table["summary"]["beats_direct_10x_rows"],
                "families": table["summary"]["families"],
            },
            sort_keys=True,
        )
    )
    if table["summary"]["mismatch_count"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
