# Working Paper

This draft states only claims tied to `CLAIMS.yaml`.

## Checked Theorem

W01 proves a narrow Fermat barrier statement. Let `N = p*q`, `q = p + 2*g`,
`A = (p+q)/2`, and let `s` be a ceil-square-root witness for `N`. The checked
Lean theorem `offset_lower_bound_from_half_gap` proves that if `m <= A`,
`A <= B`, and `2*B*m <= g*g`, then `m <= A-s`. The checked corollary
`offset_lower_bound_from_upper_factor_bound` derives `A <= B` from explicit
factor inequalities `p <= q <= B`.

The proof uses the explicit-gap identity `A^2 = N + g^2`, shows
`N <= (A-m)^2`, then applies the ceil-square-root witness minimality to obtain
`s <= A-m`.

## Fixture Table

The W01 fixture JSON records two generated odd semiprime rows at each total bit
size 32, 48, 64, and 80. Each row verifies the explicit gap identity, ceil
square-root witness, `2*B*m <= g*g`, `m <= A-s`, exact first success at `A`,
and no earlier square gap in the generated scan range.

## Boundary

This is not a claim that balanced RSA moduli are easy to factor. It is a finite
lower-bound certificate under explicit balance and half-gap hypotheses. The
fixture table is illustrative and does not support average-case RSA,
prime-gap-distribution, Coppersmith/lattice, GNFS-tuning, or practical-break
claims.

## Manager Closure

P025 is closed as of 2026-05-22T03:52:58Z. The paper-ready material is the W01
checked theorem pair plus the eight-row deterministic fixture table. Any future
use should present the result as a conditional Fermat-offset lower-bound
barrier, not as a factoring method.
