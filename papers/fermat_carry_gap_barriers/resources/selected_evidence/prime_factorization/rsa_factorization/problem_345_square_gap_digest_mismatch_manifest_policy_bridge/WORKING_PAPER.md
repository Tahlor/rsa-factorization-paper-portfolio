# Working Paper

## Draft Position

This closed track treats digest mismatch as a manifest-policy boundary inside the
finite square-gap/Fermat endpoint-permission chain. The expected paper use is an
appendix or footnote explaining that stale predecessor evidence is quarantined
as a reproducibility failure and is not promoted to endpoint factor evidence.

## Evidence Status

P345-W01 is now verified as empirical/replay evidence. The deterministic
builder uses P324's companion CSV as the 126-row spine and joins all rows to
P294 by `(mutation_id, p259_row_id)`. It verifies P324 status/self-test/counts
and checked predecessor Lean status, P310 expected/recomputed counts and row
summaries, P294 matrix counts and promotion checks, P269's
`fail_closed_on_precise_mismatch` recommendation, and P259 report digest
recomputation.

The bridge preserves the row partition: 28 retained endpoint rows, 11
fail-closed rows, 87 non-endpoint denied rows, and zero forbidden
endpoint-evidence promotions. Row policy decisions are 10
`retain_endpoint_exact_square`, 10 `retain_endpoint_direct_divisibility`, 8
`retain_endpoint_payload`, 11 `deny_fail_closed_row`, and 87
`deny_nonendpoint`.

The P259 report digest mismatch is preserved exactly as stale provenance:
expected SHA256
`e7e3b283d5a43c57d41c2ca486b08ebc3e804f6867684d2469d4cd4bc210c678`,
actual/current SHA256
`e00b2417129388767bc0221df9cf81db7f70d4b4a84a09991f6d47af8d09184b`, status
`mismatch`, classification `fail_closed_manifest_digest_mismatch`, with P345
digest policy decision `deny_stale_manifest_digest`.

This is not a factor recovery claim and does not assert new square-gap
discovery, public-N factoring, asymptotic speed-up, Coppersmith/lattice/GNFS
progress, GPU or remote-compute relevance, paid API use, private credentials,
bounties, leaderboards, routine tuning, or practical RSA breakage.

## Closure

Manager review on 2026-05-24 closed P345 as goal achieved. The replay artifact
meets the finite success metric and is ready for appendix/footnote use. Further
work would be optional proof-surface packaging rather than new evidence for
this route.
