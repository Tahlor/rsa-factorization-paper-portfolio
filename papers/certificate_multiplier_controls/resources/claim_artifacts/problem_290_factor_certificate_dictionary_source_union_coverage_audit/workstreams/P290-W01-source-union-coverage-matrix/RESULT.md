# P290 W01 Result: Source-Union Coverage Matrix

Status: passed.

## Commands Run

- `python3 -m py_compile problem_290_factor_certificate_dictionary_source_union_coverage_audit/workstreams/P290-W01-source-union-coverage-matrix/p290_source_union_coverage_verifier.py`
- `python3 problem_290_factor_certificate_dictionary_source_union_coverage_audit/workstreams/P290-W01-source-union-coverage-matrix/p290_source_union_coverage_verifier.py --self-test`

## Artifacts

- Verifier: `p290_source_union_coverage_verifier.py`
- Report: `p290_source_union_coverage_report.json`
- Matrix: `p290_source_union_coverage_matrix.csv`

The verifier is standard-library Python and parses the retained P216, P236,
P247, and P272 CSV/JSON artifacts directly. It does not import predecessor
builders and does not generate source rows, factors, certificates, residues,
joins, or endpoint evidence.

## Source Facts Reproduced

- P216: 42 mutation rows; verdict counts are 3 `public_discovery`, 3
  `rejected_endpoint_payload_missing`, 6 `rejected_private_seeded_only`, 27
  `rejected_schema_invalid`, and 3
  `rejected_unsupported_public_claim`; all P216 guard totals are zero.
- P236: buckets `P236-W01:bucket:0144` through `P236-W01:bucket:0148`
  are present exactly once.
- P247: 48 dictionary rows representing 8,005 source rows; row-level
  permission counts are 9 `allow_retained_positive_endpoint_evidence` and 39
  `deny_no_retained_positive_endpoint_evidence`; no P247 report failures or
  missing P236 alignments are present.
- P272: 47 source-union records, split into 42 row records and five bucket
  records; guard verdict counts are 4 `allowed` and 43 `denied`; P272 guard
  counters checked by W01 are zero.

## Coverage Counters

All success counters are zero:

- `unmapped_p216_labels`
- `unmapped_p236_buckets`
- `unmapped_p247_certificate_relevant_labels`
- `unsupported_public_discovery_promotions`
- `p272_rows_without_accepted_or_denied_coverage`
- `p272_verdict_mismatches`
- `invented_source_paths`
- `invented_joins`
- `source_digest_mismatches`

## Matrix Coverage

The CSV matrix has four sections:

- `p272_source_union_records`: 47 rows, each with explicit
  `accepted_or_denied` coverage equal to the P272 actual guard verdict.
- `p216_certificate_mutation_labels`: 42 rows, each mapped by mutation id to
  exactly one P272 row record with matching P216 final verdict.
- `p236_p216_constructor_buckets`: five rows, each expected P236 P216 bucket
  mapped to exactly one P272 bucket record.
- `p247_endpoint_dictionary_rows`: 48 rows, all classified. The verifier marks
  18 rows as safely aligned to P272 constructors and 30 rows as fail-closed or
  non-applicable using explicit reasons: `source_only_dictionary_row`,
  `blocker_only_dictionary_row`, or `no_p272_certificate_constructor`.

## Digest Status

The report recomputes SHA256 digests for all source inputs used. Where P272
published predecessor digests for P216 and P236 inputs, recomputed digests
match. Manifest refresh records source and output digests.

## Claim Boundary

This result supports only a finite local coverage-audit claim over named P216,
P236, P247, and P272 retained artifacts. It does not claim factor recovery, new
certificate discovery, public leakage, relation generation,
Coppersmith/lattice/GNFS progress, asymptotic speed-up, GPU or remote-compute
relevance, paid API use, private credentials, bounties, leaderboard results,
routine tuning, or practical RSA breakage.

## Paper Effect

The artifact reduces reviewer risk for appendix or section material by showing
that factor-certificate and endpoint-dictionary labels are either mapped to the
closed source-union guard surface or denied/non-applicable with explicit
fail-closed reasons. Manager recommendation: treat W01 as appendix/section
coverage evidence and decide whether to close P290 after publication-triage
review.
