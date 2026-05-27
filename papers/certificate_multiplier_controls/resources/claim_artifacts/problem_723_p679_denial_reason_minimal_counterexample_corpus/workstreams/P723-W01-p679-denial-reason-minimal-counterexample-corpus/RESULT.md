# P723-W01 Result

Status: complete.

## Artifact

Built the CPU-local P679 denial-reason minimal counterexample corpus for
nonaccepted P679 family-boundary rows.

Outputs:

- `report.json`
- `p679_minimal_denial_rows.csv`
- `P679DenialReasonMinimalCounterexamples.lean`
- `build_p679_denial_minimizer.py`

## Predicate

The denial predicate was defined before representative selection. A row is in
scope exactly when its P679 verdict is not
`accepted_retained_positive_p011_witness`. Classification uses only row-local
P679 fields and groups rows by family, row role, denial reason, retained witness
status, product/certificate status, source provenance status, row identity
status, P664 bridge status, P011 witness status, and no-inference guard.

P664 bridge-only rows, summary rows, mutation rows, negative/blocker rows,
theorem labels, graph adjacency, filenames, hashes, row order, aggregate
counts, schema labels, predecessor prose, and paper-lane proximity are treated
as non-evidence for P011 promotion.

## Counters

- `normalized_p679_rows`: 2761
- `denied_row_count`: 2625
- `accepted_retained_positive_rows`: 136
- `p664_bridge_link_only_row_count`: 160
- `summary_negative_or_blocker_count`: 2465
- `raw_denial_reason_classes`: 464
- `denial_reason_classes`: 12
- `full_denial_group_count`: 1711
- `family_count`: 7
- `minimal_counterexample_rows`: 80
- `p011_validator_acceptance_count_for_denials`: 0
- all invented, inferred, promoted, label, adjacency, aggregate,
  filename/hash/row-order, and schema-label acceptance counters: 0
- all solver/search/execution counters: 0
- `unsupported_factor_claims`: 0
- `missing_input_count`: 0
- `unparsable_input_count`: 0

## Validation

Commands run:

```sh
python3 problem_723_p679_denial_reason_minimal_counterexample_corpus/workstreams/P723-W01-p679-denial-reason-minimal-counterexample-corpus/build_p679_denial_minimizer.py --p679-report problem_679_family_boundary_p011_factor_certificate_witness_checker/workstreams/P679-W01-family-boundary-p011-witness-checker/report.json --p679-rows problem_679_family_boundary_p011_factor_certificate_witness_checker/workstreams/P679-W01-family-boundary-p011-witness-checker/p011_witness_rows.csv --p643-report problem_643_retained_certificate_minimal_field_schema/workstreams/P643-W01-retained-certificate-minimal-field-schema/report.json --p011-validator problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W02-certificate-format-spec/validate_certificates.py --p722-problem problem_722_p679_accepted_witness_validator_replay_manifest/PROBLEM.yaml --out-json problem_723_p679_denial_reason_minimal_counterexample_corpus/workstreams/P723-W01-p679-denial-reason-minimal-counterexample-corpus/report.json --out-csv problem_723_p679_denial_reason_minimal_counterexample_corpus/workstreams/P723-W01-p679-denial-reason-minimal-counterexample-corpus/p679_minimal_denial_rows.csv --out-lean problem_723_p679_denial_reason_minimal_counterexample_corpus/workstreams/P723-W01-p679-denial-reason-minimal-counterexample-corpus/P679DenialReasonMinimalCounterexamples.lean
python3 -m json.tool problem_723_p679_denial_reason_minimal_counterexample_corpus/workstreams/P723-W01-p679-denial-reason-minimal-counterexample-corpus/report.json >/tmp/p723_p679_denial_minimizer_report_check.json
python3 -c "import csv; path='problem_723_p679_denial_reason_minimal_counterexample_corpus/workstreams/P723-W01-p679-denial-reason-minimal-counterexample-corpus/p679_minimal_denial_rows.csv'; f=open(path, newline=''); reader=csv.DictReader(f); rows=list(reader); f.close(); assert reader.fieldnames, f'{path}: missing header'; assert rows, f'{path}: empty CSV'"
lean problem_723_p679_denial_reason_minimal_counterexample_corpus/workstreams/P723-W01-p679-denial-reason-minimal-counterexample-corpus/P679DenialReasonMinimalCounterexamples.lean
rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" problem_723_p679_denial_reason_minimal_counterexample_corpus/workstreams/P723-W01-p679-denial-reason-minimal-counterexample-corpus || true
```

## Claim Boundary

The artifact verifies a finite denial minimization over existing toy
RSA-semiprime P679 and P011 artifacts only. It does not claim factor discovery,
certificate discovery, leakage discovery, Coppersmith/lattice/GNFS execution,
GPU/remote compute, paid/private resources, or a practical RSA break.
