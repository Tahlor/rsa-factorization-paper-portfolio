# Working Paper

This draft is intentionally sparse. Claims below are tied to `CLAIMS.yaml` and
the W01 artifacts.

## Current Target

P070 is a proof-infrastructure target, not a new factoring mechanism. The first
artifact adds a standalone Lean formulation of public product-residue
multiplicity over unit residues, paired with a CPU replay of P056 product-only
rows.

## Checked Fixture Result

`PublicProductResidueMultiplicity.lean` defines a reusable predicate
`compatibleUnitPair` over explicit finite residue representatives and checks
the theorem `M15_residue4_public_product_non_singleton`. The theorem certifies
that public product residue `4` modulo composite modulus `15` has at least two
distinct compatible ordered unit residue pairs, `(1, 4)` and `(2, 2)`.

The companion replay `p056_product_only_replay.json` covers 12 P056
product-only fixture rows for `M = 15` and `M = 21`. Exact CPU enumeration
reports zero mismatches against `phi(M)`, P056 `count`, and P056
`product_only_count`.

This supports only the finite checked source-gate statement recorded in
P070-C01. It does not prove the general P022 `phi(M)` inverse-graph theorem in
Lean and does not imply public-product-only factor recovery.

## Conditional Projection-Bijection Result

`UnitProjectionBijection.lean` defines `UnitResidue`,
`CompatibleUnitPairs`, `HasUniqueCompatibleSecond`, and `firstProjection`.
Theorem `publicProductUnit_firstProjection_bijective_of_unique_second` checks
locally in Lean 4 with only `Std`.

The theorem states that, for natural `M` and public product residue `n`, if
`Nat.gcd n M = 1` and each unit first coordinate has a unique compatible unit
second coordinate, then first projection from public product-compatible
ordered unit pairs to unit residues is bijective. This formalizes the reusable
projection layer behind the P022 inverse-graph source gate.

This supports P070-C02 only as a conditional theorem. It does not prove that
`HasUniqueCompatibleSecond M n` follows from `Nat.gcd n M = 1`, and therefore
does not yet check an unconditional `phi(M)` cardinality theorem in Lean.

## Open Formalization Gap

The remaining publishability gap is not another finite replay row. It is the
stronger Lean theorem deriving `HasUniqueCompatibleSecond M n` directly from
the unit assumptions, or a manager decision to close P070 as a bounded checked
source-gate artifact.

## Manager Disposition

Manager review 2026-05-22T09:45:24Z chose the bounded closure. P070 should be
presented as a checked source-gate artifact with one finite non-singleton
theorem, one product-only replay table, and one conditional projection-bijection
theorem. It should not be presented as an unconditional `phi(M)` Lean
formalization or as public-product-only factor leakage.
