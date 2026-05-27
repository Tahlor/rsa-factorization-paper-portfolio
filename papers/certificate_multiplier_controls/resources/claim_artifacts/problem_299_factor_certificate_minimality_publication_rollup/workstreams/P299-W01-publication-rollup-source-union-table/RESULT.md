# P299-W01 Result

Status: passed.

## Commands

- `python3 problem_299_factor_certificate_minimality_publication_rollup/workstreams/P299-W01-publication-rollup-source-union-table/p299_publication_rollup_source_union_verifier.py --self-test`

## Source Coverage

The verifier parses the named local P285, P272, and P290 JSON/CSV artifacts and
uses the 42 P285 mutation ids as the row spine. P272 and P290 bucket records are
summarized only as predecessor counts and are not counted as P285 mutation rows.

Inputs checked:

- P285 report/table: passed, 42 rows.
- P272 report/table/Lean path: passed, 47 mapping records, 42 row records, 5 bucket records.
- P290 report/matrix: passed, 47 P272 records, 42 P216 mutation labels, 48 P247 dictionary rows, 5 P236 buckets.

## Row Coverage

The rollup table contains exactly 42 rows, one per P285 mutation id. The join
has zero missing P272 ids, zero extra P272 row ids, zero missing P290 ids, zero
extra P290 row ids, zero P272/P290 verdict mismatches, zero constructor
mismatches, zero fail-closed reason mismatches, and zero evidence-path
mismatches.

## Counts

P285 class counts preserved:

- `schema_invalid_or_malformed_control=27`
- `private_control_only=6`
- `payload_deleted_control=3`
- `unsupported_certificate_claim=3`
- `positive_control_retained_payload=3`

P285 publication rollup counts preserved:

- `not_public_factor_evidence=39`
- `public_certificate_payload=3`

Joined 42-row spine counts:

- P272 guard verdicts: `allowed=3`, `denied=39`.
- P290 accepted/denied status: `allowed=3`, `denied=39`.
- P290 coverage reason: `p272_actual_guard_verdict=42`.

Promotion and drift counters:

- P285 promotion counters: all zero.
- Unsupported/control promotions to public factor evidence in P299 rollup: zero.
- Promoted-to-public-factor-evidence rows: zero.
- Missing/extra join ids, invented path checks, and P272/P290 disagreements: all zero.

## Manifest

`artifacts/manifest.json` is updated by:

- `python3 problem_299_factor_certificate_minimality_publication_rollup/workstreams/P299-W01-publication-rollup-source-union-table/p299_publication_rollup_source_union_verifier.py --self-test --update-manifest`

The manifest records W01 input paths/digests, output paths, represented row
counts, P285 class/publication counts, joined P272/P290 counts, zero-drift
counters, self-test status, and the duplicate/supersession assessment.

## Claim Boundary

This result is a finite CPU-local rollup over the named P285/P272/P290
factor-certificate artifacts only. It does not assert new certificate
generation, public-N factor recovery, leaked or hidden source discovery,
Coppersmith/lattice/GNFS progress, asymptotic speed-up, GPU or remote-compute
relevance, paid API use, private credentials, bounties, leaderboards, or
practical RSA breakage.

## Duplicate Or Supersession Finding

Not a duplicate of P290. P290 supplies source-union/dictionary coverage, but it
does not carry P285 minimality classes or P285 publication-rollup buckets in a
joined P285 row spine. P299 adds the bounded publication-facing rollup table
over the same local predecessor artifacts.

Manager-ready recommendation: continue as appendix or section material unless
the manager decides this bounded rollup is sufficient to close P299.
