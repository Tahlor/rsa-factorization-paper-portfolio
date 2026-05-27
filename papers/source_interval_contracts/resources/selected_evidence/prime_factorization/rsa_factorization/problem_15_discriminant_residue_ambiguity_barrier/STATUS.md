# Status

Current State: closed by manager review 2026-05-21T23:13:30Z as a finite
direct candidate-enumeration barrier with a checked exact-D recovery lemma.
`P015-W01-discriminant-residue-catalogue` produced a deterministic CPU-local
catalogue for explicit leakage about the discriminant

```text
D = (p + q)^2 - 4N = (p - q)^2
```

for balanced generated semiprimes, not ordinary RSA moduli without that side
information.

Latest Artifact:

- Workstream:
  `workstreams/P015-W03-exact-d-lean-formalization/`
- Lean certificate:
  `workstreams/P015-W03-exact-d-lean-formalization/ExactDRecovery.lean`
- Result note:
  `workstreams/P015-W03-exact-d-lean-formalization/RESULT.md`
- Local Lean result: `lean
  problem_15_discriminant_residue_ambiguity_barrier/workstreams/P015-W03-exact-d-lean-formalization/ExactDRecovery.lean`
  exited 0 under Lean 4.29.1.
- Placeholder scan: `rg -n "sorry|admit|axiom|unsafe"
  problem_15_discriminant_residue_ambiguity_barrier/workstreams/P015-W03-exact-d-lean-formalization`
  found no matches.
- Checked theorem names:
  `P015.double_div_of_mod_eq_zero`,
  `P015.nat_square_difference_factor`,
  `P015.exact_d_factor_identity`,
  `P015.product_from_factor_identity_and_halves`, and
  `P015.exact_d_recovers_product`.

Prior Artifact:

- Workstream:
  `workstreams/P015-W02-exact-d-proof-and-ambiguity-certificate/`
- Script:
  `workstreams/P015-W02-exact-d-proof-and-ambiguity-certificate/exact_d_ambiguity_verifier.py`
- JSON certificate:
  `workstreams/P015-W02-exact-d-proof-and-ambiguity-certificate/exact_d_ambiguity_certificate.json`
- Theorem target:
  `workstreams/P015-W02-exact-d-proof-and-ambiguity-certificate/EXACT_D_THEOREM_TARGET.md`
- Result note:
  `workstreams/P015-W02-exact-d-proof-and-ambiguity-certificate/RESULT.md`
- Source checked: P015-W01 JSON with 15 samples, 240 rows, bit sizes 32, 48,
  64, 80, and 96, zero exact-D baseline failures, 195 fixed-sample ambiguity
  witnesses, and 23 cross-sample collision witnesses.
- Verifier result: 15 exact-D baseline rows, 225 non-baseline candidate-count
  rows, 15 selected fixed-sample witnesses, and all 10 recorded W01
  cross-sample collision examples verified.

Reviewed Scope:

- Baseline P002 already covers fixed predicates on Fermat candidates modulo a
  period, so this problem must report discriminant candidate-space semantics
  rather than generic residue-density pruning.
- Baseline P010 already covers truncated `p+q`, `phi(N)`, and `|p-q|` leakage,
  so this problem must keep the variable `D` explicit and compare against direct
  exact-discriminant enumeration.
- Exact `D` is factor-equivalent for fixed `N` once `D` is verified as a square
  and the parity checks recover integer `p` and `q`; residues or bit windows of
  `D` are search-cost or ambiguity questions.

Manager Closure 2026-05-21T23:13:30Z:

- Close Problem 15. W03 completed the final narrow Lean pass for
  exact-discriminant recovery arithmetic. It did not encode the finite
  ambiguity catalogue in Lean; that side remains the W02 Python-verified
  certificate.
- The supported Lean claim is limited to fixed `N` with explicit `D`, square,
  order, parity, and division hypotheses. It is not an ordinary RSA leakage
  claim.
- Do not issue another solver work order. Coppersmith accounting, GNFS work,
  new semiprime generation, broader residue/bit-window sweeps, ordinary-RSA
  leakage claims, and practical-break claims remain outside the supported
  evidence.

Next Action: none inside problem_15. Let the scheduler/researcher backlog
refill the active slot.

Blocker: none. The route is closed, not blocked.
