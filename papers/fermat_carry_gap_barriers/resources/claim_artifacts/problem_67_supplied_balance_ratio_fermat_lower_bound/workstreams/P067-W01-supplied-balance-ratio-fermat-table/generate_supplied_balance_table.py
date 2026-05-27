#!/usr/bin/env python3
"""Generate P067 supplied balance-ratio Fermat accounting rows.

The catalogue is intentionally finite and exact.  It uses P005 toy semiprime
fixtures, supplies either a rational q/p interval or a direct p interval, and
records the induced p and Fermat-midpoint intervals using integer arithmetic.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import time
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path
from typing import Any


WORKSTREAM = Path(__file__).resolve().parent
PROBLEM = WORKSTREAM.parents[1]
REPO = PROBLEM.parent
P005_RESULTS = (
    REPO
    / "problem_5_interval_leakage_coppersmith_bridge"
    / "workstreams"
    / "P005-W01-interval-leakage-catalogue"
    / "interval_leakage_catalogue_results.json"
)
RESULT_JSON = WORKSTREAM / "supplied_balance_ratio_fermat_table.json"
RESULT_MD = WORKSTREAM / "RESULT.md"
MANIFEST = PROBLEM / "artifacts" / "manifest.json"

RATIO_RADII = (8, 64, 256)
P_INTERVAL_RADII = (8, 64, 512)


def ceil_div(a: int, b: int) -> int:
    if b <= 0:
        raise ValueError("positive denominator required")
    return -(-a // b)


def ceil_sqrt(n: int) -> int:
    s = math.isqrt(n)
    return s if s * s == n else s + 1


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def rel(path: Path) -> str:
    return path.resolve().relative_to(REPO.resolve()).as_posix()


def load_p005_samples() -> tuple[list[dict[str, Any]], dict[tuple[int, int], dict[str, Any]]]:
    with P005_RESULTS.open() as f:
        data = json.load(f)

    samples: list[dict[str, Any]] = []
    seen: set[tuple[int, int, int, int]] = set()
    midpoint_baselines: dict[tuple[int, int], dict[str, Any]] = {}

    for index, row in enumerate(data["rows"]):
        key = (row["bit_size"], row["sample_id"], row["p"], row["q"])
        if key not in seen:
            seen.add(key)
            samples.append(row)
        baseline_key = (row["bit_size"], row["sample_id"])
        if (
            row.get("leakage_model") == "midpoint_a_interval"
            and baseline_key not in midpoint_baselines
        ):
            midpoint_baselines[baseline_key] = {
                "p005_row_index": index,
                "leakage_model": row["leakage_model"],
                "fermat_candidate_count": row["fermat_candidate_count"],
                "fermat_runtime_seconds": row["fermat_runtime_seconds"],
                "interval_lower": row["interval_lower"],
                "interval_upper": row["interval_upper"],
                "interval_half_width": row["interval_half_width"],
            }

    samples.sort(key=lambda r: (r["bit_size"], r["sample_id"], r["p"], r["q"]))
    return samples, midpoint_baselines


def ratio_bounds_to_p_interval(
    N: int, lo_num: int, lo_den: int, hi_num: int, hi_den: int
) -> tuple[int, int]:
    """Derive p bounds from lo <= N/p^2 <= hi with integer inequalities."""

    lower_square_floor = ceil_div(N * hi_den, hi_num)
    p_lo = ceil_sqrt(lower_square_floor)

    upper_square_ceiling = (N * lo_den) // lo_num
    p_hi = math.isqrt(upper_square_ceiling)
    return p_lo, p_hi


def midpoint_interval_from_p_interval(N: int, p_lo: int, p_hi: int) -> tuple[int, int]:
    """Return integer A bounds induced by p in [p_lo, p_hi], p <= sqrt(N)."""

    # A(p) = (p + N/p)/2 decreases for positive p <= sqrt(N).
    lo_twice_numer = p_hi * p_hi + N
    hi_twice_numer = p_lo * p_lo + N
    a_lo = ceil_div(lo_twice_numer, 2 * p_hi)
    a_hi = hi_twice_numer // (2 * p_lo)
    return a_lo, a_hi


def direct_enumerate(N: int, p_lo: int, p_hi: int) -> tuple[bool, list[int], float]:
    start = time.perf_counter()
    recovered: list[int] = []
    for x in range(p_lo, p_hi + 1):
        if x > 1 and N % x == 0:
            recovered.append(x)
    elapsed = time.perf_counter() - start
    return bool(recovered), recovered, elapsed


def rational_dict(value: Fraction) -> dict[str, int | str]:
    return {"num": value.numerator, "den": value.denominator, "repr": f"{value.numerator}/{value.denominator}"}


def build_row(
    *,
    ordinal: int,
    family: str,
    sample: dict[str, Any],
    band_label: str,
    supplied_band: dict[str, Any],
    p_lo: int,
    p_hi: int,
    p005_baseline: dict[str, Any],
) -> dict[str, Any]:
    p = int(sample["p"])
    q = int(sample["q"])
    N = int(sample["N"])
    A = (p + q) // 2
    s = ceil_sqrt(N)
    first_offset = A - s
    midpoint_lo, midpoint_hi = midpoint_interval_from_p_interval(N, p_lo, p_hi)
    lower_bound = max(0, midpoint_lo - s)
    recovered, recovered_factors, runtime = direct_enumerate(N, p_lo, p_hi)
    direct_candidate_count = p_hi - p_lo + 1

    flags = {
        "product_mismatch": p * q != N,
        "ceil_sqrt_witness_mismatch": not ((s - 1) * (s - 1) < N <= s * s),
        "midpoint_identity_mismatch": A * A != N + ((q - p) // 2) ** 2,
        "first_offset_mismatch": s + first_offset != A,
        "factor_interval_containment_mismatch": not (p_lo <= p <= p_hi),
        "midpoint_interval_containment_mismatch": not (midpoint_lo <= A <= midpoint_hi),
        "direct_recovery_mismatch": not (recovered and p in recovered_factors),
        "offset_lower_bound_mismatch": lower_bound > first_offset,
    }

    if family == "ratio_band_q_over_p":
        lo = Fraction(supplied_band["r_lo"]["num"], supplied_band["r_lo"]["den"])
        hi = Fraction(supplied_band["r_hi"]["num"], supplied_band["r_hi"]["den"])
        ratio = Fraction(q, p)
        flags["ratio_band_containment_mismatch"] = not (lo <= ratio <= hi)
        derived_lo, derived_hi = ratio_bounds_to_p_interval(
            N,
            supplied_band["r_lo"]["num"],
            supplied_band["r_lo"]["den"],
            supplied_band["r_hi"]["num"],
            supplied_band["r_hi"]["den"],
        )
        flags["ratio_promoted_bounds_mismatch"] = (derived_lo, derived_hi) != (p_lo, p_hi)

    mismatch_count = sum(1 for value in flags.values() if value)
    return {
        "row_id": f"p067-{ordinal:03d}",
        "source": "P005 deterministic semiprime sample",
        "source_sample_id": sample["sample_id"],
        "source_bit_size": sample["bit_size"],
        "sample_id": f"p005-b{sample['bit_size']}-s{sample['sample_id']}-{family}-{band_label}",
        "family": family,
        "band_label": band_label,
        "p": p,
        "q": q,
        "N": N,
        "bit_size": sample["bit_size"],
        "supplied_band": supplied_band,
        "induced_factor_interval": {"p_lo": p_lo, "p_hi": p_hi, "candidate_count": direct_candidate_count},
        "induced_midpoint_interval": {"A_lo": midpoint_lo, "A_hi": midpoint_hi},
        "ceil_sqrt_N": s,
        "success_midpoint_A": A,
        "gap_half": (q - p) // 2,
        "exact_first_offset": first_offset,
        "certified_offset_lower_bound": lower_bound,
        "direct_supplied_interval_baseline": {
            "method": "enumerate induced p interval and test divisibility",
            "candidate_count": direct_candidate_count,
            "runtime_seconds": runtime,
            "recovered": recovered,
            "recovered_factors": recovered_factors,
        },
        "p005_direct_fermat_interval_baseline": p005_baseline,
        "baseline_comparison": {
            "accounting_is_speedup_claim": False,
            "direct_supplied_interval_is_baseline_to_beat": True,
            "candidate_count_ratio_vs_p005_fermat": (
                f"{direct_candidate_count}/{p005_baseline['fermat_candidate_count']}"
            ),
        },
        "arithmetic_mismatch_flags": flags,
        "arithmetic_mismatch_count": mismatch_count,
    }


def generate_catalogue() -> dict[str, Any]:
    samples, baselines = load_p005_samples()
    rows: list[dict[str, Any]] = []
    ordinal = 0

    for sample in samples:
        p = int(sample["p"])
        q = int(sample["q"])
        N = int(sample["N"])
        sqrt_floor = math.isqrt(N)
        p005_baseline = baselines[(sample["bit_size"], sample["sample_id"])]

        for radius in RATIO_RADII:
            if p <= radius:
                raise ValueError(f"ratio radius {radius} is too large for p={p}")
            r_lo = Fraction(q, p + radius)
            r_hi = Fraction(q, p - radius)
            p_lo, p_hi = ratio_bounds_to_p_interval(
                N, r_lo.numerator, r_lo.denominator, r_hi.numerator, r_hi.denominator
            )
            row = build_row(
                ordinal=ordinal,
                family="ratio_band_q_over_p",
                sample=sample,
                band_label=f"radius_{radius}",
                supplied_band={"r_lo": rational_dict(r_lo), "r_hi": rational_dict(r_hi)},
                p_lo=p_lo,
                p_hi=p_hi,
                p005_baseline=p005_baseline,
            )
            rows.append(row)
            ordinal += 1

        for radius in P_INTERVAL_RADII:
            p_lo = max(2, p - radius)
            p_hi = min(sqrt_floor, p + radius)
            row = build_row(
                ordinal=ordinal,
                family="p_interval_band",
                sample=sample,
                band_label=f"radius_{radius}",
                supplied_band={"p_lo": p_lo, "p_hi": p_hi},
                p_lo=p_lo,
                p_hi=p_hi,
                p005_baseline=p005_baseline,
            )
            rows.append(row)
            ordinal += 1

    mismatch_total = sum(row["arithmetic_mismatch_count"] for row in rows)
    family_counts: dict[str, int] = {}
    for row in rows:
        family_counts[row["family"]] = family_counts.get(row["family"], 0) + 1

    return {
        "schema_version": 1,
        "problem_id": "problem_67",
        "work_order_id": "P067-W01-supplied-balance-ratio-fermat-table",
        "claim_boundary": (
            "Finite CPU-local accounting for explicitly supplied q/p ratio bands "
            "or direct p intervals only; no public-N-only leakage, Coppersmith, "
            "GNFS, average-case prime-gap, or practical RSA-break claim."
        ),
        "parameters": {
            "source_p005_results": rel(P005_RESULTS),
            "ratio_radii": list(RATIO_RADII),
            "p_interval_radii": list(P_INTERVAL_RADII),
            "sample_count": len(samples),
            "integer_safe_ratio_derivation": (
                "For r_lo <= q/p <= r_hi and pq=N, derive "
                "ceil_sqrt(ceil(N*r_hi.den/r_hi.num)) <= p <= "
                "floor_sqrt(floor(N*r_lo.den/r_lo.num))."
            ),
        },
        "summary": {
            "row_count": len(rows),
            "family_counts": family_counts,
            "arithmetic_mismatch_total": mismatch_total,
            "recovered_rows": sum(
                1 for row in rows if row["direct_supplied_interval_baseline"]["recovered"]
            ),
            "all_rows_recovered": all(
                row["direct_supplied_interval_baseline"]["recovered"] for row in rows
            ),
            "success_metric_met": len(rows) >= 80 and mismatch_total == 0,
            "paper_effect": (
                "Adds finite table/barrier accounting; the direct induced p-interval "
                "enumeration remains the baseline to beat."
            ),
        },
        "rows": rows,
    }


def write_json(data: dict[str, Any]) -> None:
    RESULT_JSON.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


def self_test(data: dict[str, Any]) -> None:
    assert data["summary"]["row_count"] >= 80
    assert set(data["summary"]["family_counts"]) >= {
        "ratio_band_q_over_p",
        "p_interval_band",
    }
    assert data["summary"]["arithmetic_mismatch_total"] == 0
    for row in data["rows"]:
        p = row["p"]
        q = row["q"]
        N = row["N"]
        s = row["ceil_sqrt_N"]
        A = row["success_midpoint_A"]
        p_lo = row["induced_factor_interval"]["p_lo"]
        p_hi = row["induced_factor_interval"]["p_hi"]
        A_lo = row["induced_midpoint_interval"]["A_lo"]
        A_hi = row["induced_midpoint_interval"]["A_hi"]
        assert p * q == N
        assert (s - 1) * (s - 1) < N <= s * s
        assert A == (p + q) // 2
        assert row["exact_first_offset"] == A - s
        assert p_lo <= p <= p_hi
        assert A_lo <= A <= A_hi
        assert row["certified_offset_lower_bound"] <= row["exact_first_offset"]
        assert row["direct_supplied_interval_baseline"]["recovered"] is True
        assert p in row["direct_supplied_interval_baseline"]["recovered_factors"]
        assert row["arithmetic_mismatch_count"] == 0


def update_manifest(data: dict[str, Any]) -> None:
    manifest = {
        "problem": "problem_67",
        "updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "artifacts": [
            {
                "path": rel(Path(__file__)),
                "kind": "script",
                "sha256": sha256(Path(__file__)),
                "command": (
                    "python3 "
                    + rel(Path(__file__))
                    + " --self-test"
                ),
            },
            {
                "path": rel(RESULT_JSON),
                "kind": "compact_json_result",
                "sha256": sha256(RESULT_JSON),
                "row_count": data["summary"]["row_count"],
                "family_counts": data["summary"]["family_counts"],
                "arithmetic_mismatch_total": data["summary"]["arithmetic_mismatch_total"],
                "parameters": data["parameters"],
                "command": (
                    "python3 "
                    + rel(Path(__file__))
                    + " --self-test"
                ),
            },
        ],
        "commands": [
            "python3 "
            + rel(Path(__file__))
            + " --self-test",
            "python3 "
            + rel(Path(__file__))
            + " --update-manifest",
            "python3 -m json.tool "
            + rel(RESULT_JSON)
            + " >/dev/null",
            "python3 -m json.tool "
            + rel(MANIFEST)
            + " >/dev/null",
        ],
        "claim_boundary": data["claim_boundary"],
    }
    if RESULT_MD.exists():
        manifest["artifacts"].append(
            {
                "path": rel(RESULT_MD),
                "kind": "result_note",
                "sha256": sha256(RESULT_MD),
            }
        )
    MANIFEST.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--update-manifest", action="store_true")
    parser.add_argument("--no-write-json", action="store_true")
    args = parser.parse_args()

    data = generate_catalogue()
    if args.self_test:
        self_test(data)
    should_write_json = not args.no_write_json and not (
        args.self_test and not args.update_manifest
    )
    if should_write_json:
        write_json(data)
    if args.update_manifest:
        if not RESULT_JSON.exists():
            write_json(data)
        update_manifest(data)

    print(
        json.dumps(
            {
                "row_count": data["summary"]["row_count"],
                "family_counts": data["summary"]["family_counts"],
                "arithmetic_mismatch_total": data["summary"]["arithmetic_mismatch_total"],
                "success_metric_met": data["summary"]["success_metric_met"],
                "result_json": rel(RESULT_JSON),
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
