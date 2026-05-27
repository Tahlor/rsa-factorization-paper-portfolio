# Working Paper

## Source-Independence Gate

The P020-W01 artifact provides a finite source-independence normal-form
classifier for RSA Coppersmith-style polynomial templates. The report covers 23
named templates and records zero mismatches against documented class boundaries:
5 public-product rewrites, 5 overlapping or redundant leaks, 9 explicit leak
systems, and 4 independent-source controls.

The supported claim is limited to this template-set classification. In
particular, the no-leak Fermat/product rows are treated as public-product or
Fermat-square restatements with rewrite witnesses, while exact or truncated
`p+q`, `phi(N)`, `|p-q|`, midpoint, gap, and discriminant-style values remain
declared side information. The artifact does not run lattice reduction, recover
roots, factor RSA moduli, or claim that ordinary RSA moduli leak any declared
side-information symbol.

Evidence: `workstreams/P020-W01-source-independence-normal-form-classifier/source_independence_report.json`.

## Accounting Follow-Up

W02 accounts for the named row
`residue_lifted_fermat_with_external_rho`. The row survives the source gate only
because the template declares an external `rho_mod_105` residue source for the
Fermat midpoint offset. W02 is not a lattice task; it compares the resulting
monomial support and variable bounds against direct enumeration over the same
residue class.

The W02 polynomial is `(C+rho+105z)^2-v^2-N`. With `rho` fixed, the expanded
support over `(z, v)` has four terms: `z^2`, `z`, `v^2`, and `1`. With `rho`
treated as a variable, the support over `(z, v, rho)` has seven terms:
`z^2`, `z*rho`, `z`, `v^2`, `rho^2`, `rho`, and `1`. Both views have maximum
total degree 2.

On deterministic balanced odd semiprime samples at 32, 48, 64, 80, and 96
bits, direct enumeration restricted to the declared residue class beats raw
Fermat enumeration by at least 98.58333333333333x, so the predeclared 10x
follow-up accounting gate is met. This supports only a later accounting
comparison against the residue-class enumeration baseline; it does not support
lattice success, root recovery, RSA factorization, or a claim that ordinary RSA
moduli leak `rho_mod_105`.

Evidence:
`workstreams/P020-W02-residue-rho-monomial-accounting/residue_rho_monomial_accounting_report.json`.

## Shift Accounting Versus Enumeration

W03 compares bounded fixed-rho shift bookkeeping against the W02 direct
residue-class enumeration baseline for the same row
`residue_lifted_fermat_with_external_rho`. The W03 script first verifies the
W01/W02 source boundary: the row is classified as
`independent_small_root_input`, declares `rho_mod_105`, W02's source-row check
passed, W02's 10x follow-up gate is met, and the polynomial is the fixed
external-residue equation `(C+rho+105z)^2-v^2-N = 0`.

The bounded grid uses `m in {1,2,3}`, `t_z in {0,1,2,3}`, and
`t_v in {0,1,2,3}`. For each deterministic W02 sample it records the W02
direct residue enumeration count, `z` and `v` bounds, shifted support counts,
maximum weighted support and coefficient-term bounds, row weighted-sum bounds,
and a Hadamard row-sum proxy. Under the recorded accounting rule, no parameter
row beats W02 direct residue-class enumeration. This closes the surviving row
as an accounting barrier rather than a lattice-experiment target.

Evidence:
`workstreams/P020-W03-shift-accounting-vs-residue-enumeration/shift_accounting_vs_residue_enumeration_report.json`.
