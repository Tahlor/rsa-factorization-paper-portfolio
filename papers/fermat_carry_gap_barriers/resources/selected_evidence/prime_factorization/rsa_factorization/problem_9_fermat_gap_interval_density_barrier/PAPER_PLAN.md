# Paper Plan

## Target Shape

A formal barrier note for Fermat-style methods outside explicitly close-prime semiprime families.

## Core Claim

Supported artifact-level claim: P009-W01 checks the explicit natural-number
identity that, when `q = p + 2*g` and `A = (p + q) / 2`, `A*A = p*q + g*g`,
and verifies exact Fermat steps on deterministic 40-160 bit balanced semiprime
witnesses. P009-W02 additionally checks a Lean reduction showing the
first-success target follows from an explicit finite minimality assumption that
all Fermat square-gap representations occur at or after `A`. The target claim
is still not fully proved in Lean from the original odd-factor/RSA hypotheses.

## Baseline

Baseline: P002's fixed-predicate square-gap density barrier and direct Fermat
search from `ceil(sqrt(N))` to `A = (p + q) / 2`. The comparison should be made
with exact integer witnesses, not probabilistic prime-distribution assumptions.

## Figure/Table/Theorem Plan

- Theorem skeleton: finite natural-number statement relating odd factor gap,
  Fermat success point, and required scan length. P009-W01 supplies the checked
  explicit-gap identity and a skeleton for the first-success target; P009-W02
  supplies a checked reduction that exposes the missing factor-pair
  uniqueness/minimal-midpoint obligation.
- Witness table: deterministic 40-160 bit balanced semiprimes with gap,
  `ceil(sqrt(N))`, success `A`, and exact step count. P009-W01 supplies this
  table in `artifacts/fermat_step_gap_witnesses.json`.
- Barrier note: explain why close-prime Fermat variants only help when the
  gap, or equivalent interval side information, is already small.

## Reviewer Risks

- The result may be too tautological unless packaged as a reusable finite
  boundary around square-gap mechanisms.
- Avoid implying a distributional statement about random RSA prime gaps unless
  a later artifact proves or sources it.
- Avoid duplicating P002's fixed-residue predicate theorem; this problem is about
  Fermat step counts from the gap, not survivor density of `a mod M` filters.

## Closure Position

The W02 proof pass indicates the current first-success theorem is a
tautological reduction unless a separate factor-pair uniqueness/minimal-midpoint
lemma is added. Manager review on 2026-05-21T18:26:29Z closed this problem
around the W01 finite identity-and-witness section plus the W02 checked
reduction/blocker. No paper claim should present this as a standalone Fermat
barrier theorem.
