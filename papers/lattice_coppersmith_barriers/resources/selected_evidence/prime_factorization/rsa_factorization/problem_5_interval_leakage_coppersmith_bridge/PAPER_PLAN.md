# Paper Plan

## Target Shape

A bounded cryptanalysis note on when midpoint or gap interval leakage becomes enough for Coppersmith-assisted semiprime factoring.

## Core Claim

First evidence supports the barrier branch. For the P005-W01 deterministic
catalogue over explicit midpoint and gap interval leakage, no named
Coppersmith-style proxy clears the problem metric of feasibility plus at least
10x improvement over direct Fermat interval enumeration.

Manager closure 2026-05-21T18:02:04Z: the active route is closed as a bounded
negative-result/barrier track. The paper contribution, if reused, is the
finite comparison table and claim-boundary discussion, not a new Coppersmith
factorization method.

## Baseline

Direct Fermat enumeration over the leaked interval is the primary baseline.
The secondary baselines are the completed fixed-predicate square-gap barrier
and the closed Coppersmith shift-synthesis source gate: public `N` alone or
fixed residue predicates do not supply the missing interval source.

## Figure/Table/Theorem Plan

- Table: use P005-W01 to report, for 32, 48, 64, 80, and 96 bit balanced semiprimes, report leakage
  model, interval half-width, direct Fermat candidate count, runtime, recovered
  factors, proxy lattice dimension, and determinant-bound pass/fail.
- Figure: threshold curve comparing interval width against Fermat work and the
  proxy small-root feasibility score.
- Optional theorem/proof note: if all successful regimes are Fermat-dominated,
  state the finite comparison barrier for the tested leakage model.

## Reviewer Risks

- The route must not be sold as ordinary RSA factoring; it requires an external
  interval source.
- Proxy lattice accounting is not a Coppersmith proof. Any positive signal
  needs a follow-up synthesis order before promotion.
- If the leaked interval is too narrow, the contribution is a barrier against
  overclaiming rather than a new factorization route.

## Next Thread To Tug

Do not hand P005-W01 to Coppersmith shift synthesis, and do not spend another
worker turn on the same midpoint/gap proxy catalogue. Future work must enter
as a new researcher candidate with a materially different explicit leakage
source and a predeclared comparison against direct Fermat enumeration.
