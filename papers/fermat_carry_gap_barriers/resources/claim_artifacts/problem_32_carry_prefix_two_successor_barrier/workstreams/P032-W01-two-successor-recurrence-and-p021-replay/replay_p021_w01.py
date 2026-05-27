#!/usr/bin/env python3
"""Replay P021 W01 row-level carry-prefix expectations for P032 W01."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
DEFAULT_SOURCE = (
    ROOT
    / "problem_21_global_carry_chain_consistency_barrier"
    / "workstreams"
    / "P021-W01-global-carry-branch-counter"
    / "results.json"
)
DEFAULT_OUTPUT = Path(__file__).with_name("p021_replay_summary.json")


def first_non_doubling_column(live_states: list[dict[str, Any]]) -> int | None:
    for entry in live_states:
        column = entry["column"]
        if entry["live_states_after_column"] != (1 << column):
            return column
    return None


def expected_doubling_mismatches(row: dict[str, Any]) -> list[str]:
    bounds = row["factor_bit_length_bounds"]
    p_bits = bounds["p_bits"]
    q_bits = bounds["q_bits"]
    live_states = row["live_states_by_column"]
    completed = row["completed_all_columns"]
    cutoff_reason = row["cutoff_reason"]

    mismatches: list[str] = []
    if p_bits != q_bits:
        mismatches.append(f"factor bit bounds differ: p_bits={p_bits} q_bits={q_bits}")
        return mismatches

    top_bit_column = p_bits - 1
    last_column = live_states[-1]["column"]
    if completed:
        expected_last_early = top_bit_column - 1
    elif cutoff_reason:
        expected_last_early = min(last_column, top_bit_column - 1)
    else:
        mismatches.append("row is neither completed nor cutoff")
        expected_last_early = min(last_column, top_bit_column - 1)

    for entry in live_states:
        column = entry["column"]
        if column > expected_last_early:
            continue
        expected = 1 << column
        actual = entry["live_states_after_column"]
        if actual != expected:
            mismatches.append(
                f"column {column}: live_states_after_column={actual}, expected {expected}"
            )

    return mismatches


def check_completed_row(row: dict[str, Any]) -> list[str]:
    sample_id = row["sample_id"]
    p_bits = row["factor_bit_length_bounds"]["p_bits"]
    expected_first_non_doubling = p_bits - 1
    mismatches: list[str] = []

    expected_by_sample = {
        "bits24_sample0": {"branch_count": 2989, "leaf_or_live_state_count": 2},
        "bits24_sample1": {"branch_count": 3171, "leaf_or_live_state_count": 2},
        "bits32_sample0": {"branch_count": 49455, "leaf_or_live_state_count": 2},
        "bits32_sample1": {"branch_count": 49193, "leaf_or_live_state_count": 2},
    }
    expected = expected_by_sample.get(sample_id)
    if expected is None:
        mismatches.append(f"unexpected completed sample_id {sample_id}")
        return mismatches

    for key, value in expected.items():
        if row[key] != value:
            mismatches.append(f"{key}={row[key]}, expected {value}")
    if row["completed_all_columns"] is not True:
        mismatches.append("completed_all_columns is not true")
    if row["cutoff_reason"] is not None:
        mismatches.append(f"cutoff_reason={row['cutoff_reason']}, expected null")
    if row["all_inferred_singletons_agree_with_true_factor"] is not True:
        mismatches.append("singleton agreement is not true")
    if row["exact_solution_pairs_match_generated_factors_when_complete"] is not True:
        mismatches.append("exact completed solution pair check is not true")

    first_non = first_non_doubling_column(row["live_states_by_column"])
    if first_non != expected_first_non_doubling:
        mismatches.append(
            f"first_non_doubling_column={first_non}, expected {expected_first_non_doubling}"
        )
    return mismatches


def check_cutoff_row(row: dict[str, Any]) -> list[str]:
    mismatches: list[str] = []
    expected = {
        "branch_count": 524287,
        "leaf_or_live_state_count": 262144,
        "completed_all_columns": False,
        "cutoff_reason": "live_state_cutoff>250000",
        "forced_bit_fraction_nonpublic": 0.0,
    }
    for key, value in expected.items():
        if row[key] != value:
            mismatches.append(f"{key}={row[key]}, expected {value}")
    last_column = row["live_states_by_column"][-1]["column"]
    if last_column != 18:
        mismatches.append(f"cutoff column={last_column}, expected 18")
    first_non = first_non_doubling_column(row["live_states_by_column"])
    if first_non is not None:
        mismatches.append(f"first_non_doubling_column={first_non}, expected none before cutoff")
    return mismatches


def build_summary(source: Path) -> dict[str, Any]:
    data = json.loads(source.read_text())
    rows = data["rows"]
    summaries: list[dict[str, Any]] = []
    mismatches: list[dict[str, Any]] = []

    expected_samples = {
        "bits24_sample0",
        "bits24_sample1",
        "bits32_sample0",
        "bits32_sample1",
        "bits40_sample0",
        "bits40_sample1",
        "bits48_sample0",
        "bits48_sample1",
    }
    seen_samples = {row["sample_id"] for row in rows}
    for sample_id in sorted(expected_samples - seen_samples):
        mismatches.append({"sample_id": sample_id, "mismatches": ["missing row"]})
    for sample_id in sorted(seen_samples - expected_samples):
        mismatches.append({"sample_id": sample_id, "mismatches": ["unexpected row"]})

    for row in rows:
        sample_id = row["sample_id"]
        total_bits = row["total_bits"]
        p_bits = row["factor_bit_length_bounds"]["p_bits"]
        row_mismatches = expected_doubling_mismatches(row)
        if total_bits in (24, 32):
            row_mismatches.extend(check_completed_row(row))
        elif total_bits in (40, 48):
            row_mismatches.extend(check_cutoff_row(row))
        else:
            row_mismatches.append(f"unexpected total_bits {total_bits}")

        first_non = first_non_doubling_column(row["live_states_by_column"])
        summary = {
            "sample_id": sample_id,
            "total_bits": total_bits,
            "factor_bits": p_bits,
            "completed_all_columns": row["completed_all_columns"],
            "branch_count": row["branch_count"],
            "leaf_or_live_state_count": row["leaf_or_live_state_count"],
            "all_inferred_singletons_agree_with_true_factor": row[
                "all_inferred_singletons_agree_with_true_factor"
            ],
            "singleton_mismatch_count": len(row["singleton_mismatches"]),
            "cutoff_reason": row["cutoff_reason"],
            "cutoff_column": None
            if row["completed_all_columns"]
            else row["live_states_by_column"][-1]["column"],
            "forced_bit_fraction_nonpublic": row["forced_bit_fraction_nonpublic"],
            "first_non_doubling_column": first_non,
            "top_bit_column": p_bits - 1,
            "early_doubling_checked_through_column": min(
                row["live_states_by_column"][-1]["column"], p_bits - 2
            ),
            "mismatch_count": len(row_mismatches),
        }
        summaries.append(summary)
        if row_mismatches:
            mismatches.append({"sample_id": sample_id, "mismatches": row_mismatches})

    return {
        "schema_version": 1,
        "source": str(source),
        "row_count": len(rows),
        "expected_row_count": 8,
        "zero_mismatches": not mismatches,
        "mismatch_count": sum(len(entry["mismatches"]) for entry in mismatches),
        "mismatches": mismatches,
        "rows": summaries,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--write-json", action="store_true")
    args = parser.parse_args()

    summary = build_summary(args.source)
    if args.write_json:
        args.output.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    print(json.dumps({k: summary[k] for k in ("row_count", "zero_mismatches", "mismatch_count")}))
    return 0 if summary["zero_mismatches"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
