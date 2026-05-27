# Handoff

Read `PROBLEM.yaml` first. Current state: closed after completed source-gate
barrier route.

`P007-W01-source-gate-ambiguity-harness` is complete. The workstream contains
`source_gate_ambiguity_harness.py`, `source_gate_ambiguity_results.json`,
`source_gate_proof_note.md`, `source_gate_statement_targets.lean`, and
`RESULT.md`.

The checked finite result covers deterministic samples at 32, 48, 64, and 80
total bits, `k = 8,16`, and moduli `3,5,17,257,65537`. The true gap residue is
present in all 40 rows. There are 38 non-unique rows with explicit distinct-gap
witnesses and two singleton boundary rows at `m = 3`, `N mod 3 = 1`, for the
64-bit sample index 0 at both k values.

`P007-W02-lean-source-gate-proof-pass` is complete as a proof pass with a
precise low-bit reachability blocker. The checked Lean file
`workstreams/P007-W02-lean-source-gate-proof-pass/source_gate_proof_pass.lean`
proves public-product compatibility, the finite witness non-uniqueness helper,
the singleton boundary helper, and two small reachability sanity lemmas.

The general low-bit reachability lemma for positive odd `m` is not
machine-checked in W02, but `P007-W03-coprime-mul-surjectivity-lean` resolves
that blocker. The checked Lean file
`workstreams/P007-W03-coprime-mul-surjectivity-lean/coprime_mul_surjectivity.lean`
proves `coprime_mul_mod_surjective`, `pow_two_coprime_of_odd`, and
`low_bits_impose_no_fixed_odd_residue` with no placeholder terms.

`P007-W04-claim-composition-note` is complete. The workstream contains
`claim_composition_note.md` and `RESULT.md`. P007 can now say that low-bit
leakage alone imposes no fixed residue modulo any positive odd `m`, by the W03
Lean theorem. Public-product ambiguity and non-uniqueness remain scoped to the
P007-W01 finite certificates and must preserve the `m = 3`,
`N mod 3 = 1` singleton boundary.

`P007-W05-w01-paper-table` is complete. The workstream contains
`extract_w01_table.py`, `w01_finite_ambiguity_table.md`,
`w01_modulus_summary.csv`, `w01_singleton_boundaries.csv`, and `RESULT.md`.
The extractor reads the W01 JSON and emits a compact per-modulus finite
ambiguity table plus the two singleton rows. `WORKING_PAPER.md` now includes
that table and keeps public-product non-uniqueness finite and row-scoped.

The next manager review should decide whether the short barrier note is now
ready for paper polishing or needs another narrow presentation artifact. That
review was completed at 2026-05-21T18:33:11Z and closed P007 because P007-W01
through P007-W05 already support the intended bounded barrier note and no
distinct RSA-specific successor mechanism is recorded. Do not claim factor
recovery, broad RSA impossibility, universal public-product non-uniqueness, or
a practical break.

No P007 solver action remains while the problem is closed. Reopen only if a
future candidate supplies either a distinct independent odd-modulus source for
the Coppersmith side or a general public-product non-uniqueness theorem target
with explicit CPU-local or Lean-checkable success criteria.
