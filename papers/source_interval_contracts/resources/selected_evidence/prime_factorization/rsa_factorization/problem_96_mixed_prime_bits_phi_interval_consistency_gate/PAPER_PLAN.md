# Paper Plan

## Target Shape

Short note potential: Audit mixed supplied prime-bit and supplied-phi intervals as direct source intersections. A non-specialist abstract can say the work tests whether stacking two explicit hints creates a new factoring mechanism or only narrows a finite p-interval by ordinary enumeration.

## Core Claim

Checked finite-row claim: for the 90 generated toy RSA-style semiprimes in W01
with explicitly supplied p-bit predicates and explicitly supplied closed
phi(N) intervals, the mixed source gives only the direct intersection of the
single-source candidate sets, and every singleton recovery carries an explicit
divisibility certificate.

W02 packaging claim: if a supplied p-bit predicate defines a finite candidate
set B(N) and a supplied phi interval defines a finite candidate set F(N)
through `s = N - phi + 1`, square discriminants, and direct `p*q=N` checks,
then the mixed gate returns exactly `B(N) ∩ F(N)`. This is a source accounting
statement, not a public-N factoring shortcut.

## Baseline

Single-source baselines are:

- supplied p-bit predicate enumeration, following the P071/P038/P043 supplied
  prime-bit interval audits;
- supplied phi interval to s=p+q/discriminant candidate accounting, following
  P054/P068;
- direct p-divisibility enumeration over the finite candidate set.

## Figure/Table/Theorem Plan

- W01 catalogue table: row id, N bit size, source labels, p-bit predicate type,
  phi radius, bit-only width, phi-only width, direct-intersection width,
  true-factor containment, accepted singleton certificates, and reason codes.
- W02 proof-note table: definitions of B(N), F(N), mixed set M(N), singleton
  divisibility certificate condition, and exclusions.
- Optional later Lean skeleton only if the Markdown proof note exposes a small
  theorem worth checking without broadening the problem.

## Reviewer Risks

- Avoid implying ordinary public-N leakage; both source classes are explicitly
  supplied side information.
- Avoid treating candidate-count reduction as a factoring improvement unless
  the row has a checked singleton divisibility certificate.
- Keep toy-row generation deterministic and compact enough to rerun locally.

## Next Thread To Tug

With the source-set proof note and consistency checklist complete, decide
whether to close as an appendix/footnote barrier or create a separate Lean
formalization work order for the exact set-equality statement.
