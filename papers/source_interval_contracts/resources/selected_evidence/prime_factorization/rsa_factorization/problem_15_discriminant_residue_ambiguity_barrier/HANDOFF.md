# Handoff

Read `PROBLEM.yaml`, the 2026-05-21 manager reviews,
`work_orders/P015-W01-discriminant-residue-catalogue.yaml`,
`work_orders/P015-W02-exact-d-proof-and-ambiguity-certificate.yaml`, and the
W02 `RESULT.md`.

The first two artifacts are complete:

Create a discriminant-residue catalogue varying D mod M and high/low D bits,
reporting candidate discriminant count, direct square test cost, recovered
factors, and ambiguity witnesses.

Result:

- `workstreams/P015-W01-discriminant-residue-catalogue/discriminant_residue_catalogue.py`
- `workstreams/P015-W01-discriminant-residue-catalogue/discriminant_residue_catalogue_results.json`
- `workstreams/P015-W01-discriminant-residue-catalogue/RESULT.md`
- `artifacts/manifest.json`

The run used three samples each at bit sizes 32, 48, 64, 80, and 96, produced
240 rows, had zero exact-D baseline failures, and recorded both fixed-sample
multiple-candidate ambiguity and same-size cross-sample leakage collisions.

Boundaries:

- This is explicit side-information about `D=(p+q)^2-4N=(p-q)^2`, not an
  ordinary RSA factoring attack.
- Compare against P002 fixed-period density and P010 truncated symmetric
  leakage, but do not re-run either track wholesale.
- The supported claim is bounded to the P015-W01 generated CPU-local rows.
- The worker recommendation is a narrow proof-skeleton note for exact
  discriminant recovery and candidate-count ambiguity, not a Coppersmith
  follow-up from the current rows.

Manager decision at 2026-05-21T22:49:01Z:

- Opened `P015-W02-exact-d-proof-and-ambiguity-certificate`.
- Scope is a CPU-local certificate and Lean-ready theorem target for exact
  discriminant recovery plus finite ambiguity/candidate-count statements from
  P015-W01.
- No Lean proof check is requested in W02.
- Do not run a broader sweep or open Coppersmith accounting from the current
  rows.

W02 result at 2026-05-21T22:57:33Z:

- `workstreams/P015-W02-exact-d-proof-and-ambiguity-certificate/exact_d_ambiguity_verifier.py`
- `workstreams/P015-W02-exact-d-proof-and-ambiguity-certificate/exact_d_ambiguity_certificate.json`
- `workstreams/P015-W02-exact-d-proof-and-ambiguity-certificate/EXACT_D_THEOREM_TARGET.md`
- `workstreams/P015-W02-exact-d-proof-and-ambiguity-certificate/RESULT.md`

The verifier self-test passed and the W01 JSON verified. The certificate checks
15 exact-D baseline rows, 225 non-baseline candidate-count rows, 15 selected
fixed-sample ambiguity witnesses, and all 10 W01-recorded cross-sample
collision examples.

Manager decision needed: either open a narrow Lean formalization order from the
W02 theorem target or close the route as a finite direct candidate-enumeration
barrier. Do not infer a Coppersmith, GNFS, practical-break, or ordinary-RSA
claim from W02.

Manager decision at 2026-05-21T23:01:24Z:

- Opened `P015-W03-exact-d-lean-formalization`.
- This is the final narrow formalization pass for Problem 15 unless the worker
  produces a checked theorem with a concrete, bounded follow-up. The order
  explicitly allows a local Lean proof check.
- Target only exact-`D` recovery arithmetic for fixed `N` from explicit
  hypotheses, plus a compact finite witness/constant layer if it is feasible
  without JSON parsing or broad proof engineering.
- Do not open Coppersmith accounting, GNFS work, new semiprime generation, or a
  broader residue/bit-window sweep from the current evidence.

Keep this file short. Put run logs in `.agent_runs/`, not here.

W03 result at 2026-05-21T23:09:03Z:

- `workstreams/P015-W03-exact-d-lean-formalization/ExactDRecovery.lean`
- `workstreams/P015-W03-exact-d-lean-formalization/RESULT.md`

Lean 4.29.1 checked the standalone exact-D certificate locally. The checked
theorems derive `4 * N = (s + g) * (s - g)` from explicit square hypotheses
and derive `p * q = N` from that identity, parity checks, and the recovered
halves. The workstream-wide placeholder scan found no forbidden Lean
placeholders or prohibited declarations.

Manager decision needed: close Problem 15 as a finite direct
candidate-enumeration barrier with a checked exact-D recovery lemma, unless a
paper-polishing pass is desired. W03 does not justify Coppersmith accounting,
GNFS work, new semiprime generation, broader residue/bit-window sweeps,
ordinary-RSA leakage claims, or practical-break claims.

Manager closure at 2026-05-21T23:13:30Z:

- Closed Problem 15 as a finite direct candidate-enumeration barrier with a
  checked exact-D recovery lemma.
- The final supported state is W01 finite catalogue evidence, W02
  Python-verified ambiguity/candidate-count certificate, and W03
  Lean-checked exact-D recovery arithmetic.
- No new solver work order is open. Reopen only for a future distinct
  RSA-specific candidate that supplies new explicit side-information semantics
  or a new proof target without widening into the closed directions.
