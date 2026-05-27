# Handoff

Read `PROBLEM.yaml` first, then the closure review:
`manager_reviews/20260523T210719Z_closure_review.md`.

P281 is closed as goal achieved. Do not open another solver task here unless a
future manager creates a new, claim-bounded source-artifact problem.

Completed worker order:
`work_orders/P281-W01-relation-payload-deletion-minimality-bridge.yaml`.

W01 produced a CPU-local mapping/check artifact plus a Std-only Lean bridge for
dependency mask, replay-payload deletion, retained replay payload, retained
endpoint payload, unsupported dependency claim, and endpoint permission denial.
The durable result is in
`workstreams/P281-W01-relation-payload-deletion-minimality-bridge/RESULT.md`.

Manager review should use claim
`P281-W01-C01-relation-payload-deletion-minimality-bridge` as
appendix/footnote material. The rerunnable command is:

```bash
python3 problem_281_relation_dependency_payload_deletion_minimality_bridge/workstreams/P281-W01-relation-payload-deletion-minimality-bridge/p281_relation_payload_deletion_minimality_bridge.py --self-test
```

The artifact passed replay self-test, Lean checking, JSON parse checks,
manifest consistency, and the proof-placeholder scan. Preserve the boundary:
no relation generation, dependency solving, factor recovery, Coppersmith,
lattice, GNFS, remote compute, or practical RSA-break claim.
