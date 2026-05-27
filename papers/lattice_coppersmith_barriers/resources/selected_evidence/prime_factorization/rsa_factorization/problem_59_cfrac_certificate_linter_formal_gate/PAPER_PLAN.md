# Paper Plan

## Target Shape

Short reproducibility appendix on finite square-congruence certificate hygiene for toy RSA semiprime relation experiments.

## Core Claim

Finite supplied square-congruence certificates need a fail-closed linter before
their gcd factors are promoted as RSA-style factor-recovery evidence. The
planned claim is limited to a compact P014/P011 fixture gate, not relation
generation or speedup.

## Baseline

Baseline is the P014-W03 rejection of four malformed compact CFRAC recovery
records, the P014-W04 corrected no-denominator replay with 19772 nontrivial toy
certificates and zero drift mismatches, and the P011-W02 supplied-certificate
format precheck.

## Figure/Table/Theorem Plan

- Table: finite accept/reject fixture rows with source row id, expected result,
  and stable reason code.
- Table: linter replay summary showing accepted corrected rows, rejected
  malformed compact rows, rejected corrected-but-trivial rows, and zero
  reason-code mismatches.
- Theorem skeleton: accepted certificate predicate implies matching
  square-congruence residue equality and strict nontrivial gcd bounds for the
  supplied finite certificate fields.

## Reviewer Risks

- Overclaim risk: the linter only validates supplied dependency certificates; it
  does not certify how dependencies were found.
- Formalization risk: W02 covers the accepted predicate and representative
  rejects, while missing-field and bad-branch rejects remain schema-boundary rows
  outside the compact typed Lean predicate.
- Scope risk: large P014 outputs must be sampled compactly so the artifact
  remains reviewable and reusable.

## Next Thread To Tug

P059-W01 has produced the first compact accept/reject fixture and linter replay:
16 finite rows, stable reason codes, and zero expected-vs-observed mismatches.
P059-W02 has now produced a standalone checked Lean predicate skeleton over the
stabilized fields and reason-code boundary. The checked examples cover all six
W01 accepted Lean-ready rows and representative rejected rows for
square-congruence mismatch, strict-bounds failure, and declared-gcd mismatch.

Manager review 2026-05-22T08:12:11Z closed P059 as sufficient for a compact
reproducibility appendix. Further work should happen only as a new problem with
a distinct RSA-factorization claim; do not expand this closed route into
relation generation, CFRAC performance claims, or paper-only polishing.
