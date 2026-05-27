# Paper Plan

## Target Shape

Short barrier note on modular source independence for RSA semiprime gap leakage, with machine-checkable ambiguity certificates.

## Core Claim

For the named leakage model consisting of public `N` and low bits
`p mod 2^k`, P007 now separates two source gates. First, low bits alone impose
no fixed residue modulo any positive odd `m`, by the W03 Lean-checked theorem.
Second, public-product gap non-uniqueness is supported only by the W01 finite
certificates: 38 of 40 checked rows are non-unique, while the two
`m = 3`, `N mod 3 = 1` rows are singleton boundaries.

## Baseline

P001-W06 records the algebraic ambiguity set
`{b-a mod m : a*b == N mod m}` and verifies four modulus-257 rows from the
P001-W05 public-`N` plus `p mod 2^16` model, each with 129 compatible gap
residues. P001-W07 records that no-leak Fermat/product rewrites do not create
independent small-root information by themselves.

## Figure/Table/Theorem Plan

- Table: deterministic balanced semiprime samples, `k`, odd modulus `m`,
  compatible gap-residue count, whether the true gap is included, and whether
  it is unique.
- Witness row: two compatible residue-pair witnesses with distinct gap
  residues for each non-unique sample.
- Lean theorem: checked source-gate lemma stating that low bits impose no odd
  modulus restriction for positive odd `m`, plus a certificate lemma that two
  compatible product residues with distinct gaps refute uniqueness.
- Boundary theorem/note: singleton public-product cases, including the checked
  `m = 3`, `N mod 3 = 1` rows, must be stated separately from sampled
  non-uniqueness claims.

## Reviewer Risks

- Do not overstate sampled non-uniqueness as an RSA-wide impossibility
  statement.
- Separate source-gate ambiguity from any Coppersmith or Fermat recovery claim.
- If a sampled row becomes unique, record it as a counterexample to the
  proposed broad barrier and identify the exact source assumption it uses.
- P007-W01 found exactly such a finite boundary at `m = 3`, so future paper
  wording must not claim all-input non-uniqueness over odd moduli.

## Next Thread To Tug

`P007-W02-lean-source-gate-proof-pass` checked the public-product compatibility
lemma and the certificate/boundary helpers. `P007-W03-coprime-mul-surjectivity-lean`
then checked the missing Nat modular-surjectivity lemma for multiplication by
a coprime residue and closed the general positive odd-`m` low-bit
reachability theorem.

`P007-W04-claim-composition-note` completed the first bounded composition:
state the low-bit reachability theorem as a general source-gate result, while
keeping public-product non-uniqueness limited to the P007-W01 finite JSON
certificates and separating the `m = 3`, `N mod 3 = 1` singleton boundary rows.

`P007-W05-w01-paper-table` has added the W01 sample table directly to the
working draft. The table is compact enough for a short note, includes the
compatible gap-residue count range by modulus, identifies the two singleton
rows explicitly, and preserves that public-product non-uniqueness is finite
and row-scoped.

The route is closed after P007-W05. The current paper state is a bounded short
barrier note with a Lean-checked low-bit source-gate theorem, Lean-checked
public-product certificate helpers, and finite W01 public-product ambiguity
tables. If ambiguity collapses only under a future new independent
odd-modulus source, hand that exact source to the Coppersmith slot; otherwise
keep this as a replacement-ready negative track.
