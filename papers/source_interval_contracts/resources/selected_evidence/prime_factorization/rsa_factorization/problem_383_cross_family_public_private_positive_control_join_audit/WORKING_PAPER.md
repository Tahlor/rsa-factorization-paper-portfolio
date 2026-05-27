# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Scope Note

P383 is limited to a finite, CPU-local bookkeeping barrier around named local
predecessor artifacts. It should not describe a new factoring method, endpoint
discovery mechanism, factor witness, Coppersmith/lattice/GNFS improvement, or
practical RSA break. The expected contribution, if W01 passes, is an appendix
audit showing that public/private source tags and explicit source-family keys
prevent inherited positive controls from being promoted into unsupported public
factoring evidence.

## W01 Result

The W01 audit report
`workstreams/P383-W01-public-private-positive-control-join-audit/p383_public_private_positive_control_join_audit_report.json`
and CSV table
`workstreams/P383-W01-public-private-positive-control-join-audit/p383_public_private_positive_control_join_audit.csv`
support a bounded appendix claim over named local artifacts only. The audit has
143 rows: 101 P376 ledger rows plus 42 P377/P360 source-union mutation rows. It
reports duplicate positive-control identity keys=0, unsupported promotion rows=0,
inferred cross-family identities=0, public payload ids exactly `mut_006`,
`mut_017`, and `mut_028`, P314 allowed=3 and denied=39, missing source-family
keys=0, and unsupported public-search promotions=0. P330 ambiguous attachments
and fail-closed missing attachments are conserved as fail-closed counters, not
promoted joins.

## W02 Independent Replay

W02 replayed the W01 CSV/report/manifest counters with an independent
standard-library script and compared them against the named predecessor
reports/CSVs. The self-test passed with 113 drift checks passed and 0 failed.
It recomputed W01 rows=143, P376 rows=101, source-union rows=42, public payload
ids exactly `mut_006`, `mut_017`, and `mut_028`, P314 allowed=3 and denied=39,
duplicate positive-control identity keys=0, unsupported promotion rows=0,
inferred cross-family identity rows=0, missing source-family keys=0,
missing/incompatible source-union joins=0, P330 ambiguous attachments=8, and
P330 fail-closed missing attachments=104.

The W02 reviewer-risk table identifies inherited positive-control rows,
supplied/private source-union rows, public payload rows, ambiguous attachments,
missing attachments, and unsupported public-search promotions as separate risk
classes with explicit fail-closed rules. This supports an appendix/barrier
presentation only: ambiguous or missing publication-spine attachments remain
fail-closed, denied/private source-union rows remain non-public, and the three
public payload mutation ids are not factor evidence.
