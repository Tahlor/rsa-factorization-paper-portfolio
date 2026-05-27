# P695-W01 Result

Status: pass.

## Artifact

Built a CPU-local Coppersmith/square-gap exact-witness common-interface
artifact over exactly the named P643/P666/P676/P679 local inputs:

- `build_coppersmith_square_gap_interface.py`
- `report.json`
- `coppersmith_square_gap_common_rows.csv`
- `CoppersmithSquareGapExactWitnessInterface.lean`

## Predicate Boundary

The common exact-witness certificate predicate is defined before row selection.
An accepted retained-positive row requires explicit retained Coppersmith
exact-root status or retained square-gap exact-witness status, product or
certificate payload status, source identity, row identity, a no-inference guard,
and explicit P679/P011 witness linkage joined by source problem and source row
identifier.

Root labels, threshold/template/known-bit summaries, gap or midpoint summaries,
residue/gap public-predicate labels, theorem names, graph adjacency, filenames,
hashes, row order, aggregate counts, schema labels, predecessor prose, P685/P690
proximity, and summary-family names are non-evidence.

## Counters

- `exact_witness_family_count`: 2
- `retained_positive_count`: 48
- `coppersmith_retained_positive_controls`: 24
- `square_gap_retained_positive_controls`: 24
- `summary_negative_controls`: 617
- `p011_witness_link_count`: 48
- `accepted_rows_missing_common_field_count`: 0
- `root_label_or_gap_summary_acceptance_count`: 0
- `theorem_label_only_acceptances`: 0
- `graph_adjacency_acceptances`: 0
- `filename_hash_or_row_order_acceptances`: 0
- `aggregate_count_acceptances`: 0
- `p685_or_p690_proximity_acceptances`: 0
- `invented_payload_count`: 0
- `invented_source_identity_count`: 0
- `invented_row_identity_count`: 0
- `invented_witness_link_count`: 0
- `field_inference_count`: 0
- `duplicate_predecessor_rows_promoted`: 0
- `p679_rows_promoted_as_new_evidence`: 0
- `solver_execution_count`: 0
- `factor_search_count`: 0
- `fermat_search_count`: 0
- `coppersmith_execution_count`: 0
- `lattice_reduction_execution_count`: 0
- `gnfs_execution_count`: 0
- `remote_or_gpu_execution_count`: 0
- `unsupported_factor_claims`: 0
- `missing_input_count`: 0
- `unparsable_input_count`: 0

## Commands Run

```bash
python3 problem_695_coppersmith_square_gap_exact_witness_common_interface/workstreams/P695-W01-coppersmith-square-gap-exact-witness-common-interface/build_coppersmith_square_gap_interface.py \
  --p643-report problem_643_retained_certificate_minimal_field_schema/workstreams/P643-W01-retained-certificate-minimal-field-schema/report.json \
  --p666-report problem_666_coppersmith_retained_exact_root_boundary_theorem/workstreams/P666-W01-coppersmith-retained-exact-root-boundary-theorem/report.json \
  --p666-rows problem_666_coppersmith_retained_exact_root_boundary_theorem/workstreams/P666-W01-coppersmith-retained-exact-root-boundary-theorem/exact_root_boundary_rows.csv \
  --p676-report problem_676_square_gap_retained_exact_witness_boundary_theorem/workstreams/P676-W01-square-gap-retained-exact-witness-boundary-theorem/report.json \
  --p676-rows problem_676_square_gap_retained_exact_witness_boundary_theorem/workstreams/P676-W01-square-gap-retained-exact-witness-boundary-theorem/square_gap_exact_witness_boundary_rows.csv \
  --p679-report problem_679_family_boundary_p011_factor_certificate_witness_checker/workstreams/P679-W01-family-boundary-p011-witness-checker/report.json \
  --p679-rows problem_679_family_boundary_p011_factor_certificate_witness_checker/workstreams/P679-W01-family-boundary-p011-witness-checker/p011_witness_rows.csv \
  --out-json problem_695_coppersmith_square_gap_exact_witness_common_interface/workstreams/P695-W01-coppersmith-square-gap-exact-witness-common-interface/report.json \
  --out-csv problem_695_coppersmith_square_gap_exact_witness_common_interface/workstreams/P695-W01-coppersmith-square-gap-exact-witness-common-interface/coppersmith_square_gap_common_rows.csv \
  --out-lean problem_695_coppersmith_square_gap_exact_witness_common_interface/workstreams/P695-W01-coppersmith-square-gap-exact-witness-common-interface/CoppersmithSquareGapExactWitnessInterface.lean
python3 -m json.tool problem_695_coppersmith_square_gap_exact_witness_common_interface/workstreams/P695-W01-coppersmith-square-gap-exact-witness-common-interface/report.json >/tmp/p695_coppersmith_square_gap_common_interface_report_check.json
python3 - <<'PY'
import csv
path = 'problem_695_coppersmith_square_gap_exact_witness_common_interface/workstreams/P695-W01-coppersmith-square-gap-exact-witness-common-interface/coppersmith_square_gap_common_rows.csv'
with open(path, newline='') as f:
    reader = csv.DictReader(f)
    rows = list(reader)
assert reader.fieldnames, f'{path}: missing header'
assert rows, f'{path}: empty CSV'
PY
lean problem_695_coppersmith_square_gap_exact_witness_common_interface/workstreams/P695-W01-coppersmith-square-gap-exact-witness-common-interface/CoppersmithSquareGapExactWitnessInterface.lean
```

## Claim Boundary

This verifies only a finite exact-witness certificate interface over named local
toy RSA-semiprime predecessor artifacts. P666 and P676 rows are predecessor
inputs, and P679 rows are used only for explicit witness linkage. No P679 row is
promoted as new factor evidence. No root recovery, square-gap search, Fermat
scan, factor search, Coppersmith/lattice/GNFS execution, GPU, remote compute,
paid API, private credential, or practical RSA-break claim is made.

## Paper Effect

Strengthens the core paper claim by adding a checked table and Std-only Lean
skeleton for a direct Coppersmith/square-gap exact-witness interface while
preserving fail-closed rejection of public summaries and metadata-only evidence.
