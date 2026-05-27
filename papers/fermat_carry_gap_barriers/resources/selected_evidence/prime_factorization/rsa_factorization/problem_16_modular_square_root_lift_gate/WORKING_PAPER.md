# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Working Setup

For odd RSA-style semiprimes, Fermat's midpoint variables satisfy
`a = (p + q) / 2`, `g = |p - q| / 2`, and `a^2 = N + g^2`. The first P016
artifact will test the public modular predicate that `a^2 - N` is a square
modulo a named modulus `M`.

The intended comparison is the P002 fixed-predicate density baseline for
predicates of `a mod M`.

## P016-W01 Evidence

The first worker artifact is
`workstreams/P016-W01-lift-tree-density-enumerator/RESULT.md`, with compact
data in `lift_tree_density_results.json`. It generated two balanced odd
semiprime samples at each of 32, 48, and 64 bits, then exactly enumerated square
residues for nested modulus chains ending at `2^8`, `2^10`, `3^5`, `5^4`, and
`3^3 * 5^2`.

The run records 192 rows. The true midpoint residue was retained in every row,
all 30 final-level rows had ambiguity witnesses distinct from the true
midpoint residue, and no row met the 10x beyond-fixed-density
branch-collapse gate. This supports only a bounded finite ambiguity observation
for the generated grid, not a factor-recovery or RSA-break claim.

## Manager Decision 2026-05-21T22:44:03Z

The positive branch-collapse route is closed for the W01 generated grid. The
remaining paper route is to certify the finite ambiguity witnesses at the final
levels and state a theorem target bounded to the recorded generated semiprimes
and named moduli.

The intended W02 finite statement is: for every W01 final-level row, the true
Fermat midpoint residue is allowed modulo the final modulus and there exists a
second distinct allowed residue modulo the same modulus. This shows that the
tested public square-root lift gate does not identify the midpoint residue on
the recorded grid.

## P016-W02 Evidence

The second worker artifact is
`workstreams/P016-W02-final-row-ambiguity-certificate/RESULT.md`, with compact
data in `final_row_ambiguity_certificate.json`. It selected exactly the 30 W01
rows where `final_level` is true and independently recomputed square residues
modulo each recorded final `M`.

All 30 rows passed the recomputed Fermat identity check, all 30 true midpoint
residues were allowed, and all 30 recorded ambiguity witnesses were distinct
modulo `M` and allowed. This supports the finite non-uniqueness statement for
the recorded grid only: the tested public square-root compatibility predicate
does not identify the Fermat midpoint residue modulo the recorded final
moduli.

## Manager Closure 2026-05-21T22:51:25Z

The route is closed as a bounded fixed-density ambiguity barrier. W01 found no
positive branch-collapse row meeting the predeclared 10x beyond-density gate,
and W02 verified the final-row ambiguity certificate. A later Lean encoding of
the finite target may be useful presentation work, but it is not a required
solver continuation for P016 and is not opened here.
