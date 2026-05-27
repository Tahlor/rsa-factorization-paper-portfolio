#!/usr/bin/env python3
"""Replay three supplied-prime-bit audit rows for P071.

The replay uses only machine-readable width/count fields and recorded symbolic
count strings from prior audit JSON. It does not use hidden prime values.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


WORKSTREAM = Path(
    "problem_71_supplied_prime_bits_interval_formal_gate/"
    "workstreams/P071-W01-supplied-bit-interval-formal-gate"
)

SELECTED_ROWS = [
    {
        "role": "high_p",
        "source_problem": "P038",
        "path": Path(
            "problem_38_supplied_prime_bits_coppersmith_boundary/"
            "workstreams/P038-W01-supplied-prime-bit-boundary-audit/"
            "supplied_prime_bit_boundary_audit_report.json"
        ),
        "name": "supplied_p_high_256_bits",
        "selection_reason": "required P038 high-bit p row",
    },
    {
        "role": "low_p",
        "source_problem": "P043",
        "path": Path(
            "problem_43_supplied_prime_bits_coppersmith_boundary/"
            "workstreams/P043-W01-supplied-prime-bit-boundary-audit/"
            "supplied_prime_bit_boundary_audit_report.json"
        ),
        "name": "supplied_low_bits_p_univariate",
        "selection_reason": "required P043 low-bit p row",
    },
    {
        "role": "mixed_same_prime_high_low_p",
        "source_problem": "P038",
        "path": Path(
            "problem_38_supplied_prime_bits_coppersmith_boundary/"
            "workstreams/P038-W01-supplied-prime-bit-boundary-audit/"
            "supplied_prime_bit_boundary_audit_report.json"
        ),
        "name": "supplied_p_high_256_low_256_mixed_bits",
        "selection_reason": (
            "P043 mixed rows are across-prime; selected P038 same-prime "
            "high/low p row"
        ),
    },
]


def repo_root() -> Path:
    return Path(__file__).resolve().parents[3]


def load_row(root: Path, row_spec: dict[str, Any]) -> dict[str, Any]:
    report_path = root / row_spec["path"]
    report = json.loads(report_path.read_text())
    rows = {row["name"]: row for row in report["rows"]}
    try:
        return rows[row_spec["name"]]
    except KeyError as exc:
        raise SystemExit(f"missing selected row {row_spec['name']} in {report_path}") from exc


def source_widths(row: dict[str, Any]) -> dict[str, int]:
    baseline = row.get("direct_enumeration_baseline", {})
    if isinstance(baseline.get("source_bit_widths"), dict):
        return dict(baseline["source_bit_widths"])
    widths: dict[str, int] = {}
    for source in row.get("supplied_prime_bit_sources", []):
        prime = source.get("prime")
        pos = source.get("bit_position")
        known = source.get("known_bits")
        if prime and pos and isinstance(known, int):
            widths[f"{prime}_{pos}_bits"] = known
    return widths


def unknown_widths(row: dict[str, Any]) -> list[int]:
    baseline = row.get("direct_enumeration_baseline", {})
    if isinstance(baseline.get("unknown_width_bits"), list):
        return list(baseline["unknown_width_bits"])
    if isinstance(baseline.get("remaining_unknown_bit_width"), int):
        return [baseline["remaining_unknown_bit_width"]]
    if isinstance(baseline.get("count_bits"), int):
        return [baseline["count_bits"]]
    unknowns = row.get("unknown_bit_widths")
    if isinstance(unknowns, dict) and all(isinstance(v, int) for v in unknowns.values()):
        return list(unknowns.values())
    return []


def formula_strings(row: dict[str, Any]) -> list[str]:
    baseline = row.get("direct_enumeration_baseline", {})
    values = []
    for key in (
        "symbolic_count",
        "remaining_direct_enumeration_count_formula",
        "deduplicated_count_formula",
    ):
        value = baseline.get(key)
        if isinstance(value, str):
            values.append(value)
    return values


def replay_row(root: Path, row_spec: dict[str, Any]) -> dict[str, Any]:
    row = load_row(root, row_spec)
    baseline = row.get("direct_enumeration_baseline", {})
    widths = unknown_widths(row)
    mismatch_fields: list[str] = []
    blockers: list[str] = []

    if not widths:
        blockers.append("missing machine-readable unknown width")

    recomputed_count_bits = sum(widths) if widths else None
    recomputed_symbolic_count = (
        f"2^{recomputed_count_bits}" if recomputed_count_bits is not None else None
    )

    recorded_exact_count = baseline.get("exact_count")
    exact_count_match = None
    if isinstance(recorded_exact_count, int) and recomputed_count_bits is not None:
        exact_count_match = recorded_exact_count == (1 << recomputed_count_bits)
        if not exact_count_match:
            mismatch_fields.append("direct_enumeration_baseline.exact_count")

    recorded_count_bits = baseline.get("count_bits")
    count_bits_match = None
    if isinstance(recorded_count_bits, int) and recomputed_count_bits is not None:
        count_bits_match = recorded_count_bits == recomputed_count_bits
        if not count_bits_match:
            mismatch_fields.append("direct_enumeration_baseline.count_bits")

    formulas = formula_strings(row)
    formula_match = None
    if recomputed_symbolic_count is not None:
        if formulas:
            formula_match = any(recomputed_symbolic_count in formula for formula in formulas)
            if not formula_match:
                mismatch_fields.append("direct_enumeration_baseline.formula")
        elif recorded_exact_count is None:
            blockers.append("missing recorded exact count or symbolic formula")

    return {
        "row_name": row_spec["name"],
        "source_problem": row_spec["source_problem"],
        "source_path": str(row_spec["path"]),
        "role": row_spec["role"],
        "selection_reason": row_spec["selection_reason"],
        "template": row.get("template_family") or row.get("template_kind"),
        "polynomial_shape": row.get("polynomial_shape"),
        "supplied_widths": source_widths(row),
        "unknown_width_bits": widths,
        "recomputed_count_bits": recomputed_count_bits,
        "recomputed_symbolic_count": recomputed_symbolic_count,
        "recorded_exact_count": recorded_exact_count,
        "recorded_count_bits": recorded_count_bits,
        "recorded_formulas": formulas,
        "exact_count_match": exact_count_match,
        "count_bits_match": count_bits_match,
        "formula_match": formula_match,
        "mismatch": bool(mismatch_fields),
        "mismatch_fields": mismatch_fields,
        "blockers": blockers,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--write-json",
        action="store_true",
        help="write the compact replay report beside this script",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=WORKSTREAM / "supplied_bit_replay_report.json",
    )
    args = parser.parse_args()

    root = repo_root()
    rows = [replay_row(root, spec) for spec in SELECTED_ROWS]
    mismatch_count = sum(1 for row in rows if row["mismatch"])
    blocker_count = sum(len(row["blockers"]) for row in rows)
    report = {
        "artifact": "P071-W01 supplied-bit interval formal gate replay",
        "selected_row_count": len(rows),
        "selected_roles": [row["role"] for row in rows],
        "mixed_selection_note": (
            "P043 mixed rows are across-prime, so the selected mixed same-prime "
            "row is from P038."
        ),
        "mismatch_count": mismatch_count,
        "blocker_count": blocker_count,
        "rows": rows,
        "claim_boundary": (
            "CPU-local direct baseline replay for three explicitly supplied "
            "prime-bit audit rows only."
        ),
    }

    if args.write_json:
        output_path = root / args.output
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if mismatch_count == 0 and blocker_count == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
