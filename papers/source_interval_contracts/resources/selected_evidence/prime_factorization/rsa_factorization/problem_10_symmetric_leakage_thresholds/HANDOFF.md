# Handoff

Read `PROBLEM.yaml` first. The initial first artifact is complete:

Create a reproducible benchmark that varies known high or low bits of p+q, phi(N), and p-q, measuring candidate count, runtime, and successful factor recovery against exact discriminant and Coppersmith-style baselines.

The completed worker order is
`work_orders/P010-W01-symmetric-leakage-threshold-catalogue.yaml`. Its
workstream contains the harness, generated JSON, and `RESULT.md`. The run used
15 generated samples, produced 450 rows, recorded 26 same-size collision
catalogue entries, and found no Coppersmith proxy row that justified a
shift-synthesis follow-up.

Keep the benchmark fixed-N and CPU-local. Treat ambiguity witnesses carefully:
for a fixed semiprime `N`, these exact symmetric values determine the factors
once the exact value is tested, so any ambiguity table should be a side-channel
collision catalogue across distinct samples, not a claim of multiple
factorizations for one `N`.

The manager opened and the worker completed
`work_orders/P010-W02-exact-leak-semantics-proof-note.yaml`. Its workstream is
`workstreams/P010-W02-exact-leak-semantics-proof-note/` and contains a compact
hand-checkable note that formalizes exact-leak factor equivalence and
truncated high/low-bit candidate-space semantics for the three named leaks.

Manager closure: P010 is closed as a direct-enumeration barrier catalogue. Do
not open Coppersmith shift synthesis from current evidence because P010-W01
names no row family and no reproducible metric that beats direct exact-leak
enumeration. Optional machine-checking of the P010-W02 propositions is
formalization polish, not an active blocker for this route.

Also read `PAPER_PLAN.md`, `WORKING_PAPER.md`, and `DEAD_END_LEDGER.md`.
Keep this file short. Put run logs in `.agent_runs/`, not here.
