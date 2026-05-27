# Handoff

Read `PROBLEM.yaml` and
`manager_reviews/20260522T125324Z_manager_closure.md` first.

`work_orders/P086-W01-sqrt-nonunit-crt-precondition-replay.yaml` is complete.
Review `workstreams/P086-W01-sqrt-nonunit-crt-precondition-replay/RESULT.md`
and the JSON replay report first.

The first artifact is a finite replay table that separates coprime CRT
square-root branch ambiguity from nonunit modulus rows where `gcd(N, M) > 1`
is the direct baseline. It supports no claim beyond the generated rows and the
checked gcd precondition theorem names in `CLAIMS.yaml`.

P086 is closed as success-metric complete. No P086 successor work order is
open; downstream square-root predicate problems may cite this gate, but
integration should live in the downstream problem folder.

Also read `PAPER_PLAN.md`, `WORKING_PAPER.md`, and `DEAD_END_LEDGER.md`.
Keep this file short. Put run logs in `.agent_runs/`, not here.
