# Paper Plan

## Target Shape

A reusable Lean appendix theorem for finite square-congruence dependency certificates, covering variable-length supplied masks.

## Core Claim

Checked W01 claim: a Lean-checkable finite-list supplied dependency certificate
derives an aggregate square congruence from supplied relation rows and a
dependency-square witness, then hands off to P011-style plus/minus gcd branches
when the gcd bounds are supplied.

## Baseline

P023 W01 proves the two-relation dependency endpoint. P036 W01/W02 motivates
finite dependency rows from rank-threshold relation matrices. P011 W01 supplies
the square-congruence-to-nontrivial-factor gcd endpoint.

## Figure/Table/Theorem Plan

- Theorem: W01 checks a finite-list fold invariant from supplied relation rows
  to an aggregate square congruence, including empty-list and cons/fold lemmas.
- Example: W01 checks a compact three-row modulo-15 fixture. A larger P036/P014
  replay remains optional future packaging, not part of the W01 verified claim.
- Table: claim boundary separating supplied certificate verification from
  relation generation or dependency discovery.

## Reviewer Risks

- A theorem that only restates P023 two-row composition would not justify this
  problem; W01 must expose a reusable finite-list target or record closure.
- The Lean statement must stay generator-independent and RSA certificate
  specific, not generic list proof-engineering without square-congruence/gcd
  semantics.
- Any dependency-mask semantics must be explicit and supplied; no discovery or
  performance claim is allowed.

## Closure

Manager review 2026-05-22T08:10:14Z closed P61 with W01 as enough for the
finite-list appendix claim. Richer supplied mask encoding or larger fixture
replay is future packaging unless a distinct RSA certificate obligation is
opened by a later problem.
