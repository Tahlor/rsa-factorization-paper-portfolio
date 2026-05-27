# Paper Plan

## Target Shape

Publishable as a short precondition appendix for modular-square-root factoring barriers.

## Core Claim

Supported by W01 within the finite generated table: for public
modular-square-root predicate rows on toy RSA-style semiprimes, coprime CRT
branch ambiguity is separated from nonunit moduli where `gcd(N, M) > 1` is
already a direct gcd/divisibility baseline.

## Baseline

P075 is the coprime CRT square-root branch-product baseline. P076 is the
nonunit direct-gcd precondition baseline for product residues. P016 supplies
the modular-square-root lift context.

## Figure/Table/Theorem Plan

- W01 replay table: complete, 44 rows split between 24 coprime CRT
  square-root branch ambiguity rows and 20 nonunit direct-gcd baseline rows.
- Lean theorem: complete, compact gcd common-divisor lemmas for the nonunit
  precondition in `SqrtNonunitCrtPreconditionGate.lean`.

## Reviewer Risks

- The note is only useful if W01 is predicate-specific; simply restating P076
  would be a duplicate.
- Nonunit rows must not be described as public square-root leakage, because the
  direct public baseline is `gcd(N, M)`.
- No RSA-break, hidden-leakage, root-recovery, Coppersmith/lattice/GNFS, or
  asymptotic claim is in scope.

## Next Thread To Tug

None for P086. The finite table and compact gcd/precondition lemma are
complete; downstream square-root predicate problems may cite this appendix, but
new work should live in the downstream problem folder.
