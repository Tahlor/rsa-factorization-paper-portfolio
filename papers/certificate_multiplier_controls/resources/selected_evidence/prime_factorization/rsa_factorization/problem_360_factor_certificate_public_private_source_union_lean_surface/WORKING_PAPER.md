# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Current Draft Position

The paper contribution is a formal boundary, not a factoring algorithm. W01
supports a finite Lean-checked surface over 42 named factor-certificate mutation
rows: only mut_006, mut_017, and mut_028 are public payload rows, while the
remaining 39 rows are denied or fail-closed. This should be framed as an
overclaim-prevention appendix/section for RSA factor-certificate evidence.

## W01 Evidence Paragraph

The P360 source-union surface replays the P343 crosswalk directly from its JSON
report and CSV. The replay preserves the P314 allowed=3/denied=39 split and
emits one compact row per mutation id. The companion Lean file defines the
closed 42-id surface and proves that public payload permission implies one of
the three named public payload ids, `mut_006`, `mut_017`, or `mut_028`. The
artifact does not validate the upstream CSV join inside Lean; that row-source
link is covered by deterministic replay plus manifest digests.

## Manager Closure Position

The route is complete as section/appendix material. Manager verification reran
the Lean check, the replay self-test, the forbidden Lean-token scan, and JSON
validations. No follow-up solver order is opened because the remaining work is
paper packaging, not new RSA-factorization evidence.
