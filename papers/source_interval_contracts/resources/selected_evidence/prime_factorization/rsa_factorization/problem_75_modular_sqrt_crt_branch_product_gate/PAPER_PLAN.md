# Paper Plan

## Target Shape

Publishable as a narrow RSA semiprime factorization-barrier note if the first artifact turns the sourced ambiguity or certificate boundary into reproducible CPU evidence or a Lean-checkable statement.

## Core Claim

Checked finite claim: for a named pair of coprime public moduli from the same
generated RSA-style semiprime, CRT composition preserves public
modular-square-root predicate nonuniqueness and yields multiple distinct
branches modulo the product.

Checked W02 claim: the same product-predicate behavior follows from a
Lean-checked integer-congruence CRT lemma for coprime public moduli, making
W01 a finite instantiation rather than an isolated constant check.

## Baseline

P016 supplies finite ambiguity certificates for individual final moduli. P062
supplies Lean-checked public-predicate nonuniqueness for those single-modulus
rows. P075 must add only the CRT composition/product-modulus gate.

## Figure/Table/Theorem Plan

- Table: selected row pair, individual moduli, product modulus, source theorem
  names, true/witness residues, and composed CRT residues.
- Theorem target W01: finite Lean theorem for `N = 3803090353`, product
  modulus `62208`, and at least two distinct CRT-composed satisfying residues;
  W01 also records all four branch-product residues.
- Theorem W02: general Lean CRT product-predicate lemma for coprime moduli in
  integer congruence form, plus the finite W01 instantiation.
- Replay artifact: CPU script or report with zero mismatches against P016/P062
  source rows and CRT constants.

## Reviewer Risks

- The result is finite and row-specific; it must not be phrased as a general
  factorization method or a practical RSA break.
- If the Lean proof relies only on native evaluation of constants, the paper
  note should present it as a checked finite gate, not as an abstract CRT
  theorem.
- W02's reusable theorem is a congruence-witness theorem. It assumes the
  product square witness has square residue matching the component square
  witnesses; it does not separately prove existence of arbitrary CRT
  representatives.
- If CRT composition requires assumptions not present in the public predicate,
  that is a blocker and possibly the useful negative result.

## Next Thread To Tug

Closed 2026-05-22T11:17:39Z as a finite-plus-lemma barrier note. No further
P075-local thread is open; downstream modular-square-root or public-predicate
tracks may cite the CRT composition boundary if they need it.
