#!/usr/bin/env python3
"""Deterministic CPU fixture for P013-W01.

The fixture generates small known odd semiprimes from deterministic primes,
enumerates their divisor pairs from the known construction, and checks that
each odd divisor pair gives the expected Fermat square-gap witness at its
midpoint.  It does not attempt to factor unknown RSA moduli.
"""

from __future__ import annotations

import json
from math import isqrt
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "artifacts" / "P013-W01-minimal-pair-fixture.json"


def is_probable_prime(n: int) -> bool:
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

    # Deterministic for n < 2^128, sufficient for these 80-bit fixtures.
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if a >= n:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def next_odd_prime(start: int) -> int:
    n = start | 1
    while not is_probable_prime(n):
        n += 2
    return n


def ceil_sqrt(n: int) -> int:
    r = isqrt(n)
    return r if r * r == n else r + 1


def divisor_pairs_for_known_semiprime(p: int, q: int) -> list[tuple[int, int]]:
    n = p * q
    return [(1, n), (min(p, q), max(p, q))]


def midpoint_record(n: int, x: int, y: int) -> dict[str, int | bool]:
    assert x <= y
    assert x % 2 == 1 and y % 2 == 1
    a = (x + y) // 2
    b = (y - x) // 2
    return {
        "x": x,
        "y": y,
        "midpoint_a": a,
        "gap_b": b,
        "product_is_n": x * y == n,
        "fermat_identity": a * a == n + b * b,
    }


def build_fixture() -> dict[str, object]:
    cases = []
    for bits in (32, 48, 64, 80):
        half = bits // 2
        p = next_odd_prime((1 << half) - 2001)
        q = next_odd_prime((1 << half) - 1009)
        n = p * q
        pair_records = [
            midpoint_record(n, x, y)
            for x, y in divisor_pairs_for_known_semiprime(p, q)
        ]
        minimal = min(pair_records, key=lambda row: int(row["midpoint_a"]))
        cases.append(
            {
                "target_bits": bits,
                "n_bits": n.bit_length(),
                "p": p,
                "q": q,
                "N": n,
                "ceil_sqrt_N": ceil_sqrt(n),
                "divisor_pairs": pair_records,
                "minimal_midpoint_pair": {
                    "x": minimal["x"],
                    "y": minimal["y"],
                    "midpoint_a": minimal["midpoint_a"],
                    "gap_b": minimal["gap_b"],
                },
                "all_pair_identities_hold": all(
                    bool(row["product_is_n"]) and bool(row["fermat_identity"])
                    for row in pair_records
                ),
            }
        )

    return {
        "work_order": "P013-W01-minimal-pair-fermat-certificate",
        "scope": "known generated odd semiprimes only; no unknown-modulus factoring",
        "case_count": len(cases),
        "cases": cases,
    }


def main() -> None:
    payload = build_fixture()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    json.loads(OUT.read_text())
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
