# Handoff

Read `PROBLEM.yaml` first. The first two artifacts are complete:

`work_orders/P096-W01-mixed-bit-phi-direct-intersection-catalogue.yaml`.

The replay script and outputs are in
`workstreams/P096-W01-mixed-bit-phi-direct-intersection-catalogue/`. The checked
result is limited to 90 generated toy rows: zero containment failures, zero
rows claiming improvement beyond direct intersection, and 90 accepted singleton
divisibility certificates.

`work_orders/P096-W02-source-set-proof-note.yaml` produced
`workstreams/P096-W02-source-set-proof-note/PROOF_NOTE.md`,
`source_set_checklist.json`, and `RESULT.md`. It packages W01 as source-set
direct-intersection accounting, not a new factoring method. It did not run Lean.

Also read `PAPER_PLAN.md`, `WORKING_PAPER.md`, and `DEAD_END_LEDGER.md`.
Keep this file short. Put run logs in `.agent_runs/`, not here.
