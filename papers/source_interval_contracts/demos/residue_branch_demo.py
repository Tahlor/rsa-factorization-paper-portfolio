#!/usr/bin/env python3
"""Enumerate square-root branches modulo a composite."""


def roots_of_one(modulus: int) -> list[int]:
    return [x for x in range(modulus) if (x * x - 1) % modulus == 0]


def main() -> None:
    for modulus in (3, 5, 15):
        roots = roots_of_one(modulus)
        print(f"roots of 1 modulo {modulus}: {roots}")
    print("The product modulus has multiple compatible branches; a branch table is not a factor by itself.")


if __name__ == "__main__":
    main()
