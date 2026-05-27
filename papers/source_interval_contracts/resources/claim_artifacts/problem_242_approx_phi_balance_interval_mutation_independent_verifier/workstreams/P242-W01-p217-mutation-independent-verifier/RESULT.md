# P242-W01 Result

Status: passed.

Manifest status: P242 `artifacts/manifest.json` was updated by `--self-test
--update-manifest` and records `self_test_status: passed`, digest status
`passed`, predecessor coverage status `passed`, and `blocker: null`.

## Commands

- `python3 problem_242_approx_phi_balance_interval_mutation_independent_verifier/workstreams/P242-W01-p217-mutation-independent-verifier/p242_p217_independent_verifier.py --self-test`
- `python3 problem_242_approx_phi_balance_interval_mutation_independent_verifier/workstreams/P242-W01-p217-mutation-independent-verifier/p242_p217_independent_verifier.py --self-test --update-manifest`
- `python3 -m json.tool problem_242_approx_phi_balance_interval_mutation_independent_verifier/workstreams/P242-W01-p217-mutation-independent-verifier/p242_p217_independent_verification_report.json >/dev/null`
- `python3 -m json.tool problem_242_approx_phi_balance_interval_mutation_independent_verifier/artifacts/manifest.json >/dev/null`

## Artifact

- Verifier: `p242_p217_independent_verifier.py`
- JSON report: `p242_p217_independent_verification_report.json`
- Row classification table: `p242_p217_row_classification_table.csv`

## Independent Method Note

The verifier uses only Python standard-library JSON/CSV parsing, counters, and
SHA256 hashing. It does not import, invoke, copy, or adapt P217's mutation
implementation. The P217 replay script is hashed only as an opaque file for
manifest coverage.

## Checks Performed

- Parsed P217 JSON report and CSV mutation table and compared the 45 row ids,
  source problems, work orders, source row ids, constructors, predecessor
  verdicts, mutation labels, endpoint permissions, deleted/retained fields,
  retained evidence, guard reasons, inherited drift statuses, and evidence paths
  row-for-row.
- Recomputed the exact source-family counts: P129=13, P153=6, P167=9, P191=10,
  P203=7.
- Recomputed the exact mutation-label counts:
  approximate_phi_positive_width=11, approximate_phi_singleton=4,
  balance_ratio_source_only=7, direct_divisibility=5,
  endpoint_payload_present=5, fermat_context_only=4,
  missing_singleton_or_payload=5, provenance_only=1,
  source_provenance_present=1, unsupported_phi_balance_endpoint=2.
- Recomputed endpoint permission counts: false=30, true=15.
- Recomputed all requested forbidden-promotion counters as zero, including no
  inherited drift and no silent row drops.
- Recomputed SHA256 digests for the five P217 predecessor inputs declared in
  P217's report and manifest, and for P217's replay script, JSON report,
  mutation table, and result note.
- Recomputed predecessor coverage summaries from retained predecessor fields for
  P129, P153, P167, and P191; checked P203 against its retained top-level
  constructor, verdict, guard, predecessor-coverage, and self-test fields.

## Reviewer Classification Summary

- width_positive: 11
- source_or_balance_only: 11
- singleton_endpoint: 9
- endpoint_payload_present: 5
- payload_deleted: 5
- provenance_only: 2
- unsupported_interval_claim: 2

Mapping is explicit in the JSON report:
`approximate_phi_positive_width -> width_positive`,
`approximate_phi_singleton/direct_divisibility -> singleton_endpoint`,
`balance_ratio_source_only/fermat_context_only -> source_or_balance_only`,
`missing_singleton_or_payload -> payload_deleted`,
`provenance_only/source_provenance_present -> provenance_only`,
`unsupported_phi_balance_endpoint -> unsupported_interval_claim`, and
`endpoint_payload_present -> endpoint_payload_present`.

## Retained-Field Limitation

P203 does not retain one mapping row per aggregate predecessor row. P242 verifies
P217's recorded P203 coverage against P203 top-level constructor, verdict,
guard, predecessor-coverage, and self-test fields rather than recomputing those
totals from P203 `mapping_rows`.

## Claim Boundary

This artifact supports only finite verification of retained local P217
JSON/CSV rows, P217 manifest digests, and named P129/P153/P167/P191/P203
predecessor coverage fields. It does not assert hidden phi leakage, new interval
generation, public-N factor recovery, source discovery, Coppersmith/lattice/GNFS
progress, asymptotic speed-up, GPU or remote compute relevance, paid API use,
private credentials, bounties, leaderboard results, routine tuning, or practical
RSA breakage.

## Manager Recommendation

Promote a bounded verification claim in P242 and use this artifact as appendix
evidence reducing reviewer risk for P217. The next manager turn should decide
whether this is sufficient for an appendix/section result or whether a small
writeup polish task is still worthwhile.
