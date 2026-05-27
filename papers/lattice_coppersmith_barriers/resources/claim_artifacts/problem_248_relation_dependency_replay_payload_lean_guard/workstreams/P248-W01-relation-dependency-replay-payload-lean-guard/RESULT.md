# P248-W01 Result

Status: passed.

## Commands Run

- `lean problem_248_relation_dependency_replay_payload_lean_guard/workstreams/P248-W01-relation-dependency-replay-payload-lean-guard/replay_payload_guard.lean`
- `python3 problem_248_relation_dependency_replay_payload_lean_guard/workstreams/P248-W01-relation-dependency-replay-payload-lean-guard/p248_replay_payload_guard.py --self-test`

## Source Coverage

The checker loaded only the named P110, P198, P234, and P236 report/table/Lean inputs from the work order. It validated the expected predecessor counts: P110 has 7 matrix rows, P198 has 345 emitted rows, P234 has 7,672 mutation rows, and P236 status is passed.

## Mutation And Permission Counts

P234's eight mutation families are preserved exactly, with 959 represented rows in each family. The retained families have 36 accepted retained replay/payload endpoint rows total: 18 in `replay_field_retained` and 18 in `payload_join_retained`. The negative and endpoint-only families have zero accepted dependency endpoints:

- `replay_field_missing`: 959 denied rows.
- `payload_join_missing`: 959 denied rows.
- `dependency_mask_only`: 959 denied rows.
- `public_discovery_present`: 959 denied rows.
- `endpoint_payload_present`: 959 denied rows.
- `unsupported_dependency_claim`: 959 denied rows.

Guard counters are zero for inherited drift, silent drops, invented provenance, malformed mutation rows, unmapped mutation labels, and denied-row endpoint promotions.

## Lean Guard

`replay_payload_guard.lean` is Std-only and checked locally with `lean`. The promoted theorem names are:

- `replay_payload_guard_supported_iff`
- `retained_endpoint_payload_supported`
- `direct_divisibility_supported`
- `exact_square_endpoint_supported`
- `nontrivial_gcd_endpoint_supported`
- `endpoint_payload_present_p236_supported`
- `certificate_retained_supported`
- `replay_field_missing_denied`
- `payload_join_missing_denied`
- `dependency_mask_only_denied`
- `public_discovery_only_denied`
- `endpoint_payload_only_denied`
- `unsupported_dependency_claim_denied`
- `malformed_or_drifted_denied`
- `p248_constructor_vocabulary_witness_length`

The proof text escape scan passed.

## P198/P236 Comparison

P198 already shows that public-discovery payload support is allowed for one retained public-discovery payload endpoint and denies supplied-mask, endpoint-payload-only, missing-public-provenance, unsupported endpoint, and drift rows. P236 already supplies the reusable accepted endpoint constructor vocabulary. P248 adds P234's explicit replay-field and payload-join deletion mutation families over the retained predecessor row spine and maps them into the endpoint guard boundary.

## Manifest And Artifacts

Generated artifacts:

- `p248_replay_payload_guard.py`
- `p248_replay_payload_guard_report.json`
- `p248_replay_payload_guard_summary.csv`
- `replay_payload_guard.lean`

The manifest entry includes these outputs plus this `RESULT.md` with SHA256 digests.

## Claim Boundary

The supported claim is limited to finite retained RSA-style relation-dependency replay/payload rows in the named local P110/P198/P234/P236 artifacts. It does not assert relation generation, dependency solving, factor recovery, asymptotic speed-up, accelerator relevance, paid API use, private credentials, bounties, leaderboards, or practical RSA breakage.

## Recommendation

Treat W01 as appendix or section material for a finite endpoint-permission guard. Continue only if the next manager wants to integrate the W01 guard into a broader proof-facing certificate section; otherwise this bounded artifact is complete.
