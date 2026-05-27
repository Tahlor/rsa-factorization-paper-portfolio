#!/usr/bin/env python3
"""Verify the P082 W02 appendix table against the W01 replay report."""

from __future__ import annotations

import json
from pathlib import Path


WORKSTREAM = Path(__file__).resolve().parent
PROBLEM = WORKSTREAM.parents[1]
REPO = PROBLEM.parent
TABLE_PATH = WORKSTREAM / "appendix_boundary_table.json"
REPORT_PATH = (
    REPO
    / "problem_82_square_congruence_trivial_endpoint_boundary"
    / "workstreams"
    / "P082-W01-square-congruence-endpoint-classifier"
    / "square_endpoint_replay_report.json"
)


def load_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def assert_equal(label: str, observed: object, expected: object) -> None:
    if observed != expected:
        raise AssertionError(f"{label}: observed {observed!r}, expected {expected!r}")


def main() -> None:
    table = load_json(TABLE_PATH)
    report = load_json(REPORT_PATH)

    assert_equal("table row count", len(table["rows"]), 2)
    assert_equal("report row count", len(report["rows"]), 2)
    assert_equal("summary rows checked", table["summary"]["rows_checked"], 2)
    assert_equal(
        "summary mismatch count",
        table["summary"]["expected_vs_observed_mismatch_count"],
        0,
    )
    assert_equal("summary zero mismatches", table["summary"]["zero_mismatches"], True)

    report_rows = {(row["source"], row["row_id"]): row for row in report["rows"]}
    table_rows = {(row["source"], row["row_id"]): row for row in table["rows"]}
    assert_equal("row keys", sorted(table_rows), sorted(report_rows))

    for key, table_row in table_rows.items():
        report_row = report_rows[key]
        params = report_row["parameters"]
        observed = report_row["observed"]

        assert_equal(f"{key} N", table_row["N"], params["N"])
        assert_equal(f"{key} x", table_row["x"], params["x"])
        assert_equal(f"{key} y", table_row["y"], params["y"])
        assert_equal(f"{key} minus gcd", table_row["minus_gcd"], observed["minus_gcd"])
        assert_equal(f"{key} plus gcd", table_row["plus_gcd"], observed["plus_gcd"])
        assert_equal(
            f"{key} minus class",
            table_row["minus_endpoint_class"],
            observed["minus_endpoint_class"],
        )
        assert_equal(
            f"{key} plus class",
            table_row["plus_endpoint_class"],
            observed["plus_endpoint_class"],
        )
        assert_equal(
            f"{key} selected branch",
            table_row["selected_branch"],
            observed["selected_branch"],
        )
        assert_equal(f"{key} reason", table_row["reason_code"], observed["reason_code"])
        assert_equal(f"{key} mismatch count", table_row["mismatch_count"], 0)
        assert_equal(f"{key} report mismatches", report_row["mismatches"], [])

    print("verified 2 appendix rows against W01 replay report with zero mismatches")


if __name__ == "__main__":
    main()
