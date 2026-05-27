# P746-W01 Result

Status: pass.

## Artifact

Built `report.json`, `aggregate_count_signature_rows.csv`, and
`P679AggregateCountSignatureNonpromotion.lean` from the named P742
package-integrity report/index, P744 guard-subset lattice report/CSV, P745
digest-alias report/CSV, and P732 admission-surface rows.

The artifact emits row-order-free aggregate/count signatures only. It includes
guard-count vectors, admission-class histograms, package-class bags,
family/source count bags, omitted-guard subset counts, and digest-alias bucket
counts. Each row is denied as P679 row-local package evidence because the
summary lacks the same-row source, payload, row identity, admission,
validator/source, and no-inference guards required by the P742 package
integrity predicate.

## Counters

- `p742_positive_package_count=240`
- `guard_count=6`
- `p745_digest_alias_rows=12280`
- `aggregate_signature_family_count=7`
- `generated_count_signature_rows=74`
- `count_signature_collision_classes=61`
- `count_signature_admission_count=0`
- `row_order_inference_count=0`
- `aggregate_only_identity_inference_count=0`
- `invented_field_count=0`
- `p744_subset_counter_drift_count=0`
- `predecessor_rows_promoted_as_new_factor_evidence=0`
- all solver/search/Coppersmith/lattice/GNFS/remote/GPU counters are `0`
- `unsupported_factor_claims=0`
- `missing_input_count=0`
- `unparsable_input_count=0`

## Commands Run

```text
python3 problem_746_p679_aggregate_count_signature_nonpromotion_falsifier/workstreams/P746-W01-p679-aggregate-count-signature-nonpromotion-falsifier/build_p679_aggregate_count_nonpromotion.py --p742-report problem_742_p679_package_integrity_iff_lean_theorem/workstreams/P742-W01-p679-package-integrity-iff-lean-theorem/report.json --p742-index problem_742_p679_package_integrity_iff_lean_theorem/workstreams/P742-W01-p679-package-integrity-iff-lean-theorem/p679_package_integrity_index.csv --p744-report problem_744_p679_guard_subset_lattice_theorem/workstreams/P744-W01-p679-guard-subset-lattice-theorem/report.json --p744-lattice problem_744_p679_guard_subset_lattice_theorem/workstreams/P744-W01-p679-guard-subset-lattice-theorem/p679_guard_subset_lattice.csv --p745-report problem_745_p679_digest_alias_nonpromotion_falsifier/workstreams/P745-W01-p679-digest-alias-nonpromotion-falsifier/report.json --p745-alias-rows problem_745_p679_digest_alias_nonpromotion_falsifier/workstreams/P745-W01-p679-digest-alias-nonpromotion-falsifier/digest_alias_rows.csv --p732-rows problem_732_p679_original_extension_certificate_admission_surface/workstreams/P732-W01-p679-original-extension-certificate-admission-surface/p679_admission_surface_rows.csv --out-json problem_746_p679_aggregate_count_signature_nonpromotion_falsifier/workstreams/P746-W01-p679-aggregate-count-signature-nonpromotion-falsifier/report.json --out-csv problem_746_p679_aggregate_count_signature_nonpromotion_falsifier/workstreams/P746-W01-p679-aggregate-count-signature-nonpromotion-falsifier/aggregate_count_signature_rows.csv --out-lean problem_746_p679_aggregate_count_signature_nonpromotion_falsifier/workstreams/P746-W01-p679-aggregate-count-signature-nonpromotion-falsifier/P679AggregateCountSignatureNonpromotion.lean
python3 -m json.tool problem_746_p679_aggregate_count_signature_nonpromotion_falsifier/workstreams/P746-W01-p679-aggregate-count-signature-nonpromotion-falsifier/report.json >/tmp/p746_aggregate_count_signature_report.json
python3 -c "import csv; p='problem_746_p679_aggregate_count_signature_nonpromotion_falsifier/workstreams/P746-W01-p679-aggregate-count-signature-nonpromotion-falsifier/aggregate_count_signature_rows.csv'; f=open(p, newline='', encoding='utf-8'); r=csv.DictReader(f); rows=list(r); f.close(); assert r.fieldnames, f'{p}: missing header'; assert len(rows) > 0, 'expected at least one aggregate count signature row'"
lean problem_746_p679_aggregate_count_signature_nonpromotion_falsifier/workstreams/P746-W01-p679-aggregate-count-signature-nonpromotion-falsifier/P679AggregateCountSignatureNonpromotion.lean
rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" problem_746_p679_aggregate_count_signature_nonpromotion_falsifier/workstreams/P746-W01-p679-aggregate-count-signature-nonpromotion-falsifier || true
```

## Claim Boundary

This is a finite aggregate/count-signature nonpromotion test over completed
local toy RSA-semiprime P679/P011/P732/P742-P745 artifacts only. It does not
make a statistical cryptanalysis claim, discover certificates or factors, run
Coppersmith/lattice/GNFS or other solver work, infer row identity, or claim
practical RSA breakage.

## Paper Effect

Weakens the core shortcut risk for `certificate_multiplier_controls`: aggregate
counts and compact histograms are useful audit summaries, but they do not
substitute for row-local P679 package-integrity evidence.
