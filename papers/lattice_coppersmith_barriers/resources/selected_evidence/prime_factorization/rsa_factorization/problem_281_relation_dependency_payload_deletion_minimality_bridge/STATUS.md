# Status

Current State: closed as goal achieved. P281 now has a checked finite mapping
script and Std-only Lean bridge under
`workstreams/P281-W01-relation-payload-deletion-minimality-bridge/`.

Evidence Read: P234 has 7,672 mutation rows, eight closed mutation families of
959 rows each, 36 accepted retained replay/payload endpoint rows, and zero
accepted dependency endpoints in the explicit negative-control families. P248
maps those eight families into a Std-only Lean guard, preserves 36 retained
acceptances, and reports zero inherited drift, zero silent drops, zero invented
provenance rows, zero malformed mutation rows, zero unmapped labels, and zero
denied-row endpoint promotions. P268 independently rechecked the P234/P248
JSON, CSV, and Lean text inputs without importing the predecessor checker code.

Latest Evidence: W01 self-test and manifest update passed. The script loaded
only the named P234/P248/P268 artifacts, represented all eight P234 mutation
families at 959 rows each, preserved the 36 retained replay/payload acceptances,
and recorded zero inherited drift, zero silent drops, zero invented provenance
rows, zero malformed mutation rows, zero unmapped labels, and zero denied-row
endpoint promotions. The Lean bridge imports only `Std` and proves the P281
support iff statement plus positive and denial controls.

Completed Work Order:
`work_orders/P281-W01-relation-payload-deletion-minimality-bridge.yaml`.

Strongest Supported Claim: over the named finite local P234/P248/P268
interfaces, dependency-mask-only, replay-payload-deleted, unsupported
dependency-claim, and endpoint-permission-denied singleton rows are denied
without retained payload evidence; retained replay payload and retained endpoint
payload singleton rows are supported.

Closure Review: 2026-05-23T21:07:19Z. Manager verification re-ran the replay
self-test, Lean check, report/manifest JSON parse checks, and placeholder-token
scan. The route is closed as appendix relation-dependency boundary material.
No new solver order is opened because remaining useful work is manuscript
integration rather than a new claim-bounded RSA-factorization step.

Next Action: none for solvers. Use W01 and claim
`P281-W01-C01-relation-payload-deletion-minimality-bridge` as
appendix/footnote material and rely on the researcher backlog to refill the
active slot.

Blocker: none recorded.
