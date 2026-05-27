# P345-W01 Manifest-Policy Bridge Result

Status: `passed`

## Commands

- `python3 problem_345_square_gap_digest_mismatch_manifest_policy_bridge/workstreams/P345-W01-manifest-policy-bridge/p345_w01_manifest_policy_bridge.py --self-test`
- `python3 problem_345_square_gap_digest_mismatch_manifest_policy_bridge/workstreams/P345-W01-manifest-policy-bridge/p345_w01_manifest_policy_bridge.py --self-test --update-manifest`
- `python3 -m json.tool problem_345_square_gap_digest_mismatch_manifest_policy_bridge/workstreams/P345-W01-manifest-policy-bridge/p345_w01_manifest_policy_bridge_report.json >/dev/null`
- `python3 -m json.tool problem_345_square_gap_digest_mismatch_manifest_policy_bridge/artifacts/manifest.json >/dev/null`

## Source Coverage

The bridge uses P324's companion CSV as the 126-row spine and joins every row to
P294 by `(mutation_id, p259_row_id)`. It verifies P324 status/self-test/counts,
P324 Lean status `checked`, P310 expected and recomputed counts plus row
summaries, P294 matrix counts and promotion checks, and P269's
`fail_closed_on_precise_mismatch` recommendation.

## Bridge Summary

- matrix rows: 126
- retained endpoint rows: 28
- fail-closed rows: 11
- non-endpoint denied rows: 87
- forbidden endpoint-evidence promotions: 0
- row policy decisions: `{"deny_fail_closed_row": 11, "deny_nonendpoint": 87, "retain_endpoint_direct_divisibility": 10, "retain_endpoint_exact_square": 10, "retain_endpoint_payload": 8}`

## Digest Mismatch Status

The P259 report digest gate is preserved exactly: expected
`e7e3b283d5a43c57d41c2ca486b08ebc3e804f6867684d2469d4cd4bc210c678`, actual/current
`e00b2417129388767bc0221df9cf81db7f70d4b4a84a09991f6d47af8d09184b`, status `mismatch`, classification
`fail_closed_manifest_digest_mismatch`. P345 records this as
`deny_stale_manifest_digest`, a provenance blocker, not endpoint factor
evidence.

## Claim Boundary

The artifact supports only a finite local manifest-policy bridge over retained
square-gap/Fermat policy-guard rows and predecessor reports. It does not assert
factor recovery, new square-gap discovery, public-N factoring, asymptotic
speed-up, Coppersmith/lattice/GNFS progress, GPU or remote-compute relevance,
paid API use, private credentials, bounties, leaderboards, routine tuning, or
practical RSA breakage.

## Lean

No P345 Lean file was emitted for W01. P324's predecessor Lean status was
verified as `checked`.

## Recommendation

Publish as appendix/footnote material, or continue with one named proof
refinement: a Std-only P345 finite policy skeleton proving that
`deny_stale_manifest_digest` cannot imply endpoint permission.
