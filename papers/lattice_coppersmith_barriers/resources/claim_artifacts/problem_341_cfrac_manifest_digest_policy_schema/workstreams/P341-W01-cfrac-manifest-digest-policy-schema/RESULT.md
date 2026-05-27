# P341-W01 Result: CFRAC Manifest Digest Policy Schema

Status: pass.

## Commands

- `python3 problem_341_cfrac_manifest_digest_policy_schema/workstreams/P341-W01-cfrac-manifest-digest-policy-schema/cfrac_manifest_digest_policy_replay.py --self-test`
- `python3 problem_341_cfrac_manifest_digest_policy_schema/workstreams/P341-W01-cfrac-manifest-digest-policy-schema/cfrac_manifest_digest_policy_replay.py --self-test --update-manifest`
- `python3 -m json.tool problem_341_cfrac_manifest_digest_policy_schema/workstreams/P341-W01-cfrac-manifest-digest-policy-schema/p341_manifest_digest_policy_report.json >/dev/null`
- `python3 -m json.tool problem_341_cfrac_manifest_digest_policy_schema/artifacts/manifest.json >/dev/null`

## Inputs

The replay parses retained JSON/CSV artifacts directly with Python standard
library code:

- `problem_332_cfrac_dependency_manifest_replay_audit/workstreams/P332-W01-independent-cfrac-manifest-replay/p332_manifest_replay_report.json`
- `problem_332_cfrac_dependency_manifest_replay_audit/workstreams/P332-W01-independent-cfrac-manifest-replay/p332_replay_table.csv`
- `problem_332_cfrac_dependency_manifest_replay_audit/workstreams/P332-W01-independent-cfrac-manifest-replay/p332_digest_coverage.csv`
- `problem_296_cfrac_retention_deletion_minimality_theorem_index/workstreams/P296-W01-theorem-surface-index/p296_theorem_surface_index_report.json`
- `problem_296_cfrac_retention_deletion_minimality_theorem_index/workstreams/P296-W01-theorem-surface-index/p296_theorem_surface_row_index.csv`
- `problem_296_cfrac_retention_deletion_minimality_theorem_index/workstreams/P296-W01-theorem-surface-index/p296_theorem_name_index.csv`
- `problem_296_cfrac_retention_deletion_minimality_theorem_index/artifacts/manifest.json`

No predecessor implementation code was imported, invoked, copied, or adapted.
No CFRAC relation generation, dependency solving, factor search, GPU work,
remote accelerator workflow, paid API, private credential, bounty,
leaderboard, or tuning workflow was run.

## Replay Coverage

Rows: all 50 P279/P296 rows are represented exactly once in
`p341_row_policy.csv`. The class counts are 43 `recurrence_deleted`, 4
`certificate_deleted`, and 3 `unjoined_fail_closed`. All 50 rows retain
`unsupported_cfrac_endpoint`; zero rows support a public CFRAC claim and zero
rows are promoted to endpoint factor evidence.

Theorems: all 16 P296 theorem names are represented exactly once in
`p341_theorem_policy.csv`. The table records theorem role, theorem class, direct
row coverage, zero-direct-row marker status, and digest-policy implication.

Digest policy: `p341_digest_policy.csv` contains 252 records: 9 P296 manifest
digest entries and 243 row-level predecessor path references. All 9
manifest-listed local paths match their expected SHA256 values and match the
P332 digest coverage table. The row-level predecessor accounting is 242
`predecessor_digest_absent_from_manifest` records and 1
`predecessor_path_missing_local` record; both statuses are fail-closed
reproducibility metadata, not factoring support.

## Policy States

The artifact defines the required states:
`manifest_digest_matched`, `manifest_digest_mismatched`,
`manifest_digest_absent_path`, `predecessor_digest_absent_from_manifest`,
`predecessor_path_missing_local`, and `not_public_claim_support`.

## Claim Boundary

The supported claim is limited to finite local P279/P296/P307/P332/P341 CFRAC
artifact metadata. It does not assert continued-fraction search, relation
generation, dependency solving, factor recovery, asymptotic speed-up,
Coppersmith/lattice/GNFS progress, GPU or remote-compute relevance, paid API
use, private credentials, bounties, leaderboards, routine tuning, or practical
RSA breakage.

## Limitations

Missing row-level predecessor manifest digests are not mathematical
contradictions. They are fail-closed reproducibility gaps. One predecessor path
string listed by P296 is not a local filesystem path as written, and is
therefore recorded as `predecessor_path_missing_local`.

## Recommendation

Close as appendix evidence after manager review, with one exact follow-up only
if desired: decide whether a future packaging problem should add row-level
predecessor evidence digests to the P296/P341 manifest surface.
