# Dead-End Ledger

Record failed pivots, negative results, blockers, and whether each item is a
useful paper result or only an execution obstacle.

## P007-W01 m=3 Singleton Boundary

The first source-gate harness found two singleton rows in the checked sample:
the 64-bit sample at index 0, modulus `m = 3`, and `k = 8,16`, where
`N mod 3 = 1` and the compatible gap set is `{0}`. This is useful boundary
evidence, not an execution blocker: it prevents the paper from claiming that
every listed odd modulus is non-unique on every sampled public-product row.

## P007-W02 Low-Bit Reachability Lean Blocker

The P007-W02 proof pass could not machine-check the general theorem that
`p0 + 2^k*x` reaches every residue modulo every positive odd `m`. The precise
missing ingredient is a Nat modular arithmetic theorem: if `m > 0` and
`Nat.Coprime a m`, then for every target residue `t` there is an `x` with
`(a*x) % m = t % m`. This is an execution/proof-library blocker, not a
counterexample to the mathematical statement and not a factoring result.

## P007-W03 Low-Bit Reachability Blocker Resolved

The P007-W03 proof pass resolves the W02 Lean blocker in the local Lean 4.29.1
environment by proving `coprime_mul_mod_surjective` from an integer Bezout
lemma, proving `Nat.Coprime (2^k) m` from `m % 2 = 1`, and closing
`low_bits_impose_no_fixed_odd_residue`. This ledger item is no longer an active
blocker, but it remains useful provenance for why the paper should distinguish
the general low-bit reachability theorem from public-product non-uniqueness.

## P007 Route Closed After Bounded Barrier Note

The 2026-05-21T18:33:11Z manager review closed problem_7. P007-W01 through
P007-W05 complete the bounded barrier route: the general low-bit source-gate
theorem is Lean-checked for positive odd moduli, public-product compatibility
and row-certificate helpers are Lean-checked, and the finite W01 ambiguity
table is in the working draft with the two singleton boundary rows explicit.
No distinct RSA-specific successor mechanism is recorded without widening to a
universal public-product non-uniqueness theorem or inventing a new independent
odd-gap source.
