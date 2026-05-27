#!/usr/bin/env python3
"""Toy relation-dependency endpoint demo."""

from math import gcd


def endpoint(N: int, X: int, Y: int) -> tuple[int, int, list[int]]:
    minus = gcd(N, X - Y)
    plus = gcd(N, X + Y)
    return minus, plus, [d for d in (minus, plus) if 1 < d < N]


def main() -> None:
    N = 15
    # X^2 == Y^2 mod 15 with X=7, Y=2 gives gcd branches 5 and 3.
    X, Y = 7, 2
    print(f"square congruence: {(X * X - Y * Y) % N == 0}")
    print(f"endpoint gcds: {endpoint(N, X, Y)}")
    print("missing endpoint payload: relation count alone has no gcd to check")


if __name__ == "__main__":
    main()
