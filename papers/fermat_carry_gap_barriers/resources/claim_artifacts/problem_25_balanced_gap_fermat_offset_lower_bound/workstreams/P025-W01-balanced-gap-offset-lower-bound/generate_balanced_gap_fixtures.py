#!/usr/bin/env python3
"""Generate and verify compact P025 balanced-gap Fermat fixtures."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
from typing import Any


BITS = (32, 48, 64, 80)
SAMPLES_PER_BITS = 2
SEED = "P025-W01-deterministic-v1"


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    small_primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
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
    for a in small_primes:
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


def next_prime(n: int) -> int:
    if n <= 2:
        return 2
    if n % 2 == 0:
        n += 1
    while not is_prime(n):
        n += 2
    return n


def prev_prime(n: int) -> int:
    if n <= 2:
        raise ValueError("no odd previous prime in requested range")
    if n % 2 == 0:
        n -= 1
    while n >= 3 and not is_prime(n):
        n -= 2
    if n < 3:
        raise ValueError("no odd previous prime in requested range")
    return n


def ceil_sqrt(n: int) -> int:
    r = math.isqrt(n)
    return r if r * r == n else r + 1


def is_square(n: int) -> bool:
    if n < 0:
        return False
    r = math.isqrt(n)
    return r * r == n


def first_fermat_success(N: int, s: int, A: int) -> int | None:
    for a in range(s, A + 1):
        if is_square(a * a - N):
            return a
    return None


def make_fixture(total_bits: int, sample: int) -> dict[str, Any]:
    half = total_bits // 2
    high = 1 << half
    # Keep p and q near 2^half while selecting gaps large enough to certify
    # a positive lower-bound m and small enough for exact CPU scans.
    gap_target = math.isqrt(high) * (3 + sample) + 37 * total_bits
    base_delta = gap_target + 700 + 97 * sample + total_bits
    p = prev_prime(high - base_delta)
    q = next_prime(p + 2 * gap_target)
    for bump in range(200):
        N = p * q
        if N.bit_length() == total_bits and q > p:
            break
        p = prev_prime(high - base_delta - 257 * (bump + 1))
        q = next_prime(p + 2 * gap_target + 2 * bump)
    else:
        raise RuntimeError(f"could not build {total_bits}-bit fixture {sample}")

    g = (q - p) // 2
    A = (p + q) // 2
    s = ceil_sqrt(N)
    offset = A - s
    B = q
    m = (g * g) // (2 * B)
    first_success = first_fermat_success(N, s, A)

    checks = {
        "explicit_gap_even": q == p + 2 * g,
        "square_gap_identity": A * A == N + g * g,
        "ceil_sqrt_witness": (s == 0 or (s - 1) * (s - 1) < N) and N <= s * s,
        "certificate_condition": 2 * B * m <= g * g,
        "lower_bound_holds": m <= offset,
        "positive_certified_bound": m > 0,
        "first_success_at_A": first_success == A,
        "no_earlier_square_gap": first_success == A,
    }
    if not all(checks.values()):
        failed = [key for key, value in checks.items() if not value]
        raise AssertionError(f"fixture {total_bits}/{sample} failed {failed}")

    return {
        "total_bits": total_bits,
        "sample": sample,
        "p": p,
        "q": q,
        "N": N,
        "g": g,
        "A": A,
        "s": s,
        "actual_offset": offset,
        "B": B,
        "certified_lower_bound_m": m,
        "first_success_a": first_success,
        "checks": checks,
    }


def output_payload() -> dict[str, Any]:
    rows = [
        make_fixture(total_bits, sample)
        for total_bits in BITS
        for sample in range(SAMPLES_PER_BITS)
    ]
    return {
        "work_order_id": "P025-W01-balanced-gap-offset-lower-bound",
        "seed": SEED,
        "bits": list(BITS),
        "samples_per_bits": SAMPLES_PER_BITS,
        "rows": rows,
    }


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--write-json", action="store_true")
    parser.add_argument(
        "--output",
        default="balanced_gap_fixtures.json",
        help="path relative to this script unless absolute",
    )
    args = parser.parse_args()

    payload = output_payload()
    if args.self_test:
        assert len(payload["rows"]) == len(BITS) * SAMPLES_PER_BITS
        assert all(all(row["checks"].values()) for row in payload["rows"])

    out_path = Path(args.output)
    if not out_path.is_absolute():
        out_path = Path(__file__).resolve().parent / out_path
    if args.write_json:
        out_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
        print(f"wrote {out_path}")
        print(f"sha256 {sha256_file(out_path)}")
    else:
        print(json.dumps(payload, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
