# Dead-End Ledger

Record failed pivots, negative results, blockers, and whether each item is a
useful paper result or only an execution obstacle.

No P020 dead ends have been recorded yet. The inherited dead-end boundary is
from P001-W07: no-leak Fermat/product rewrites are barrier examples unless a
separate independent side-information source is named.

## 2026-05-21 P020-W01 No-Leak Rewrite Barrier

W01 reproduced the inherited barrier for the recorded no-leak rows
`sqrt_factor_offsets_rs`, `centered_fermat_gap_uv`, and
`residue_lifted_fermat_zv`. The classifier records rewrite witnesses showing
that these rows restate public product/Fermat-square identities unless an
external source symbol is declared. This is useful negative evidence for the
methods note, not an execution blocker.

## 2026-05-21 P020-W03 Shift Accounting Barrier

W03 tested the only W02 follow-up row,
`residue_lifted_fermat_with_external_rho`, under the declared external
`rho_mod_105` source. The bounded fixed-rho shift grid over `(z, v)` produced
no parameter row whose weighted-bound and Hadamard-style accounting proxies
beat W02 direct residue-class enumeration. This is useful negative evidence
for the methods note and closes P020 as a source-gate plus direct-enumeration
accounting barrier, not an execution blocker.
