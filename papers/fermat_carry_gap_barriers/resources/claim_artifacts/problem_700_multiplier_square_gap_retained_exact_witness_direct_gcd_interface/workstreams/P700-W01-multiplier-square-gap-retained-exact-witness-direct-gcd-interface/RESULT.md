# P700-W01 Result

Status: pass.

## Scope

Built the requested CPU-local multiplier/square-gap retained exact-witness
direct-GCD interface over exactly the named P643, P673, P676, and P679 local
inputs. P686, P692, and P695 were used only as duplicate-boundary context from
the work order and were not parsed as evidence sources.

The common predicate is fixed before row selection. A row is accepted only when
it carries explicit retained multiplier direct-GCD status or square-gap exact
witness status, product or certificate payload status, source provenance, row
identity, a no-inference guard, the P643 retained-field guard, and P679/P011
witness linkage. Summaries, labels, graph adjacency, filenames, hashes, row
order, aggregate counts, schema labels, adjacent-interface proximity, and prose
are non-evidence.

## Artifacts

- `build_multiplier_square_gap_interface.py`
- `report.json`
- `multiplier_square_gap_common_witness_rows.csv`
- `MultiplierSquareGapRetainedInterface.lean`

## Commands Run

```bash
python3 problem_700_multiplier_square_gap_retained_exact_witness_direct_gcd_interface/workstreams/P700-W01-multiplier-square-gap-retained-exact-witness-direct-gcd-interface/build_multiplier_square_gap_interface.py --p643-report problem_643_retained_certificate_minimal_field_schema/workstreams/P643-W01-retained-certificate-minimal-field-schema/report.json --p673-report problem_673_multiplier_retained_direct_gcd_boundary_theorem/workstreams/P673-W01-multiplier-retained-direct-gcd-boundary-theorem/report.json --p673-rows problem_673_multiplier_retained_direct_gcd_boundary_theorem/workstreams/P673-W01-multiplier-retained-direct-gcd-boundary-theorem/direct_gcd_boundary_rows.csv --p676-report problem_676_square_gap_retained_exact_witness_boundary_theorem/workstreams/P676-W01-square-gap-retained-exact-witness-boundary-theorem/report.json --p676-rows problem_676_square_gap_retained_exact_witness_boundary_theorem/workstreams/P676-W01-square-gap-retained-exact-witness-boundary-theorem/square_gap_exact_witness_boundary_rows.csv --p679-report problem_679_family_boundary_p011_factor_certificate_witness_checker/workstreams/P679-W01-family-boundary-p011-witness-checker/report.json --p679-rows problem_679_family_boundary_p011_factor_certificate_witness_checker/workstreams/P679-W01-family-boundary-p011-witness-checker/p011_witness_rows.csv --out-json problem_700_multiplier_square_gap_retained_exact_witness_direct_gcd_interface/workstreams/P700-W01-multiplier-square-gap-retained-exact-witness-direct-gcd-interface/report.json --out-csv problem_700_multiplier_square_gap_retained_exact_witness_direct_gcd_interface/workstreams/P700-W01-multiplier-square-gap-retained-exact-witness-direct-gcd-interface/multiplier_square_gap_common_witness_rows.csv --out-lean problem_700_multiplier_square_gap_retained_exact_witness_direct_gcd_interface/workstreams/P700-W01-multiplier-square-gap-retained-exact-witness-direct-gcd-interface/MultiplierSquareGapRetainedInterface.lean
python3 -m json.tool problem_700_multiplier_square_gap_retained_exact_witness_direct_gcd_interface/workstreams/P700-W01-multiplier-square-gap-retained-exact-witness-direct-gcd-interface/report.json >/tmp/p700_multiplier_square_gap_retained_interface_report_check.json
python3 - <<'PY'
import csv
path = 'problem_700_multiplier_square_gap_retained_exact_witness_direct_gcd_interface/workstreams/P700-W01-multiplier-square-gap-retained-exact-witness-direct-gcd-interface/multiplier_square_gap_common_witness_rows.csv'
with open(path, newline='') as f:
    reader = csv.DictReader(f)
    rows = list(reader)
assert reader.fieldnames, f'{path}: missing header'
assert rows, f'{path}: empty CSV'
PY
lean problem_700_multiplier_square_gap_retained_exact_witness_direct_gcd_interface/workstreams/P700-W01-multiplier-square-gap-retained-exact-witness-direct-gcd-interface/MultiplierSquareGapRetainedInterface.lean
rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" problem_700_multiplier_square_gap_retained_exact_witness_direct_gcd_interface/workstreams/P700-W01-multiplier-square-gap-retained-exact-witness-direct-gcd-interface || true
```

All commands passed.

## Key Counters

- `exact_witness_family_count`: 2
- `retained_positive_count`: 48
- `multiplier_retained_positive_controls`: 24
- `square_gap_retained_positive_controls`: 24
- `summary_negative_controls`: 240
- `p011_witness_link_count`: 48
- `accepted_rows_missing_common_field_count`: 0
- all summary, label, graph-adjacency, proximity, filename/hash/row-order, and aggregate-only acceptance counters: 0
- all invented, inferred, duplicate-promotion, predecessor-promotion, search, solver, execution, and unsupported-factor counters: 0
- `missing_input_count`: 0
- `unparsable_input_count`: 0

## Claim Boundary

This supports only a finite local interface claim over completed toy
RSA-semiprime predecessor artifacts. P673 and P676 rows are predecessor inputs,
P643 is a retained-field guard, and P679 rows are used only for witness linkage.
No P679 row is promoted as new factor evidence. No multiplier search,
square-gap search, Fermat scan, exact gap discovery, factor search,
Coppersmith/lattice/GNFS execution, GPU or remote compute, paid API, private
credential, or practical RSA-break claim is made.

## Paper Effect

Strengthens the core P700 paper claim by adding a checked report, normalized
CSV, and Std-only Lean skeleton for the multiplier/square-gap retained
interface while preserving fail-closed rejection of branch summaries, gap
summaries, public labels, metadata-only evidence, proximity, and prose.
