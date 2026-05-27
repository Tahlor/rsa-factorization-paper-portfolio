# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## W01 Row-Level Endpoint Audit

`P187-W01-row-level-endpoint-audit` replays the named P111, P174, and P179 local
reports into one closed endpoint-evidence vocabulary. The generated report
covers 405 P111 variants, 33 retained P174 rows, and 2,534 retained P179 rows or
aggregate-only units. Its guard counters record zero silent drops, zero invented
aggregate joins, zero non-endpoint promotions, and zero inherited drift.

Bounded claim: within these finite local artifacts, endpoint rows are exactly
the rows carrying retained exact first-success, exact square-witness, or
retained factor-payload evidence. Public-window-only, rounding-policy-only,
balance-only, source-only, residue-density-only, unsupported, and unjoined rows
are non-endpoints or fail-closed. This does not assert public-N factor recovery,
a public close-prime detector, practical RSA breakage, asymptotic speed-up, or
any Coppersmith/lattice/GNFS improvement.

## W02 Independent Verification

`P187-W02-row-table-independent-verifier` independently checks the W01 JSON
report, compact Markdown table, manifest digests, and predecessor JSON
count/digest assumptions without importing the W01 replay script. The verifier
reports zero failures over 2,972 normalized rows, eight W01 hash paths, and the
endpoint-policy promotion counters for non-endpoint, aggregate-only, and
unjoined fail-closed rows.
