# Paper Plan

## Target Shape

A source-labelled CRT composition table showing when accumulated explicit residue hints remain direct enumeration and when singleton rows depend on supplied p residues.

## Core Claim

W01 supports a bounded finite claim: for the checked grid of explicitly
supplied residue sources over coprime component moduli, CRT composition of
component candidate sets agrees with direct enumeration modulo the product
modulus, and every singleton or high-shrinkage row is attributable to the named
supplied sources rather than public product compatibility.

## Baseline

- P022 unit inverse-graph baseline: public product-compatible ordered unit
  pairs modulo `M` have count `phi(M)` when `gcd(N, M) = 1`.
- P012 explicit-source baseline: supplied `sum_mod_m`, signed `gap_mod_m`, and
  `p_mod_m` filters are direct residue/enumeration constraints.
- P056 single-modulus baseline: product-only rows match `phi(M)`, while
  singleton/high-shrinkage rows are explained by explicitly supplied source
  filters.

## Figure/Table/Theorem Plan

- Table 1: finite rows over balanced RSA-style samples, coprime component
  moduli, source assignment, product modulus, direct count, CRT-composed count,
  singleton flag, source labels, and mismatch flag.
- Appendix artifact: deterministic checker/report with row schema and source
  digests.
- Theorem 1: finite-set CRT source-composition lemma for ordered unit-pair
  candidates over pairwise-coprime component moduli and explicit predicates.
- Appendix verifier: W02 audit of W01 JSON rows against Theorem 1 hypotheses,
  source-label boundaries, and product-only `phi(M)` baseline.

## Reviewer Risks

- This can collapse into P056 repeated per modulus. W01 must compare CRT
  composition against direct enumeration modulo the product modulus.
- Any row shrinkage without explicit supplied source labels is out of scope.
- No public-N-only leakage, Coppersmith handoff, lattice success, or practical
  RSA break is supported.

## Next Thread To Tug

Closed by manager review 2026-05-22T09:21:16Z as a completed bounded barrier
note. The route now has the finite benchmark, claim ledger entries,
proof-semantics note, and JSON verifier. Any future Lean translation would be a
separate paper-packaging decision, not a successor solver order for P066.
