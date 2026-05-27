# Handoff

Read `PROBLEM.yaml` first. The first work order
`work_orders/P054-W01-approx-phi-interval-baseline-catalogue.yaml` is complete.
The second work order
`work_orders/P054-W02-supplied-interval-accounting-proof-note.yaml` is complete.

Keep the route as supplied approximate-`phi` side information only. Use exact
integer arithmetic and compare every interval-derived candidate set with direct
factor-interval enumeration before suggesting any follow-up.

W01 evidence is under
`workstreams/P054-W01-approx-phi-interval-baseline-catalogue/`. The script
self-test reports 135 generated approximate-`phi` rows, four exact P030
controls, zero mismatches, zero direct enumeration caps, and four finite 10x
count-gate rows. The clearing rows are the 96-bit sample_id 1 rows at radii 16,
32, 64, and 128.

W02 evidence is under
`workstreams/P054-W02-supplied-interval-accounting-proof-note/`. The
exact-integer checker reports that the supplied-interval accounting
equivalence holds for all 135 W01 generated rows and all four P030 exact
supplied-`phi` controls, with zero violating rows. The supported lemma is
limited to the W01 row format: a supplied closed `phi` interval maps to
`[N - phi_max + 1, N - phi_min + 1]` for `s=p+q`, and accepted
discriminant-square candidates agree with fully enumerated,
divisibility-checked direct `p` candidates as unordered factor pairs.

Manager review 2026-05-22T07:50:35Z closed P054 as a bounded
supplied-side-information accounting result. Do not open a P054 W03 unless a
future researcher supplies a distinct theorem-backed approximate-`phi` source
model beyond W01/W02. Do not run Lean, open a solver route, or introduce
Coppersmith/lattice, side-channel, GPU, remote-compute, GNFS, or
ordinary-public-RSA-leakage claims. Put run logs in `.agent_runs/`, not here.

Next action: none inside problem_54. Let the scheduler/researcher backlog
refill the active slot.
