# Status

Current State: closed by manager review 2026-05-22T04:36:45Z as a bounded
supplied-leak certificate-boundary artifact. P30 is a proof/certificate
boundary track for explicitly supplied RSA semiprime leak records, not an
ordinary public-`N` leakage claim. W01 supplies the local bridge that was
missing from the cited baselines: a Lean-checked certificate theorem for
supplied `phi(N)` records and for `lambda(N)` records only when the
certificate also supplies a cofactor `c` with `phi = lambda*c`. W02 turns that
evidence into a compact theorem/table boundary note and working-paper section.

Checked Evidence:

- Workstream: `workstreams/P030-W01-phi-lambda-bridge-certificate/`
- Lean certificate: `PhiLambdaBridge.lean`
- Checked theorem names: `P030.discriminant_sub_to_sum_square`,
  `P030.phi_bridge_exact_d_recovers_product`, and
  `P030.lambda_cofactor_bridge_exact_d_recovers_product`.
- Fixture validator: `phi_lambda_bridge_validator.py --self-test`.
- Fixture result: `records=4`, `accepted=2`, `rejected=2`, `mismatches=0`.
- Manifest: `artifacts/manifest.json`.
- W02 note: `workstreams/P030-W02-paper-integration-boundary-note/THEOREM_TABLE_BOUNDARY_NOTE.md`.
- W02 summary: `workstreams/P030-W02-paper-integration-boundary-note/fixture_table_summary.json`
  with the four W01 fixture rows and `mismatches=0`.

Manager Closure 2026-05-22T04:36:45Z: no new solver work order is open. The
problem success metric is met: Lean checks the supplied-phi and
lambda-with-cofactor bridge theorems, CPU fixtures cover valid and invalid
records with zero mismatches, and W02 supplies the paper-facing theorem/table
boundary. W01 is not redundant with P010/P015/P011 because it adds the
supplied-phi and certified-lambda bridge layer, while still relying on exact-D
style side conditions.

Next Action: none inside problem_30. Let the scheduler/researcher backlog
refill the active slot. Do not broaden into bare-`lambda` recovery,
side-channel collection, private-key recovery, Coppersmith/lattice work, GNFS
tuning, or practical RSA-break claims.

Blocker: bare `lambda(N)` without a supplied cofactor is not promoted by W01;
the checked lambda theorem requires the certificate field `phi = lambda*c`.
This blocker is closed with the route rather than queued as P030-W03.
