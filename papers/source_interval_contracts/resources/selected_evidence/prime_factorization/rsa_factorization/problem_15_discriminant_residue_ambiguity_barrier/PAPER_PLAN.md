# Paper Plan

## Target Shape

A barrier catalogue for discriminant residue leakage in RSA semiprime recovery, with exact ambiguity witnesses and a small Lean theorem for exact D recovery.

## Core Claim

P015-W01 supports a bounded empirical claim: on 15 deterministic generated
balanced semiprime samples, exact `D=(p+q)^2-4N=(p-q)^2` recovery succeeded in
all exact-discriminant baseline rows, while residue classes and high/low bit
windows of `D` were represented as candidate exact-discriminant searches with
recorded candidate counts, capped testing counts, direct-interval reductions,
and ambiguity flags. This remains a side-information catalogue, not an
ordinary-RSA attack claim.

P015-W02 strengthens that claim with an independently checked finite
certificate: the verifier recomputes all exact-D baseline recoveries, all
non-baseline candidate counts and direct-interval reductions, 15 selected
fixed-sample ambiguity witnesses, and all 10 W01-recorded cross-sample
collision examples. The theorem target is bounded to fixed-`N` exact-D recovery
and finite P015-W01 catalogue ambiguity.

P015-W03 adds a standalone Lean certificate for the exact-D recovery
arithmetic. Under explicit fixed-`N` hypotheses for `D`, `g`, `s`, order,
parity, and recovered halves, Lean checks that `4 * N = (s + g) * (s - g)` and
that the recovered `p` and `q` multiply to `N`. This formalizes the exact-D
side of the paper claim but does not formalize the finite ambiguity catalogue
in Lean.

## Baseline

- P002 fixed-predicate square-gap results: fixed residue predicates give
  period-density pruning with bounded endpoint effects, not a factoring
  shortcut.
- P010 symmetric leakage results: truncated `p+q`, `phi(N)`, and `|p-q|`
  leakage reduce to exact-leak candidate enumeration for fixed `N`, with no
  Coppersmith follow-up justified by its rows.
- Direct exact-discriminant baseline for this problem: enumerate exact
  candidate `D` values consistent with the tested residue or bit-window side
  information, test whether `D` is a square, then recover `s=sqrt(D+4N)` and
  factors by parity/divisibility checks.

## Figure/Table/Theorem Plan

- Table: generated semiprime bit size, sample id, exact `D` bit length, leakage
  model, leakage parameters, candidate-space size or cap lower bound,
  candidates tested, recovered-factor status, runtime, and ambiguity witness
  count.
- Figure: candidate-space reduction versus known residue modulus or known bit
  count, normalized against direct interval enumeration.
- Theorem: checked exact-discriminant recovery for fixed `N` from explicit
  certificate-side hypotheses (`P015.exact_d_recovers_product`).

## Reviewer Risks

- Risk: discriminant residue leakage collapses to P002 fixed-period density
  with no new RSA-specific content. Mitigation: require candidate-discriminant
  counts and explicit comparison to direct exact-discriminant enumeration.
- Risk: high/low-bit `D` leakage is only a reparameterization of P010
  `|p-q|` leakage. Mitigation: keep rows in the `D` variable and record whether
  the square-root relation changes candidate cost or ambiguity semantics.
- Risk: finite small-sample speedups are mistaken for practical RSA breakage.
  Mitigation: claims remain side-information-specific and CPU-local.

## Next Thread To Tug

P015-W03 completed the final narrow Lean formalization for exact-D recovery
arithmetic. Manager review on 2026-05-21T23:13:30Z closed the route; there is
no next technical work order inside Problem 15.

Do not open a Coppersmith accounting order from the current rows alone; the
recorded reductions are direct candidate-space restrictions rather than a
separate small-root profile.
