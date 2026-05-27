# Paper Plan

## Target Shape

A compact formal boundary for public-multiplier relation claims, clarifying when a kN congruence actually certifies a factor of N.

## Core Claim

A supplied square congruence modulo a public multiple `k*N` can be treated as a
valid square congruence modulo `N` before applying P011-style gcd certificate
endpoints, provided the transfer and branch side conditions are stated
explicitly. W01 established this in Lean for the direct `Nat` `%` formulation:
the transfer premise is a supplied congruence modulo `k*N`, and the selected gcd
branch still requires explicit nontriviality bounds.

## Baseline

P011's single aggregate square-congruence gcd kernel verifies only a supplied
congruence modulo `N`. P017's public near-square multiplier benchmark supplies
the negative search baseline: this problem must not assert that public
multipliers improve relation generation.

## Figure/Table/Theorem Plan

- Theorem: `kN`-to-`N` square-congruence transfer plus minus/plus gcd endpoints
  checked in W01.
- Fixture table: accepted nontrivial-gcd case, accepted trivial-gcd case, and
  rejected invalid transfer/side-condition case checked in W01.
- Boundary note: transfer verification is separate from public multiplier
  discovery.
- W02 packaging target: a short appendix-style note that states theorem names,
  exact premises, fixture dispositions, commands, and manifest digests without
  adding a multiplier-search or RSA-break claim.

## Reviewer Risks

- The result may collapse to an immediate P011 call if no multiplier-specific
  transfer premise is used; in that case close the route rather than widening.
- A proof that requires factoring `k` or `N`, hidden leakage, or public
  multiplier search violates the problem boundary.
- CPU fixtures are only sanity prechecks and must not be presented as proof of
  the Lean theorem.

## Closure

W02 completed the paper package. No further paper work is open inside P028
unless a concrete theorem-statement or packaging defect is found. The route is
closed rather than widened into public multiplier search or relation generation.
