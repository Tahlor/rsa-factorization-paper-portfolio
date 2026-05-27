# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## P019-W01 Evidence Summary

The first catalogue evaluates explicitly supplied values of `floor(2^T/p)`,
`floor(2^T/q)`, and `floor(2^U q/p)` on deterministic generated balanced
semiprime samples from 32 through 96 bits, three samples per bit size. Each row
is converted by exact integer inequalities to a factor interval and compared
against direct interval enumeration.

The checked JSON contains 1188 rows and records no tested row family where the
accounting proxy clears the problem's 10x improvement metric over direct
interval enumeration. This supports only a finite interval-equivalence barrier
claim for explicit side information.

## Manager Closure Note

The 2026-05-21T23:26:15Z manager review closes P019 as a finite
interval-equivalence barrier. The result is useful as a compact negative
catalogue: for the tested explicit reciprocal and quotient leakage families,
the available information is represented as direct factor intervals, and the
predeclared Coppersmith-style follow-up gate is never met.

This note does not prove a theorem for all semiprimes, does not show that
ordinary RSA moduli leak these values, and does not support a practical
factorization claim.
