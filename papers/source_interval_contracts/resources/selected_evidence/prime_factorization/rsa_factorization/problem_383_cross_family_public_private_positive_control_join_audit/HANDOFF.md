# Handoff

Read `PROBLEM.yaml`, `CLAIMS.yaml`, the W01 `RESULT.md`, and
`manager_reviews/20260524T033544Z_w01_review_and_w02_scope.md` first.

Completed worker order:
`work_orders/P383-W01-public-private-positive-control-join-audit.yaml`.

Completed worker order:
`work_orders/P383-W02-independent-join-replay-review.yaml`.

W01 artifact paths:

- `workstreams/P383-W01-public-private-positive-control-join-audit/p383_public_private_positive_control_join_audit.py`
- `workstreams/P383-W01-public-private-positive-control-join-audit/p383_public_private_positive_control_join_audit_report.json`
- `workstreams/P383-W01-public-private-positive-control-join-audit/p383_public_private_positive_control_join_audit.csv`
- `workstreams/P383-W01-public-private-positive-control-join-audit/RESULT.md`
- `artifacts/manifest.json`

The W01 self-test passed with `--update-manifest`. It conserves the finite
P376/P377/P360/P319/P330 guard totals and reports zero duplicate
positive-control identity keys, zero unsupported promotions, zero inferred
cross-family identities, and zero missing source-family keys. Keep all future
claims bounded to these named local artifacts unless a new work order adds
checkable evidence.

W02 is intentionally a reviewer-risk replay over W01 outputs and named
predecessor artifacts. It must not import or execute the W01 verifier, invent
join keys, widen into publication cataloguing, or run factor/search machinery.

W02 artifact paths:

- `workstreams/P383-W02-independent-join-replay-review/p383_w02_independent_join_replay_review.py`
- `workstreams/P383-W02-independent-join-replay-review/p383_w02_independent_join_replay_review_summary.json`
- `workstreams/P383-W02-independent-join-replay-review/p383_w02_reviewer_risk_table.md`
- `workstreams/P383-W02-independent-join-replay-review/RESULT.md`
- `artifacts/manifest.json`

The W02 self-test passed with `--update-manifest`. It independently recomputed
W01 rows=143, P376 rows=101, source-union rows=42, public payload ids exactly
`mut_006`/`mut_017`/`mut_028`, P314 allowed=3 and denied=39, duplicate
positive-control identity keys=0, unsupported promotion rows=0, inferred
cross-family identities=0, missing source-family keys=0, missing/incompatible
source-union joins=0, P330 ambiguous attachments=8, and P330 fail-closed
missing attachments=104. Next step is manager review for appendix integration
or any remaining reviewer gap.
