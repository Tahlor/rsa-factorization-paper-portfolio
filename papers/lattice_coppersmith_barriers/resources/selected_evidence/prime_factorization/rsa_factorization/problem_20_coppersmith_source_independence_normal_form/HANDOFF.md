# Handoff

Read `PROBLEM.yaml` first, then the completed W01, W02, and W03 results.

The completed work order
`work_orders/P020-W01-source-independence-normal-form-classifier.yaml`
supports the current finite source-gate claims.

The W01 artifact is a deterministic source-independence classifier for
candidate RSA small-root systems using variables `p`, `q`, `s=p+q`, `g=q-p`,
public `N`, and declared leak symbols. It classified 23 templates with zero
mismatches and emitted rewrite witnesses for every rejected no-leak public
rewrite.

The completed work order
`work_orders/P020-W02-residue-rho-monomial-accounting.yaml` is deliberately
limited to the W01 `independent_small_root_input` row
`residue_lifted_fermat_with_external_rho` under the declared external
`rho_mod_105` source. Its artifact verifies the row boundary, expands
`(C+rho+105z)^2-v^2-N`, records monomial support and coefficient summaries, and
finds that residue-class direct Fermat enumeration beats raw Fermat enumeration
by at least 98.58333333333333x on the deterministic 32/48/64/80/96-bit sample
set.

The completed work order
`work_orders/P020-W03-shift-accounting-vs-residue-enumeration.yaml` compares
bounded fixed-rho shift bookkeeping against W02's direct residue-class
enumeration baseline for the same row. It verifies the W01/W02 source boundary
before accounting, enumerates 48 parameter rows over `(z, v)`, and finds no
parameter row whose accounting target beats W02 direct enumeration under the
declared `rho_mod_105` source.

P020 is closed as a source-gate plus direct-enumeration accounting barrier.
There is no recommended lattice follow-up from W03.

Keep this file short. Put run logs in `.agent_runs/`, not here.
