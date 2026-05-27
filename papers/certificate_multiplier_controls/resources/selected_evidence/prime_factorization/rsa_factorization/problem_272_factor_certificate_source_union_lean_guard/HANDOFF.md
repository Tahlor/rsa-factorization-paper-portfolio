# Handoff

Read `PROBLEM.yaml`, `CLAIMS.yaml`, and the W01 `RESULT.md`.

The first artifact is complete: a Lean guard with `private_control_only`,
`public_discovery_without_payload`, `payload_deleted`,
`invalid_certificate_mutation`, `schema_denied`, `positive_local_control`,
`retained_endpoint_payload`, and `unsupported_certificate_claim` constructors.

W01 outputs live under
`workstreams/P272-W01-factor-certificate-source-union-lean-guard/`. The replay
uses P246's 42 row-level records and five bucket-level records as the primary
spine and P262 as the independent reconciliation baseline. Keep claims bounded
to finite local RSA factor-certificate provenance; do not generate certificates,
factors, relations, or new semiprime instances.
