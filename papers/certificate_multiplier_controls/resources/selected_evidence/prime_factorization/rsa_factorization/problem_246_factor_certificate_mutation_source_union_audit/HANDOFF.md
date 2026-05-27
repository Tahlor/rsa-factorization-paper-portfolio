# Handoff

Read `PROBLEM.yaml`, `CLAIMS.yaml`, and
`workstreams/P246-W01-factor-certificate-source-union-audit/RESULT.md` first.
This route is closed as appendix material after W01 completed the scoped worker
artifact:

Emit a source-union audit table with certificate_payload_present, private_control_only, public_control_only, payload_deleted, invalid_certificate_mutation, schema_supported, schema_denied, and unsupported_certificate_claim labels.

P216/P232 reconcile at 42 mutation IDs. P227/P236 reconcile at five P216
verdict buckets. P224 exposes 42 deterministic P216 `mut_*` row keys for
source-count and endpoint-payload deletion vocabulary compatibility. The W01
artifact reports zero drift and zero schema-supported denied/control-without-
payload records.

No W02 is open. Further work should only cite or integrate the W01 appendix
table/prose; do not reopen this route unless a new upstream artifact changes the
P216/P224/P227/P232/P236 source interfaces. Keep run logs in `.agent_runs/`, not
here.
