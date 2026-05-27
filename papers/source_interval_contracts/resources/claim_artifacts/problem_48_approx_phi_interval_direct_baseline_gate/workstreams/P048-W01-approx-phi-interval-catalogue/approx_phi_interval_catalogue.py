#!/usr/bin/env python3
"""Deterministic approximate-phi interval catalogue for Problem 48.

The script uses exact integer arithmetic only.  It treats phi_hat +/- E as
explicitly supplied side information, converts that interval to an interval for
s = p + q, and compares square-discriminant recovery with direct enumeration of
candidate factors in the induced p interval.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import random
from pathlib import Path
from typing import Any


SEED = 20260522
BIT_SIZES = [32, 48, 64, 80, 96]
SAMPLES_PER_BITS = 3
ERROR_RADII = [0, 1, 2, 4, 8, 16, 32, 64]
DIRECT_ENUMERATION_CAP = 10000
WORK_ORDER_ID = "P048-W01-approx-phi-interval-catalogue"
CLAIM_BOUNDARY = (
    "Rows use explicitly supplied approximate phi(N) intervals only; no "
    "ordinary public-N leakage, side-channel acquisition, Coppersmith/lattice "
    "speed-up, GNFS relevance, GPU result, remote-compute result, or practical "
    "RSA break is claimed."
)


def is_probable_prime(n: int) -> bool:
    """Deterministic Miller-Rabin for the sub-2^128 inputs generated here."""
    if n < 2:
        return False
    small_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    for p in small_primes:
        if n == p:
            return True
        if n % p == 0:
            return False

    d = n - 1
    s = 0
    while d % 2 == 0:
        s += 1
        d //= 2

    # These bases are more than enough for the generated <= 96-bit semiprimes.
    for a in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]:
        if a >= n:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def random_prime(bits: int, rng: random.Random) -> int:
    if bits < 2:
        raise ValueError("prime bit length must be at least 2")
    while True:
        n = rng.getrandbits(bits)
        n |= (1 << (bits - 1)) | 1
        if is_probable_prime(n):
            return n


def generate_samples() -> list[dict[str, Any]]:
    rng = random.Random(SEED)
    samples: list[dict[str, Any]] = []
    for bit_size in BIT_SIZES:
        prime_bits = bit_size // 2
        sample_index = 0
        while sample_index < SAMPLES_PER_BITS:
            p = random_prime(prime_bits, rng)
            q = random_prime(prime_bits, rng)
            if p == q:
                continue
            if p > q:
                p, q = q, p
            n = p * q
            if n.bit_length() != bit_size:
                continue
            sample_id = f"generated_b{bit_size}_s{sample_index}"
            samples.append(
                {
                    "source": "generated",
                    "sample_id": sample_id,
                    "bit_size": bit_size,
                    "prime_bit_length": prime_bits,
                    "N": n,
                    "p": p,
                    "q": q,
                    "phi": (p - 1) * (q - 1),
                }
            )
            sample_index += 1
    return samples


def p030_seed_records() -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    fixtures = [
        {
            "id": "valid_phi_33",
            "kind": "phi",
            "N": 33,
            "phi": 20,
            "p": 3,
            "q": 11,
            "accepted_as_seed": True,
        },
        {
            "id": "valid_lambda_cofactor_65",
            "kind": "lambda_with_cofactor",
            "N": 65,
            "lambda": 12,
            "cofactor": 4,
            "phi": 48,
            "p": 5,
            "q": 13,
            "accepted_as_seed": True,
        },
        {
            "id": "invalid_non_square_discriminant_35",
            "kind": "phi",
            "N": 35,
            "phi": 20,
            "accepted_as_seed": False,
            "reason": "invalid P030 fixture: non-square discriminant",
        },
        {
            "id": "invalid_factor_side_condition_33",
            "kind": "phi",
            "N": 33,
            "phi": 20,
            "accepted_as_seed": False,
            "reason": "invalid P030 fixture: supplied factor side condition mismatch",
        },
    ]
    seeds = []
    negative_controls = []
    for row in fixtures:
        if row["accepted_as_seed"]:
            p = int(row["p"])
            q = int(row["q"])
            if p > q:
                p, q = q, p
            seeds.append(
                {
                    "source": "p030_fixture",
                    "sample_id": row["id"],
                    "fixture_kind": row["kind"],
                    "N": row["N"],
                    "p": p,
                    "q": q,
                    "phi": row["phi"],
                }
            )
        else:
            negative_controls.append(row)
    return seeds, negative_controls


def first_true(lo: int, hi: int, predicate) -> int | None:
    if lo > hi or not predicate(hi):
        return None
    while lo < hi:
        mid = (lo + hi) // 2
        if predicate(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def last_true(lo: int, hi: int, predicate) -> int | None:
    if lo > hi or not predicate(lo):
        return None
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if predicate(mid):
            lo = mid
        else:
            hi = mid - 1
    return lo


def induced_factor_interval(n: int, s_low: int, s_high: int) -> tuple[int | None, int | None]:
    """Return exact candidate p interval for p <= sqrt(n) induced by s bounds."""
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


def discriminant_candidates(n: int, s_low: int, s_high: int) -> tuple[int, list[dict[str, int]]]:
    square_count = 0
    accepted: list[dict[str, int]] = []
    for s in range(s_low, s_high + 1):
        d = s * s - 4 * n
        if d < 0:
            continue
        g = math.isqrt(d)
        if g * g != d:
            continue
        square_count += 1
        if not parity_compatible(s, g):
            continue
        p = (s - g) // 2
        q = (s + g) // 2
        if p > q:
            p, q = q, p
        if p > 0 and q > 0 and p * q == n:
            accepted.append({"s": s, "D": d, "sqrt_D": g, "p": p, "q": q})
    return square_count, accepted


def parity_compatible(s: int, sqrt_d: int) -> bool:
    return (s - sqrt_d) % 2 == 0 and (s + sqrt_d) % 2 == 0


def direct_factor_baseline(
    n: int, low: int | None, high: int | None, expected_pair: tuple[int, int] | None
) -> dict[str, Any]:
    if low is None or high is None or low > high:
        return {
            "factor_interval_low": None,
            "factor_interval_high": None,
            "candidate_space_size": 0,
            "candidates_tested": 0,
            "cap_exceeded": False,
            "enumeration_cap": DIRECT_ENUMERATION_CAP,
            "runtime_seconds": 0.0,
            "runtime_note": "deterministic catalogue field; use candidates_tested for exact work accounting",
            "recovered_factor_status": "empty_interval",
            "recovered_pair": None,
        }

    candidate_space_size = high - low + 1
    cap_exceeded = candidate_space_size > DIRECT_ENUMERATION_CAP
    limit = min(high, low + DIRECT_ENUMERATION_CAP - 1)
    recovered_pair = None
    candidates_tested = 0
    for p in range(low, limit + 1):
        candidates_tested += 1
        if p > 1 and n % p == 0:
            q = n // p
            if p > q:
                p, q = q, p
            recovered_pair = {"p": p, "q": q}
            break

    if recovered_pair is None:
        status = "cap_exceeded_not_recovered" if cap_exceeded else "not_recovered"
    elif expected_pair is None:
        status = "recovered_factor"
    else:
        status = (
            "recovered_expected_factor"
            if (recovered_pair["p"], recovered_pair["q"]) == expected_pair
            else "recovered_unexpected_factor"
        )

    return {
        "factor_interval_low": low,
        "factor_interval_high": high,
        "candidate_space_size": candidate_space_size,
        "candidates_tested": candidates_tested,
        "cap_exceeded": cap_exceeded,
        "enumeration_cap": DIRECT_ENUMERATION_CAP,
        "runtime_seconds": 0.0,
        "runtime_note": "deterministic catalogue field; use candidates_tested for exact work accounting",
        "recovered_factor_status": status,
        "recovered_pair": recovered_pair,
    }


def build_row(sample: dict[str, Any], error_radius: int, row_id: str) -> dict[str, Any]:
    n = int(sample["N"])
    phi_hat = int(sample["phi"])
    phi_low = phi_hat - error_radius
    phi_high = phi_hat + error_radius
    s_low = n - phi_high + 1
    s_high = n - phi_low + 1
    p = int(sample["p"])
    q = int(sample["q"])
    if p > q:
        p, q = q, p
    true_s = p + q
    square_count, accepted = discriminant_candidates(n, s_low, s_high)
    low, high = induced_factor_interval(n, s_low, s_high)
    direct = direct_factor_baseline(n, low, high, (p, q))
    s_values_tested = max(0, s_high - s_low + 1)
    beats_direct = (
        bool(accepted)
        and s_values_tested > 0
        and direct["candidate_space_size"] >= 10 * s_values_tested
    )
    source = sample["source"]
    row: dict[str, Any] = {
        "row_id": row_id,
        "source": source,
        "sample_id": sample["sample_id"],
        "N": n,
        "p": p,
        "q": q,
        "phi_hat": phi_hat,
        "E": error_radius,
        "phi_low": phi_low,
        "phi_high": phi_high,
        "s_low": s_low,
        "s_high": s_high,
        "true_s": true_s,
        "true_s_in_interval": s_low <= true_s <= s_high,
        "s_values_tested": s_values_tested,
        "discriminant_square_candidates": square_count,
        "accepted_factor_pairs": accepted,
        "direct_factor_interval": {
            "low": direct["factor_interval_low"],
            "high": direct["factor_interval_high"],
        },
        "direct_candidate_space_size": direct["candidate_space_size"],
        "direct_candidates_tested": direct["candidates_tested"],
        "direct_cap_exceeded": direct["cap_exceeded"],
        "direct_enumeration_cap": direct["enumeration_cap"],
        "direct_runtime_seconds": direct["runtime_seconds"],
        "direct_runtime_note": direct["runtime_note"],
        "direct_recovered_factor_status": direct["recovered_factor_status"],
        "direct_recovered_pair": direct["recovered_pair"],
        "beats_direct_10x": beats_direct,
        "ten_x_metric": {
            "predeclared_rule": (
                "true iff a discriminant-square path recovers factors and "
                "direct_candidate_space_size >= 10 * s_values_tested"
            ),
            "direct_to_s_space_ratio": (
                direct["candidate_space_size"] / s_values_tested if s_values_tested else None
            ),
        },
    }
    if "bit_size" in sample:
        row["bit_size"] = sample["bit_size"]
        row["prime_bit_length"] = sample["prime_bit_length"]
    if "fixture_kind" in sample:
        row["fixture_kind"] = sample["fixture_kind"]
    return row


def build_catalogue() -> dict[str, Any]:
    generated = generate_samples()
    seed_rows, negative_controls = p030_seed_records()
    rows: list[dict[str, Any]] = []
    for sample in generated:
        for radius in ERROR_RADII:
            rows.append(
                build_row(
                    sample,
                    radius,
                    f"{sample['sample_id']}_E{radius}",
                )
            )
    for sample in seed_rows:
        rows.append(build_row(sample, 0, f"p030_{sample['sample_id']}_E0"))

    generated_rows = [row for row in rows if row["source"] == "generated"]
    exact_rows = [row for row in rows if row["E"] == 0]
    interval_mismatches = [
        row["row_id"] for row in generated_rows if not row["true_s_in_interval"]
    ]
    exact_recovery_failures = [
        row["row_id"]
        for row in exact_rows
        if not any(
            pair["p"] == row["p"] and pair["q"] == row["q"]
            for pair in row["accepted_factor_pairs"]
        )
    ]
    direct_baseline_missing = [
        row["row_id"] for row in rows if row["direct_candidate_space_size"] is None
    ]
    rows_beating_direct = [row["row_id"] for row in rows if row["beats_direct_10x"]]

    return {
        "schema": "p048_approx_phi_interval_catalogue_v1",
        "problem_id": "problem_48",
        "work_order_id": WORK_ORDER_ID,
        "claim_boundary": CLAIM_BOUNDARY,
        "parameters": {
            "seed": SEED,
            "bit_sizes": BIT_SIZES,
            "samples_per_bits": SAMPLES_PER_BITS,
            "generated_error_radii": ERROR_RADII,
            "direct_enumeration_cap": DIRECT_ENUMERATION_CAP,
            "ten_x_metric_rule": (
                "beats_direct_10x is true iff accepted_factor_pairs is nonempty "
                "and direct_candidate_space_size >= 10 * s_values_tested"
            ),
        },
        "summary": {
            "row_count": len(rows),
            "generated_row_count": len(generated_rows),
            "p030_seed_row_count": len(seed_rows),
            "negative_control_count": len(negative_controls),
            "interval_arithmetic_mismatches": len(interval_mismatches),
            "exact_recovery_failures": len(exact_recovery_failures),
            "direct_baseline_missing": len(direct_baseline_missing),
            "rows_beating_direct_10x": len(rows_beating_direct),
            "direct_cap_exceeded_rows": sum(1 for row in rows if row["direct_cap_exceeded"]),
        },
        "samples": generated,
        "p030_seed_records": seed_rows,
        "negative_controls": negative_controls,
        "checks": {
            "interval_mismatch_row_ids": interval_mismatches,
            "exact_recovery_failure_row_ids": exact_recovery_failures,
            "direct_baseline_missing_row_ids": direct_baseline_missing,
            "rows_beating_direct_10x": rows_beating_direct,
        },
        "rows": rows,
    }


def run_self_tests() -> None:
    # Exact supplied-phi recovery.
    exact = build_row(
        {"source": "self_test", "sample_id": "exact_77", "N": 77, "p": 7, "q": 11, "phi": 60},
        0,
        "self_test_exact_77",
    )
    assert exact["accepted_factor_pairs"] == [{"s": 18, "D": 16, "sqrt_D": 4, "p": 7, "q": 11}]
    assert exact["direct_recovered_factor_status"] == "recovered_expected_factor"

    # Widened interval includes the true factorization.
    widened = build_row(
        {"source": "self_test", "sample_id": "wide_143", "N": 143, "p": 11, "q": 13, "phi": 120},
        5,
        "self_test_wide_143",
    )
    assert widened["true_s_in_interval"]
    assert any(pair["p"] == 11 and pair["q"] == 13 for pair in widened["accepted_factor_pairs"])

    # Direct-baseline divisibility checks recover only actual divisors.
    low, high = induced_factor_interval(143, 24, 24)
    direct = direct_factor_baseline(143, low, high, (11, 13))
    assert (low, high) == (11, 11)
    assert direct["recovered_pair"] == {"p": 11, "q": 13}

    # Reject non-square discriminants and malformed parity certificates.  A
    # square D=s^2-4N has compatible parity automatically, so the parity guard is
    # tested directly on a synthetic malformed square-root witness.
    non_square_count, non_square_pairs = discriminant_candidates(35, 16, 16)
    assert non_square_count == 0
    assert non_square_pairs == []
    assert not parity_compatible(5, 2)
    assert parity_compatible(5, 1)

    catalogue = build_catalogue()
    assert catalogue["summary"]["generated_row_count"] == 120
    assert catalogue["summary"]["row_count"] >= 120
    assert catalogue["summary"]["interval_arithmetic_mismatches"] == 0
    assert catalogue["summary"]["exact_recovery_failures"] == 0
    assert catalogue["summary"]["direct_baseline_missing"] == 0


def write_catalogue(output: Path) -> dict[str, Any]:
    catalogue = build_catalogue()
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(catalogue, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return catalogue


def sha256_path(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true", help="run internal self-tests")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("approx_phi_interval_catalogue.json"),
        help="catalogue output path",
    )
    args = parser.parse_args()

    if args.self_test:
        run_self_tests()
        print("self-test passed")
        return

    catalogue = write_catalogue(args.output)
    print(
        json.dumps(
            {
                "output": str(args.output),
                "row_count": catalogue["summary"]["row_count"],
                "generated_row_count": catalogue["summary"]["generated_row_count"],
                "interval_arithmetic_mismatches": catalogue["summary"][
                    "interval_arithmetic_mismatches"
                ],
                "exact_recovery_failures": catalogue["summary"]["exact_recovery_failures"],
                "rows_beating_direct_10x": catalogue["summary"]["rows_beating_direct_10x"],
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
