# Paper Plan

## Target Shape

A Lean-backed source gate showing public product residues preserve inverse-pair ambiguity unless an external residue source is declared.

## Core Claim

Supported finite fixture: Lean theorem
`M15_residue4_public_product_non_singleton` certifies a non-singleton ordered
unit-pair set for public product residue `4` modulo composite modulus `15`, and
the W01 replay verifies 12 P056 product-only rows for `M = 15` and `M = 21`
with zero `phi(M)`, `count`, or `product_only_count` mismatches.

Supported conditional theorem: Lean theorem
`publicProductUnit_firstProjection_bijective_of_unique_second` proves that
first projection from public product-compatible ordered unit pairs to unit
residues is bijective when the public product residue is a unit modulo `M` and
the explicit `HasUniqueCompatibleSecond M n` unique-partner source gate is
available. An unconditional `phi(M)` theorem remains a target, not a supported
P070 claim.

## Baseline

P022 is the proof-note baseline: compatible unit pairs form the inverse graph
over `U(M)` and have size `phi(M)`. P056 is the fixture baseline: product-only
rows over moduli `7, 9, 15, 21, 25, 35, 65, 255` matched `phi(M)` with zero
mismatches, while singleton/high-shrinkage behavior appeared only after an
explicit supplied source field.

## Figure/Table/Theorem Plan

- Theorem: `M15_residue4_public_product_non_singleton` in
  `PublicProductResidueMultiplicity.lean`, using a reusable predicate for
  public product-compatible ordered unit residue pairs.
- Theorem: `publicProductUnit_firstProjection_bijective_of_unique_second` in
  `UnitProjectionBijection.lean`, proving the projection-bijection layer under
  an explicit unique compatible second-coordinate assumption.
- Table: `p056_product_only_replay.json` covers 12 P056 product-only rows and
  shows `observed_count = phi(M)` with zero mismatch against P056 recorded
  counts.
- Boundary note: distinguish public product compatibility from explicitly
  supplied `sum mod M`, signed `gap mod M`, or `p mod M` source fields.

## Reviewer Risks

- The W02 projection-bijection theorem is general but conditional; reviewer
  pressure may require the stronger modular inverse theorem deriving
  `HasUniqueCompatibleSecond M n` directly from unit assumptions before
  treating the result as a full Lean proof of the P022 `phi(M)` statement.
- The replay table is finite fixture evidence and must not be described as a
  new source of product-only factor leakage.
- Claims must not imply public-product-only leakage, practical factor recovery,
  or Coppersmith/lattice/GNFS progress.

## Disposition

Manager review 2026-05-22T09:45:24Z closed P070 as a bounded paper note. The
checked W01 fixture plus W02 conditional projection-bijection theorem is enough
for the source-boundary contribution. The stronger theorem deriving
`HasUniqueCompatibleSecond M n` from gcd/unit assumptions remains a possible
future library formalization, but it is not an active P070 work order.
