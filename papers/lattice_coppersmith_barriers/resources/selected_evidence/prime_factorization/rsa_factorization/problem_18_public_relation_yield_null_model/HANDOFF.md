# Handoff

Read `PROBLEM.yaml` first. The initial first artifact is:

Construct a finite null-model benchmark that samples public-N-only candidate residues under declared distributions, computes B-smooth square-congruence yield, and emits a proof-note/Lean skeleton for the counting assumptions.

Also read `PAPER_PLAN.md`, `WORKING_PAPER.md`, and `DEAD_END_LEDGER.md`.
Keep this file short. Put run logs in `.agent_runs/`, not here.

Manager review 2026-05-21T23:08:30Z opened
`work_orders/P018-W01-public-relation-yield-null-model.yaml`. W01 completed on
2026-05-21T23:14:10Z with a pure-Python benchmark, compact JSON result,
proof-note skeleton, and manifest update under
`workstreams/P018-W01-public-relation-yield-null-model/`.

Manager review 2026-05-21T23:18:59Z decided W01 is useful as a reusable finite
promotion gate, not merely an empirical table, and opened
`work_orders/P018-W02-finite-gate-spec-and-verifier.yaml`.

Use W01 as a finite promotion gate only: same bit size, factor-base bound,
candidate budget, and public candidate rules; require at least 3x matching
null-model relation yield and an independently checked nontrivial gcd
certificate before promoting stronger relation-generation claims. W02 should
make that gate reusable by adding a compact spec and checker. Do not claim an
RSA break or asymptotic smoothness theorem from W01/W02.

W02 completed with `FINITE_GATE_SPEC.json`, `finite_gate_checker.py`, and
`RESULT.md`. The checker passed on the current W01 JSON and manifest, verified
four W01 SHA256 digests, recomputed the W01 aggregate yields, checked all 45
recorded public gcd certificates present in the JSON, and demonstrated passing
and failing finite-gate fixtures.

Manager review 2026-05-21T23:27:35Z closed P018 as a completed reusable finite
gate. There is no open solver order and no checker/spec blocker. Let the
scheduler/researcher backlog refill the active slot. Reopen only for a distinct
public relation generator that can be compared against the W02 gate under
matching finite parameters.
