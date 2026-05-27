# Paper Plan

## Target Shape

A concise Lean-backed source gate for modular square-root lift proposals, showing final-row compatibility is not a factor singleton.

## Core Claim

Finite source-gate claim: for named P016-W02 final rows, the public predicate
`r^2 - N is a square modulo M` has at least two distinct residue witnesses, so
final-row square-root compatibility does not identify a unique midpoint residue
on the recorded toy RSA-style grid.

## Baseline

P016-W01 lift-tree density enumeration and P016-W02 final-row ambiguity
certificate. P002/P007 remain background barriers: fixed public predicates have
period-density pruning behavior, and public low-bit rewrites alone do not create
an independent odd-modulus gap source.

## Figure/Table/Theorem Plan

- Table: six generated sample labels by bit size/sample id and the five final
  modulus families (`256`, `1024`, `243`, `625`, `675`).
- Theorem target: a compact Lean predicate `PublicPredicate N M r` and finite
  non-singleton witness examples, starting with the smallest P016-W02 row.
- Appendix artifact: CPU replay summary showing 30 rows, all verification flags
  true, and zero fixture mismatches.

## Reviewer Risks

- If the Lean theorem merely restates every JSON field without a reusable
  public-predicate shape, the route should close as formalization polish rather
  than a publishable step.
- The Lean core should not depend on factor-derived `p` and `q`; midpoint
  semantics can be cited as inherited P016 certificate context, while the
  public-predicate theorem uses `N`, `M`, and explicit residue witnesses.
- The result is finite. It must not be framed as an asymptotic or practical RSA
  factoring barrier.

## Next Thread To Tug

W01 checked the smallest-row Lean non-singleton theorem and compactly generated
checked theorem-shaped examples for all 30 rows. The next manager decision is
complete: close the narrow formal gate as a finite checked artifact. Any future
paper polish should only package the checked theorem shape, replay table, and
P016 context; it should not become a new active solver route.
