# P741-W01 Result

Status: pass.

## Artifact

Built `report.json`, `two_donor_family_pair_rows.csv`,
`two_donor_exception_rows.csv`, and `P679TwoDonorMixedPackageGraft.lean` from
the named P722, P723, P730, and P732 row/report inputs, with P735-P740 reports
checked only as duplicate-sensitive controls.

The two-donor mixed-package predicate was defined before counts were generated:
accepted-recipient tests keep one accepted P732 recipient identity fixed while
borrowing source provenance from one accepted donor row and witness/payload
fields from a different accepted donor row; source donor, payload donor, and
accepted recipient are pairwise distinct. Denied-recipient tests keep one P723
denied recipient identity fixed while borrowing source and payload from two
distinct accepted donors. Borrowed fields are mutation inputs only.

## Counters

- `accepted_source_donors=240`
- `accepted_payload_donors=240`
- `accepted_recipients=240`
- `p723_denied_recipients=80`
- `accepted_pairwise_distinct_mixed_grafts=13651680`
- `denied_two_donor_mixed_grafts=4588800`
- `total_mixed_grafts_streamed=18240480`
- `donor_family_pair_count=1296`
- `family_pair_exception_rows=0`
- `mixed_graft_admission_count=0`
- `p011_validator_acceptance_after_mixed_graft_count=0`
- `invented_source_or_payload_field_count=0`
- `inferred_row_identity_count=0`
- `same_donor_full_package_rows_replayed=0`
- `single_component_swap_rows_replayed=0`
- `predecessor_rows_promoted_as_new_factor_evidence=0`
- all solver/search/Coppersmith/lattice/GNFS/remote/GPU counters are `0`
- `unsupported_factor_claims=0`
- `missing_input_count=0`
- `unparsable_input_count=0`

## Commands Run

```text
python3 problem_741_p679_two_donor_mixed_package_graft_falsifier/workstreams/P741-W01-p679-two-donor-mixed-package-graft-falsifier/build_p679_two_donor_mixed_package_graft.py --p722-report problem_722_p679_accepted_witness_validator_replay_manifest/workstreams/P722-W01-p679-accepted-witness-validator-replay/report.json --p722-rows problem_722_p679_accepted_witness_validator_replay_manifest/workstreams/P722-W01-p679-accepted-witness-validator-replay/p679_validator_replay_rows.csv --p723-report problem_723_p679_denial_reason_minimal_counterexample_corpus/workstreams/P723-W01-p679-denial-reason-minimal-counterexample-corpus/report.json --p723-rows problem_723_p679_denial_reason_minimal_counterexample_corpus/workstreams/P723-W01-p679-denial-reason-minimal-counterexample-corpus/p679_minimal_denial_rows.csv --p730-report problem_730_p679_family_adapter_extension_partition/workstreams/P730-W01-p679-family-adapter-extension-partition/report.json --p730-rows problem_730_p679_family_adapter_extension_partition/workstreams/P730-W01-p679-family-adapter-extension-partition/extension_partition_rows.csv --p732-report problem_732_p679_original_extension_certificate_admission_surface/workstreams/P732-W01-p679-original-extension-certificate-admission-surface/report.json --p732-rows problem_732_p679_original_extension_certificate_admission_surface/workstreams/P732-W01-p679-original-extension-certificate-admission-surface/p679_admission_surface_rows.csv --p735-report problem_735_p679_denied_source_splice_nonpromotion_falsifier/workstreams/P735-W01-p679-denied-source-splice-nonpromotion-falsifier/report.json --p736-report problem_736_p679_accepted_source_swap_nonpromotion_falsifier/workstreams/P736-W01-p679-accepted-source-swap-nonpromotion-falsifier/report.json --p737-report problem_737_p679_accepted_payload_swap_nonpromotion_falsifier/workstreams/P737-W01-p679-accepted-payload-swap-nonpromotion-falsifier/report.json --p738-report problem_738_p679_denied_payload_splice_nonpromotion_falsifier/workstreams/P738-W01-p679-denied-payload-splice-nonpromotion-falsifier/report.json --p739-report problem_739_p679_denied_full_package_graft_nonpromotion_falsifier/workstreams/P739-W01-p679-denied-full-package-graft-nonpromotion-falsifier/report.json --p740-report problem_740_p679_accepted_full_package_graft_identity_falsifier/workstreams/P740-W01-p679-accepted-full-package-graft-identity-falsifier/report.json --out-json problem_741_p679_two_donor_mixed_package_graft_falsifier/workstreams/P741-W01-p679-two-donor-mixed-package-graft-falsifier/report.json --out-family-csv problem_741_p679_two_donor_mixed_package_graft_falsifier/workstreams/P741-W01-p679-two-donor-mixed-package-graft-falsifier/two_donor_family_pair_rows.csv --out-exception-csv problem_741_p679_two_donor_mixed_package_graft_falsifier/workstreams/P741-W01-p679-two-donor-mixed-package-graft-falsifier/two_donor_exception_rows.csv --out-lean problem_741_p679_two_donor_mixed_package_graft_falsifier/workstreams/P741-W01-p679-two-donor-mixed-package-graft-falsifier/P679TwoDonorMixedPackageGraft.lean
python3 -m json.tool problem_741_p679_two_donor_mixed_package_graft_falsifier/workstreams/P741-W01-p679-two-donor-mixed-package-graft-falsifier/report.json >/tmp/p741_two_donor_mixed_package_graft_report.json
python3 -c "import csv; p='problem_741_p679_two_donor_mixed_package_graft_falsifier/workstreams/P741-W01-p679-two-donor-mixed-package-graft-falsifier/two_donor_exception_rows.csv'; f=open(p, newline='', encoding='utf-8'); r=csv.DictReader(f); rows=list(r); f.close(); assert r.fieldnames, f'{p}: missing header'; assert len(rows) == 0, f'expected zero exception rows, got {len(rows)}'"
lean problem_741_p679_two_donor_mixed_package_graft_falsifier/workstreams/P741-W01-p679-two-donor-mixed-package-graft-falsifier/P679TwoDonorMixedPackageGraft.lean
python3 -m json.tool problem_741_p679_two_donor_mixed_package_graft_falsifier/artifacts/manifest.json >/tmp/p741_manifest_check.json
rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" problem_741_p679_two_donor_mixed_package_graft_falsifier/workstreams/P741-W01-p679-two-donor-mixed-package-graft-falsifier || true
```

## Claim Boundary

This is finite adversarial nonpromotion evidence over completed toy
RSA-semiprime P722/P723/P730/P732 artifacts only, with P735-P740 used as
controls. It does not construct certificates, infer same-row source, witness,
payload, product/certificate, row, P011 validator, or factor identity, run
factor search, or claim practical RSA breakage.

## Paper Effect

Weakens two-donor certificate-laundering as a shortcut and adds a compact
aggregate table plus empty exception corpus for the
certificate_multiplier_controls lane.
