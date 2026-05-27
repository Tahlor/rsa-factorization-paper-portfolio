#!/usr/bin/env python3
"""Demonstrate the Fermat offset for close and distant factors."""

from math import isqrt


def fermat_offset(N: int, limit: int = 100000) -> tuple[int, int, int] | None:
    a = isqrt(N)
    if a * a < N:
        a += 1
    for t in range(limit + 1):
        b2 = (a + t) * (a + t) - N
        b = isqrt(b2)
        if b * b == b2:
            return t, (a + t) - b, (a + t) + b
    return None


def main() -> None:
    cases = [(101, 113), (101, 1009), (1009, 4001)]
    for p, q in cases:
        result = fermat_offset(p * q)
        print(f"p={p}, q={q}, gap={q-p}, result={result}")


if __name__ == "__main__":
    main()
