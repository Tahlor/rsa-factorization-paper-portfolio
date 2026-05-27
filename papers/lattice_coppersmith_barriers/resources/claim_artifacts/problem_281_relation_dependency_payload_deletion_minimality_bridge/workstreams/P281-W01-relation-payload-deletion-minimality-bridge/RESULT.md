# P281-W01 Result

Status: passed.

## Commands

```bash
python3 problem_281_relation_dependency_payload_deletion_minimality_bridge/workstreams/P281-W01-relation-payload-deletion-minimality-bridge/p281_relation_payload_deletion_minimality_bridge.py --self-test
python3 problem_281_relation_dependency_payload_deletion_minimality_bridge/workstreams/P281-W01-relation-payload-deletion-minimality-bridge/p281_relation_payload_deletion_minimality_bridge.py --self-test --update-manifest
python3 -m json.tool problem_281_relation_dependency_payload_deletion_minimality_bridge/workstreams/P281-W01-relation-payload-deletion-minimality-bridge/p281_relation_payload_deletion_minimality_report.json >/dev/null
python3 -m json.tool problem_281_relation_dependency_payload_deletion_minimality_bridge/artifacts/manifest.json >/dev/null
lean problem_281_relation_dependency_payload_deletion_minimality_bridge/workstreams/P281-W01-relation-payload-deletion-minimality-bridge/P281RelationPayloadDeletionMinimality.lean
rg -n "s[o]rry|adm[i]t|ax[i]om|const[a]nt|uns[a]fe" problem_281_relation_dependency_payload_deletion_minimality_bridge/workstreams/P281-W01-relation-payload-deletion-minimality-bridge
```

The final scan returned no matches.

## Source Coverage

The deterministic CPU-local script loaded only the named P234, P248, and P268
structured artifacts. It fails closed on missing inputs, invalid JSON/CSV,
failed predecessor status, unexpected family counts, nonzero drift/drop/malformed
counters, unmapped labels, denied-row endpoint promotions, and Lean proof-check
or blocked-term failures.

Checked predecessor coverage:

- P234: 7,672 mutation rows; eight families of 959 rows each.
- P248: eight mapped constructor labels; retained-family accepted endpoint
  counts of 18 for `replay_field_retained` and 18 for
  `payload_join_retained`.
- P268: independent verification status passed; all eight reconciliation rows
  reproduced with zero denied-row endpoint promotions.

## Mapping Counts

P281 constructor vocabulary:
`dependency_mask_only`, `replay_payload_deleted`, `retained_replay_payload`,
`retained_endpoint_payload`, `unsupported_dependency_claim`, and
`endpoint_permission_denied`.

Represented rows by P281 constructor:

- `dependency_mask_only`: 959
- `replay_payload_deleted`: 1,918
- `retained_replay_payload`: 959
- `retained_endpoint_payload`: 959
- `unsupported_dependency_claim`: 959
- `endpoint_permission_denied`: 1,918

Accepted endpoint rows by P281 constructor:

- `retained_replay_payload`: 18
- `retained_endpoint_payload`: 18
- every denial constructor: 0

The report preserves the expected 36 retained replay/payload acceptances and
zero negative-control endpoint acceptances. It records zero inherited drift,
zero silent drops, zero invented provenance rows, zero malformed mutation rows,
zero unmapped labels, and zero denied-row endpoint promotions.

## Lean Bridge

`P281RelationPayloadDeletionMinimality.lean` imports only `Std` and checks with
Lean. The theorem surface is:

- `relation_payload_deletion_supported_iff`
- `retained_replay_payload_supported`
- `retained_endpoint_payload_supported`
- `dependency_mask_only_denied_without_retained_payload`
- `replay_payload_deleted_denied_without_retained_payload`
- `unsupported_dependency_claim_denied_without_retained_payload`
- `endpoint_permission_denied_without_retained_payload`
- `dependency_mask_only_forces_denial_even_with_retained_payload`
- `replay_payload_deleted_forces_denial_even_with_retained_payload`
- `p281_constructor_vocabulary_witness_length`

The support predicate accepts exactly rows with retained replay payload or
retained endpoint payload and no denial-forcing constructor.

## Manifest And Duplicate Check

`artifacts/manifest.json` was updated by the script and its output digests match
the current script, report, mapping table, Lean file, and this result note.

P281 is not an exact duplicate of P248/P268: those predecessors prove and
independently verify the broader replay/payload guard, while this work adds a
six-constructor deletion-minimality vocabulary and support-iff theorem over the
same finite evidence. The result is best treated as appendix material unless a
manager wants to fold the theorem names into a broader relation-dependency
boundary section.

## Claim Boundary

This work supports only the finite local bridge over the named P234/P248/P268
RSA-style relation-dependency replay/payload artifacts. It does not assert
relation generation, dependency solving, factor recovery, practical RSA
breakage, asymptotic speed-up, Coppersmith/lattice/GNFS progress, GPU or remote
compute relevance, paid API use, private credentials, bounties, leaderboards,
or routine parameter tuning.
