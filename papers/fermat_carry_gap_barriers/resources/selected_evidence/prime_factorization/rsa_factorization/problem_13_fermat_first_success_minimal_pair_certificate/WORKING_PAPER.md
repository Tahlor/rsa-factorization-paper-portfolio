# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Current Route

The working route is a formal appendix candidate for Fermat-style RSA barrier
notes. P009 established a checked explicit-gap identity and a checked reduction
from an explicit minimality assumption. Problem 13 isolates the missing finite
claim: first Fermat square success should be justified by the minimal-midpoint
factor pair of `N`, not by a hidden prime-gap or distributional assumption.

## P013-W01 Certificate

The first worker artifact checks a finite certificate in Lean.  Eligible odd
factor pairs with explicit midpoint/gap decomposition give Fermat square-gap
witnesses.  Conversely, a square-gap witness induces the expected factor pair
`(a - b, a + b)` when the finite side conditions
`SquareGapInducedOddPairSideConditions` hold.  Under the hypothesis that every
square-gap witness satisfies those side conditions, a minimal eligible
factor-pair midpoint implies the P009 `AllFermatSquareGapsAtOrAfter` assumption
and then the P009 first-success target.

This should be presented as a finite certificate with a named remaining
boundary: deriving the side conditions from only odd semiprime hypotheses is
not yet checked.  No practical RSA break, distributional prime-gap statement,
or asymptotic speed-up is claimed.

## Manager Review 2026-05-21T19:13:45Z

The next paper-useful refinement is not a broader semiprime heuristic. It is
the finite theorem that positive odd `N` plus a square-gap witness
`a * a = N + b * b` forces the side conditions already named in P013-W01:
`b <= a`, `0 < a - b`, and oddness of both `(a - b)` and `(a + b)`. P013-W02
is scoped to that closure and, if successful, should derive a strengthened
first-success theorem that removes the explicit `hside` hypothesis while
keeping the claim at a Fermat barrier certificate boundary.

## P013-W02 Positive-Odd Closure

P013-W02 checks that closure in Lean. The theorem
`square_gap_side_conditions_of_odd_positive_N` proves that `0 < N`,
`N % 2 = 1`, and `a * a = N + b * b` imply
`SquareGapInducedOddPairSideConditions a b`: in particular `b <= a`,
`0 < a - b`, and oddness of both `(a - b)` and `(a + b)`. The theorem
`first_success_from_minimal_odd_factor_pair_of_odd_positive_N` then derives the
P009-style first-success target from the minimal-midpoint odd factor-pair
certificate without a separate explicit side-condition hypothesis.

This is still a finite Fermat certificate. It does not generate factors for
unknown RSA moduli, claim a practical break, assert a prime-gap distribution,
or prove an asymptotic speed-up.

## Manager Review 2026-05-21T19:23:43Z

P013 closes as a completed formal appendix route. The checked theorem
`first_success_from_minimal_odd_factor_pair_of_odd_positive_N` is the
manuscript-facing result: positive odd `N` plus a minimal-midpoint odd
factor-pair certificate suffices for the P009-style Fermat first-success
target, because square-gap witnesses automatically induce the required odd
factor pair.

The paper claim remains finite and certificate-level. It does not factor an
unknown RSA modulus, generate factors, prove a distributional prime-gap law,
establish an asymptotic speed-up, use remote compute, or tune GNFS.
