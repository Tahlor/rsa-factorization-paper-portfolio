# P368 W01 Deletion-Control Replay Result

Status: `pass`

## Commands

```bash
python3 problem_368_coppersmith_witness_payload_deletion_control_replay/workstreams/P368-W01-deletion-control-replay/p368_deletion_control_replay.py --self-test
python3 problem_368_coppersmith_witness_payload_deletion_control_replay/workstreams/P368-W01-deletion-control-replay/p368_deletion_control_replay.py --self-test --update-manifest
python3 -m json.tool problem_368_coppersmith_witness_payload_deletion_control_replay/workstreams/P368-W01-deletion-control-replay/p368_deletion_control_replay_report.json >/dev/null
python3 -m json.tool problem_368_coppersmith_witness_payload_deletion_control_replay/artifacts/manifest.json >/dev/null
```

## Inputs

- P243 report: `problem_243_coppersmith_witness_payload_deletion_controls/workstreams/P243-W01-witness-payload-deletion-controls/p243_witness_payload_deletion_report.json`
- P257 report and Lean text: `problem_257_coppersmith_witness_payload_minimality_lean_guard/workstreams/P257-W01-coppersmith-witness-payload-minimality-lean-guard/p257_coppersmith_witness_payload_minimality_report.json`, `problem_257_coppersmith_witness_payload_minimality_lean_guard/workstreams/P257-W01-coppersmith-witness-payload-minimality-lean-guard/P257CoppersmithWitnessPayloadMinimalityGuard.lean`
- P266 report: `problem_266_coppersmith_witness_minimality_independent_verifier/workstreams/P266-W01-coppersmith-witness-minimality-independent-verifier/p266_coppersmith_witness_minimality_independent_report.json`
- P298 report: `problem_298_coppersmith_witness_payload_deletion_family_index/workstreams/P298-W01-coppersmith-witness-payload-family-index/p298_coppersmith_witness_payload_family_index_report.json`
- P308 report: `problem_308_coppersmith_witness_payload_no_root_recovery_matrix/workstreams/P308-W01-p298-spined-no-root-recovery-matrix/p308_no_root_recovery_matrix_report.json`
- P349 report: `problem_349_coppersmith_aggregate_join_gap_lean_surface/workstreams/P349-W01-aggregate-join-gap-lean-surface/p349_aggregate_join_gap_lean_surface_report.json` held out until the aggregate comparison step.

## Count Conservation

- P243 source rows: `1531`
- P243/P257/P266 common mutation rows: `4098`
- P298/P308 family rows: `14`
- P298/P308 represented joined rows: `4098`

## P368 Buckets

- endpoint_payload_deleted_denied: `1531`
- explicit_witness_deleted_denied: `1531`
- no_leak_rewrite_denied: `177`
- unsupported_public_claim_denied: `610`
- source_only_denied: `249`
- retained_witness_payload_positive: `0`
- aggregate_no_root_recovery family rows: `14`
- malformed_or_drifted_row: `0`
- unsupported_p368_promotion: `0`

## Zero Counters

- endpoint-ready rows: `0`
- root-recovery-ready rows: `0`
- retained witness-payload-positive unsupported rows: `0`
- Coppersmith executions: `0`
- unsupported P368 promotions: `0`

## Held-Out P349 Comparison

P349 was loaded only after the P243/P257/P266/P298/P308 replay was built.  The
aggregate comparison status is `agree`;
row-level dependence on P349 is `False`.

## Manifest

The manifest entry is updated by the `--update-manifest` command and records
input/output paths, SHA256 digests, predecessor counts, replay bucket counts,
zero counters, P349 comparison status, and self-test status.

## Claim Boundary

This artifact supports only a finite, local, negative Coppersmith
witness-payload deletion-control replay over named predecessor artifacts. It
does not assert factor recovery, root recovery, lattice/Coppersmith execution
success, asymptotic speedup, GNFS progress, or practical RSA breakage.

## Paper Recommendation

Package as appendix material and continue with a short paper note explaining
why deleted or absent witness payloads remain fail-closed in this finite chain.
