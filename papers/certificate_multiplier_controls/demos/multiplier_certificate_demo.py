#!/usr/bin/env python3
"""Small model of the multiplier certificate boundary.

This is pedagogical only.  It shows why a congruence modulo k*N is enough to
obtain one modulo N, and why a nontrivial gcd branch is still required.
"""

from math import gcd


def square_congruent(modulus: int, x: int, y: int) -> bool:
    return (x * x - y * y) % modulus == 0


def check_case(name: str, N: int, k: int, x: int, y: int) -> None:
    modulo_kN = square_congruent(k * N, x, y)
    modulo_N = square_congruent(N, x, y)
    minus = gcd(N, x - y)
    plus = gcd(N, x + y)
    nontrivial = [d for d in (minus, plus) if 1 < d < N]
    print(f"{name}: modulo kN={modulo_kN}, modulo N={modulo_N}, gcds={(minus, plus)}, factors={nontrivial}")


def main() -> None:
    check_case("valid supplied transfer", N=15, k=2, x=7, y=13)
    check_case("trivial gcd branches", N=15, k=2, x=1, y=29)
    check_case("not a kN certificate", N=15, k=2, x=1, y=16)


if __name__ == "__main__":
    main()
