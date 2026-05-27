# Paper Plan

## Target Shape

A short formal appendix for Fermat-style RSA barrier papers: first success is a closest-factor-pair certificate, not an empirical prime-gap heuristic.

## Core Claim

Checked P013-W01 claim: for finite `N`, a Fermat scan's first square success
follows from a divisor pair of `N` with minimal midpoint among eligible odd
factor pairs, provided every square-gap witness satisfies explicit finite side
conditions inducing `(a - b, a + b)`. For an RSA semiprime, this supports only a
barrier interpretation of Fermat first success; it is not a new factoring
algorithm.

Checked P013-W02 refinement: for finite positive odd `N`, any square-gap
witness `a * a = N + b * b` satisfies those side conditions. The strengthened
certificate therefore removes the explicit side-condition hypothesis from the
P013-W01 first-success theorem under positive odd `N`.

## Baseline

P009-W02 checked a reduction from an explicit `AllFermatSquareGapsAtOrAfter`
assumption. The missing baseline gap is the finite factor-pair/minimal-midpoint
lemma that justifies that assumption without prime-distribution heuristics.

## Figure/Table/Theorem Plan

- Theorem: square-gap witness `a*a = N + b*b` induces an odd factor pair
  `(a-b, a+b)` under explicit finite side conditions. Checked in P013-W01.
- Theorem: a minimal-midpoint factor pair yields no earlier Fermat square
  witness. Checked in P013-W01 under the explicit side-condition hypothesis.
- Theorem: positive odd `N` closes the square-gap side conditions and yields
  `first_success_from_minimal_odd_factor_pair_of_odd_positive_N`. Checked in
  P013-W02.
- Table: CPU-local enumerator over generated 32-80 bit toy odd semiprimes,
  listing known divisor pairs and confirming the finite midpoint identity.
  Generated in P013-W01.

## Reviewer Risks

- The theorem may be tautological if stated only as
  `AllFermatSquareGapsAtOrAfter`; W01 must expose the factor-pair condition
  directly.
- Lean arithmetic around subtraction, parity, and division by two may dominate
  the proof. If so, keep the checked lemmas and record the minimal blocker.
- No claim should suggest practical RSA breakage, random-prime gap laws, or an
  asymptotic lower bound.

## Next Thread To Tug

P013 is closed as a completed formal appendix route. Downstream manuscripts may
state the finite positive-odd theorem as the appendix result, cite the Lean
theorem names, and keep the claim boundary away from prime-distribution
assumptions, practical factor-generation claims, asymptotic speed-up claims,
remote compute, or GNFS tuning.
