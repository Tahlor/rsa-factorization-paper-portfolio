# Status

Current State: closed as a source-gate plus direct-enumeration accounting
barrier after P020-W03. The workstream
`P020-W01-source-independence-normal-form-classifier` produced a deterministic
CPU-local source-independence normal-form classifier, compact JSON report,
normal-form note, and result note. The default report classifies 23 named
templates with zero mismatches against documented boundaries. The workstream
`P020-W02-residue-rho-monomial-accounting` accounts for the single survivor
row `residue_lifted_fermat_with_external_rho`.

Latest Artifact Assessment: W01 separates public-product rewrites, overlapping
or redundant leaks, explicit leak systems, and independent small-root inputs
for the finite template set. The report records 5 public-product rewrites, 5
overlapping/redundant leaks, 9 explicit leak systems, and 4 independent-source
controls. Every rejected no-leak public rewrite has a rewrite witness. This is
classification evidence only: no lattice reduction, root recovery, RSA
factorization, or ordinary-RSA leakage claim is supported.

P020-W02 Assessment: W02 verifies the W01 row boundary before accounting,
expands `(C+rho+105z)^2-v^2-N`, records 4 monomial terms over `(z, v)` with
fixed `rho` and 7 terms over `(z, v, rho)`, and computes direct enumeration
counts on deterministic balanced odd semiprime samples at 32, 48, 64, 80, and
96 bits. The declared residue-class enumeration beats raw Fermat enumeration
by at least 98.58333333333333x on these samples, so the predeclared 10x
follow-up gate is met.

P020-W03 Assessment: W03 verifies the W01/W02 source boundary, treats
`rho_mod_105` as a declared external hypothesis, and enumerates 48 bounded
fixed-rho shift-accounting parameter rows over `(z, v)` for the exact W02
polynomial `(C+rho+105z)^2-v^2-N = 0`. For every deterministic W02 sample it
carries forward the W02 `z`/`v` bounds, direct residue enumeration count, term
counts, maximum weighted monomial bounds, and Hadamard row-sum proxy. No
parameter row gives a stricter accounting target than W02 direct residue-class
enumeration under the recorded accounting rule.

Latest Decision: close P020 as a reusable two-stage barrier: source
independence first, then direct-enumeration accounting for any surviving
external-source row. W03 does not justify a future lattice experiment because
there is no named passing parameter regime in the bounded grid.

Next Action: none for P020. Do not reopen the no-leak public-product rewrites
or this external-residue row for lattice work unless a new independent source
and direct-enumeration comparison are recorded.

Blocker: none recorded. The W01 stop condition did not fire: the classifier is
reproducible, distinguishes the P001 no-leak rewrites from explicit P005/P010
leak semantics, and has zero expected-boundary mismatches.
