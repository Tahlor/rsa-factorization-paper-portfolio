# Paper Plan

## Target Shape

A methods note distinguishing supplied-bit RSA Coppersmith examples from public-N algebraic rewrites, with direct baselines for each source model.

## Core Claim

Supported W01 claim: a deterministic audit schema separates explicitly supplied
prime-bit Coppersmith templates from public-N rewrites across 12 finite rows and
attaches a direct-enumeration baseline to each supplied-bit/nonpublic source
model. No factorization speedup or Coppersmith success theorem is part of this
claim.

## Baseline

P024-W01 template source audit, P020 source-independence normal form, P027
leakage taxonomy, and direct enumeration over each supplied unknown prime-bit
interval.

## Figure/Table/Theorem Plan

- Table 1: supplied top-bit, bottom-bit, mixed-bit, redundant-overlap, and
  public-rewrite rows with source fields, polynomial shape, root-bound bits,
  direct-enumeration count, expected class, observed class, and decision.
- Optional theorem/proof sketch: public-N rewrites have no independent
  supplied-bit source field and must be rejected before lattice work.

## Reviewer Risks

- Confusing externally supplied prime bits with information derivable from
  public `N`.
- Letting synthetic controls read as literature claims.
- Reporting lattice feasibility without first comparing to direct enumeration.

## Next Thread To Tug

None inside P043. The W01 table is sufficient for the bounded methods-note
claim, and manager review closed the route because the classes are
taxonomy-subsumed by P027 and no row justifies non-speculative lattice work. Do
not start lattice work from this artifact.
