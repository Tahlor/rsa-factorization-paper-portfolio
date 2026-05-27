# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Work-in-Progress Scope

The intended first theorem is finite and arithmetic: for an odd semiprime
`N = p*q`, Fermat search from `ceil(sqrt(N))` reaches the factorization at
`A = (p + q) / 2`, so the exact scan length is `A - ceil(sqrt(N))`.

P009-W01 provides two checked artifact-level pieces:

- A standalone Lean certificate proves that for natural numbers with
  `q = p + 2*g` and `A = (p + q) / 2`, `A*A = p*q + g*g`.
- A deterministic Python table verifies five balanced odd semiprimes from 40 to
  160 bits. The exact first square in each Fermat scan from `ceil_sqrt(N)` is
  at `A`, with step counts 7, 15, 31, 63, and 127.

The full Lean first-success theorem from `ceil_sqrt(N)` remains work in
progress. Current claims must not state a distributional prime-gap law, a
practical RSA break, or an asymptotic speed-up.

P009-W02 provides one additional checked artifact-level piece:

- A standalone Lean reduction proves that the first-success target follows if
  one assumes `AllFermatSquareGapsAtOrAfter N A`, an explicit finite statement
  that every Fermat square-gap representation of `N` has midpoint at least
  `A`.

## Blocked Formalization

The intended stronger theorem is not currently supported: under only odd
factors `p <= q`, `N = p*q`, `A = (p + q) / 2`, and an
`IsCeilSqrtWitness s N`, prove that no `a` with `s <= a < A` gives a Fermat
square gap. P009-W02 shows this needs a substantive factor-pair
uniqueness/minimal-midpoint lemma. Without that lemma, the first-success claim
is merely a restatement of the needed minimality condition.

## Final Manager Position

Problem_9 is closed as of 2026-05-21T18:26:29Z. The usable draft material is the
finite explicit-gap identity, deterministic witness table, and checked
minimality-assumption reduction. The stronger Fermat first-success theorem
should not be stated as proved, and no practical RSA break, asymptotic speed-up,
or random-prime distribution law is claimed.
