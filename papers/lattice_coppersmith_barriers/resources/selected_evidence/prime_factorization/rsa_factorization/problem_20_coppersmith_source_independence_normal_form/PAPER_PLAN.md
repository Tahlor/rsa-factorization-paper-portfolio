# Paper Plan

## Target Shape

A methods note for RSA Coppersmith experiments: source-independence normal forms before lattice work, with examples from closed leakage and rewrite barriers.

## Core Claim

W01-supported claim: for the recorded finite template set, a small reproducible
normal-form gate separates public-product rewrites from explicit RSA
side-information systems, overlapping/redundant leaks, and declared independent
source controls before Coppersmith shift synthesis is attempted.

W02-supported extension: for the single row
`residue_lifted_fermat_with_external_rho`, the declared external
`rho_mod_105` source passes a direct-enumeration accounting gate on the
deterministic sample set, reducing raw Fermat offsets by at least
98.58333333333333x when enumeration is restricted to the declared residue
class.

W03-supported closure: for that same single external-residue row, a bounded
fixed-rho shift-accounting grid over `(z, v)` does not produce any parameter
row whose recorded weighted-bound and Hadamard-style accounting proxies beat
W02's direct residue-class enumeration baseline.

## Baseline

P001-W07 is the primary negative baseline: the recorded no-leak Fermat/product
rewrites do not add independent small-root information beyond public `N`.
P005 and P010 supply explicit-leak semantics and direct-enumeration comparison
language for midpoint, gap, sum, phi, and discriminant-style leak families.

## Figure/Table/Theorem Plan

- Table: the W01 report's 23 named templates with declared sources,
  normal-form class, rewrite witness path, and expected baseline tag.
- Table: W02 monomial support over `(z, v)` and `(z, v, rho)`, plus
  residue-class versus raw Fermat enumeration counts for 32, 48, 64, 80, and
  96-bit deterministic samples.
- Table: W03 bounded shift grid with support counts, weighted-bound summaries,
  Hadamard row-sum proxy summaries, and pass/fail against W02 direct
  residue-class enumeration.
- Figure or diagram: source gate before lattice/shift synthesis.
- Optional theorem target: if a polynomial reduces to an identity in `N`,
  `s=p+q`, `g=q-p`, and declared public rewrites with no external leak symbol,
  it is not an independent Coppersmith source.

## Reviewer Risks

- Overclaiming a finite classifier as a general Coppersmith impossibility
  theorem.
- Confusing explicit leaks with public-`N` information.
- Allowing manual classification judgment instead of durable witnesses.
- Promoting lattice follow-up without a named independent source and a baseline
  comparison.

## Next Thread To Tug

None for P020. The methods note should close with a two-stage barrier: source
independence first, then baseline accounting for surviving external-source
rows. W03 found no named passing parameter regime that would justify a real
lattice experiment.
