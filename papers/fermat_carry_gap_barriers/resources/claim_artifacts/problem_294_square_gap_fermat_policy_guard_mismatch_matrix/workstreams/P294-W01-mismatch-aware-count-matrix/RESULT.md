# P294-W01 Result

## Status

Pass. The W01 generator/verifier is
`p294_w01_mismatch_matrix.py`; it uses only Python standard-library parsing of
retained JSON, CSV, and text artifacts and does not import or execute P230,
P259, or P269 replay code.

## Commands Run

- `python3 problem_294_square_gap_fermat_policy_guard_mismatch_matrix/workstreams/P294-W01-mismatch-aware-count-matrix/p294_w01_mismatch_matrix.py --self-test`
- `python3 problem_294_square_gap_fermat_policy_guard_mismatch_matrix/workstreams/P294-W01-mismatch-aware-count-matrix/p294_w01_mismatch_matrix.py --self-test --update-manifest`
- `python3 -m json.tool problem_294_square_gap_fermat_policy_guard_mismatch_matrix/workstreams/P294-W01-mismatch-aware-count-matrix/p294_w01_mismatch_aware_report.json >/dev/null`
- `python3 -m json.tool problem_294_square_gap_fermat_policy_guard_mismatch_matrix/artifacts/manifest.json >/dev/null`

## Artifacts

- `p294_w01_mismatch_matrix.py`
- `p294_w01_mismatch_aware_report.json`
- `p294_w01_p230_p259_matrix.csv`
- `RESULT.md`
- `../../artifacts/manifest.json`

## Row Coverage

- P230 mutation rows parsed: 126.
- P259 mapped rows parsed: 11,891.
- P259 rows sourced from P230: 126.
- P230/P259 joined rows emitted: 126.
- Unmapped P230 ids: 0.
- Extra P259 P230 ids: 0.
- Joined label, verdict, and permission mismatches: 0.
- P269 count-matrix rows parsed and reconciled: 40.

## Count Reconciliation

The report reproduces P230 mutation-label counts, original-label counts,
retained endpoint-evidence counts, mutation verdict counts, and zero-promotion
guard counters. It also reproduces P259 constructor counts, permission counts,
source counts, positive-evidence counts, and the zero recomputed promotion
checks recorded by P269. The direct P269 count-matrix parse matches the P269
JSON sections for P259 constructors, P259 permissions, positive evidence, P259
sources, P230 label families, and P230 retained endpoint-evidence families.

## Matrix Classification Counts

- `allowed_retained_exact_square`: 10.
- `allowed_retained_direct_divisibility`: 10.
- `allowed_retained_endpoint_payload`: 8.
- `denied_policy_or_balance_bookkeeping`: 30.
- `denied_source_only`: 20.
- `denied_payload_deleted`: 28.
- `denied_aggregate_or_under_specified`: 0.
- `denied_unsupported_square_gap_claim`: 9.
- `fail_closed_row`: 11.
- `fail_closed_manifest_digest_mismatch`: 0 row-level entries; represented as
  the explicit provenance gate section in the JSON report and manifest.

Evidence-class counts are 28 endpoint-factor-evidence rows, 87 nonendpoint
denied rows, and 11 fail-closed rows. The verifier records zero forbidden
endpoint-evidence promotions and zero allowed endpoint-evidence classification
failures.

## Mismatch Status

The P269 P259-report manifest digest gate is preserved as:

- path:
  `problem_259_square_gap_fermat_policy_mutation_lean_guard/workstreams/P259-W01-square-gap-fermat-policy-mutation-lean-guard/p259_w01_policy_guard_report.json`
- expected SHA256:
  `e7e3b283d5a43c57d41c2ca486b08ebc3e804f6867684d2469d4cd4bc210c678`
- actual SHA256:
  `e00b2417129388767bc0221df9cf81db7f70d4b4a84a09991f6d47af8d09184b`
- status: `mismatch`
- classification: `fail_closed_manifest_digest_mismatch`

This mismatch is a fail-closed provenance blocker, not endpoint factor
evidence.

## Claim Boundary

The supported claim is finite and local to named retained P230/P259/P269
square-gap/Fermat policy-guard artifacts and the P294 W01 report/table. It does
not assert factor recovery, new square-gap discovery, public-N factoring,
asymptotic speed-up, Coppersmith/lattice/GNFS progress, GPU or remote-compute
relevance, paid API use, private credentials, bounties, leaderboard results,
routine tuning, or practical RSA breakage.

## Paper Effect And Recommendation

This adds appendix-ready mixed replay/provenance evidence: it strengthens the
barrier claim that policy, balance, source, payload-deleted,
aggregate/under-specified, unsupported, and endpoint-rounding-only rows are not
endpoint factor evidence, while preserving the exact P269 digest mismatch as a
named blocker. Manager-ready recommendation: continue with a manager review and
either use W01 as appendix material or draft a short paper-facing matrix
section; do not close over the digest mismatch as clean provenance.
