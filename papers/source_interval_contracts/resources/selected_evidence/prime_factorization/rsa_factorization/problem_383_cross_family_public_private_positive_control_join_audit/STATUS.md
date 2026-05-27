# Status

Current State: active with W01 complete and W02 complete. The deterministic
CPU-local P383 join audit passed on 2026-05-24, and W02 independently replayed
the W01 CSV/report/manifest counters against the named predecessor artifacts.

Latest Evidence: `workstreams/P383-W01-public-private-positive-control-join-audit/`
contains the verifier, JSON report, compact CSV audit table, Markdown summary,
and `RESULT.md`. The self-test with `--update-manifest` passed and updated
`artifacts/manifest.json`.

W02 Evidence:
`workstreams/P383-W02-independent-join-replay-review/` contains an independent
standard-library replay script, JSON summary, reviewer-risk table, and
`RESULT.md`. The W02 self-test with `--update-manifest` passed with 113 drift
checks passed and 0 failed, and updated `artifacts/manifest.json`.

Observed W01 guard totals: audit rows=143, consisting of 101 P376 ledger rows
and 42 P377/P360 source-union mutation rows; duplicate positive-control identity
keys=0; unsupported promotion rows=0; inferred cross-family identities=0; public
payload ids exactly `mut_006`, `mut_017`, and `mut_028`; P314 allowed=3 and
denied=39; missing source-family keys=0; unsupported public-search promotions=0.
P330 fail-closed counters are conserved as ambiguous attachments=8 and missing
attachments=104.

Observed W02 replay totals: W02 recomputed the same W01 rows=143, P376 rows=101,
source-union rows=42, public payload ids exactly `mut_006`, `mut_017`, and
`mut_028`, P314 allowed=3 and denied=39, duplicate positive-control identity
keys=0, unsupported promotion rows=0, inferred cross-family identity rows=0,
missing source-family keys=0, missing/incompatible source-union joins=0, P330
ambiguous attachments=8, and P330 fail-closed missing attachments=104.

Claim Boundary: finite source-path-backed bookkeeping over named local
P376/P377/P360/P319/P330 artifacts only. No endpoint discovery, factor recovery,
public factoring method, relation generation, Coppersmith/lattice/GNFS progress,
or practical RSA break is claimed.

Next Action: manager review. If no additional reviewer gap is identified, treat
P383 as appendix-ready bounded barrier material rather than a broader factoring
route.

Blocker: none recorded.
