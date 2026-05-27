# P752-W01 Result

Status: pass.

## Artifact

`build_symbolic_collision_guard.py` parsed the named P724 report/CSV/Lean file
and the P717/P676/P677/P681 controls with zero missing or unparsable inputs. It
emitted:

- `report.json`
- `symbolic_collision_guard_rows.csv`
- `SquareGapResidueSymbolicCollisionGuard.lean`

The report makes the two public summary-token predicates explicit:

- `PublicResidueSummaryTokenEq`: same schema, same bit bucket, same `N mod 8`,
  same `N mod 3`, and same `N mod 5`.
- `PublicSquareGapSummaryTokenEq`: same schema, same bit bucket, same
  `ceil_sqrt(N) mod 4`, and same `(ceil_sqrt(N)^2-N) mod 8`.

The CSV contains 16 fresh bounded toy RSA-style semiprime witness rows under
100000. Each row records symbolic summary-token collision, retained CRT
disagreement, exact square-gap witness disagreement, no P717/P724 row identity
replay, and P011 nonpromotion.

## Commands Run

```bash
python3 problem_752_square_gap_residue_symbolic_collision_guard/workstreams/P752-W01-square-gap-residue-symbolic-collision-guard/build_symbolic_collision_guard.py --p724-report problem_724_square_gap_residue_parametric_collision_lean_theorem/workstreams/P724-W01-square-gap-residue-parametric-collision-lean-theorem/report.json --p724-rows problem_724_square_gap_residue_parametric_collision_lean_theorem/workstreams/P724-W01-square-gap-residue-parametric-collision-lean-theorem/parametric_theorem_check_rows.csv --p724-lean problem_724_square_gap_residue_parametric_collision_lean_theorem/workstreams/P724-W01-square-gap-residue-parametric-collision-lean-theorem/SquareGapResidueParametricCollisionTheorem.lean --p717-report problem_717_square_gap_residue_parametric_collision_construction/workstreams/P717-W01-square-gap-residue-parametric-collision-construction/report.json --p717-rows problem_717_square_gap_residue_parametric_collision_construction/workstreams/P717-W01-square-gap-residue-parametric-collision-construction/parametric_collision_rows.csv --p677-report problem_677_residue_square_gap_summary_collision_corpus/workstreams/P677-W01-residue-square-gap-summary-collision-corpus/report.json --p681-report problem_681_residue_square_gap_p011_collision_nonpromotion_theorem/workstreams/P681-W01-residue-square-gap-p011-collision-nonpromotion-theorem/report.json --p676-rows problem_676_square_gap_retained_exact_witness_boundary_theorem/workstreams/P676-W01-square-gap-retained-exact-witness-boundary-theorem/square_gap_exact_witness_boundary_rows.csv --bound 100000 --out-json problem_752_square_gap_residue_symbolic_collision_guard/workstreams/P752-W01-square-gap-residue-symbolic-collision-guard/report.json --out-csv problem_752_square_gap_residue_symbolic_collision_guard/workstreams/P752-W01-square-gap-residue-symbolic-collision-guard/symbolic_collision_guard_rows.csv --out-lean problem_752_square_gap_residue_symbolic_collision_guard/workstreams/P752-W01-square-gap-residue-symbolic-collision-guard/SquareGapResidueSymbolicCollisionGuard.lean
python3 -m json.tool problem_752_square_gap_residue_symbolic_collision_guard/workstreams/P752-W01-square-gap-residue-symbolic-collision-guard/report.json >/tmp/p752_symbolic_collision_guard_report_check.json
python3 -c "import csv; path='problem_752_square_gap_residue_symbolic_collision_guard/workstreams/P752-W01-square-gap-residue-symbolic-collision-guard/symbolic_collision_guard_rows.csv'; f=open(path, newline=''); reader=csv.DictReader(f); rows=list(reader); f.close(); assert reader.fieldnames, f'{path}: missing header'; assert rows, f'{path}: empty CSV'; assert len(rows)>=16"
lean problem_752_square_gap_residue_symbolic_collision_guard/workstreams/P752-W01-square-gap-residue-symbolic-collision-guard/SquareGapResidueSymbolicCollisionGuard.lean
rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" problem_752_square_gap_residue_symbolic_collision_guard/workstreams/P752-W01-square-gap-residue-symbolic-collision-guard || true
```

## Pass Criteria

- `report.json` parses and has status `pass`.
- `symbolic_collision_guard_rows.csv` has the required header and 16 rows.
- Lean checks with theorem labels
  `summary_token_collision_not_retained_witness`,
  `retained_fields_required_for_p011`, and
  `no_symbolic_collision_factor_claim`.
- Forbidden Lean-token scan returns no matches.
- Required zero counters remain zero, including P717/P724 replay, retained CRT
  inference, exact square-gap witness inference, P011 promotion, invented
  fields, non-evidence acceptance, search/solver execution, and unsupported
  factor claims.

## Claim Boundary

This is finite barrier evidence over generated toy RSA-style semiprime rows. It
does not claim factor recovery, Fermat acceleration, public RSA breakage,
random RSA distribution behavior, broad residue search, modular-square-root
search, Coppersmith/lattice/GNFS execution, GPU/remote execution, or P011
factor-certificate promotion from summary tokens.
