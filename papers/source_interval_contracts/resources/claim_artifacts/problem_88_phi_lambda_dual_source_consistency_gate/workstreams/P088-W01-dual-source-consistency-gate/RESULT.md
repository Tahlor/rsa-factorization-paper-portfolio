# P088-W01 Result: Dual-Source Consistency Gate

## Artifact

Created a deterministic CPU-local replay and standalone Lean gate for the
finite supplied phi/lambda/cofactor boundary.

Outputs:

- `dual_source_consistency_replay.py`
- `replay_report.json`
- `DualSourceConsistencyGate.lean`

## Commands Run

```bash
python3 problem_88_phi_lambda_dual_source_consistency_gate/workstreams/P088-W01-dual-source-consistency-gate/dual_source_consistency_replay.py --self-test
lean problem_88_phi_lambda_dual_source_consistency_gate/workstreams/P088-W01-dual-source-consistency-gate/DualSourceConsistencyGate.lean
rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" problem_88_phi_lambda_dual_source_consistency_gate/workstreams/P088-W01-dual-source-consistency-gate
python3 -m json.tool problem_88_phi_lambda_dual_source_consistency_gate/workstreams/P088-W01-dual-source-consistency-gate/replay_report.json >/dev/null
```

Results:

- Replay passed: 6 rows, 2 accepted, 4 rejected.
- Baseline outcome mismatches against selected P030/P074/P045 rows: 0.
- Expected P088 reason-code mismatches: 0.
- Lean checked with Lean 4.29.1.
- Proof-placeholder scan found no blocked proof markers.

## Selected Rows

Accepted supplied dual-source rows:

- `p030_valid_lambda_cofactor_65`
- `p074_p030_replay_valid_lambda_cofactor_65`

Rejected boundary/control rows:

- `p074_generated_001_small_divisor_candidate`:
  `reject_discriminant_not_square`
- `p045_generated_001_product_side_condition_failure`:
  `reject_factor_side_condition_mismatch`
- `p045_generated_001_bare_lambda_no_cofactor`:
  `reject_missing_cofactor`
- `p045_generated_001_small_divisor_candidate_true_phi_control`:
  `reject_phi_lambda_cofactor_mismatch`

The P045 true-phi small-divisor control uses explicit fields retained in the
P045 row to exercise P088's earlier phi/lambda/cofactor consistency boundary;
its baseline accepted/rejected outcome remains rejected, so the outcome
mismatch count is zero.

## Predicate Boundary

The replay predicate rejects before exact-D promotion if any of phi, lambda, or
cofactor is not explicitly supplied.  Accepted rows require:

- `phi = lambda * cofactor`
- `s = N - phi + 1`
- `D = s*s - 4*N`
- square, parity, and half-factor checks
- recovered factors multiply to `N`
- supplied factor side conditions match when present

Missing-cofactor rows are rejected at the source boundary and support only the
bare-lambda ambiguity boundary, not recovery.

## Lean Status

`DualSourceConsistencyGate.lean` defines the finite `DualSourceRow`,
`ReasonCode`, and `dualSourceReason` predicate and proves concrete examples by
`decide` for the accepted row and each required rejection code.

## Manifest Status

`artifacts/manifest.json` was updated with output paths, command lines, input
paths, parameters, and SHA256 digests for the W01 artifacts.

## Claim Boundary

The checked claim is limited to finite named toy RSA-style semiprime rows with
explicitly supplied phi, lambda, and cofactor fields.  This artifact does not
promote bare-lambda recovery, public-`N` recovery, inferred leakage,
private-key recovery, Coppersmith/lattice claims, GNFS claims, large-`N`
behavior, or a practical RSA break.

## Paper Effect

This strengthens the P088 paper route by adding the first checkable
source-boundary table/gate: supplied dual-source rows are separated from
bare-lambda ambiguity with zero selected-baseline outcome mismatches and a
standalone Lean predicate.

## Closure Recommendation

Mark P088-W01 complete.  A manager can next decide whether this finite appendix
gate is sufficient as a paper component or whether another worker should add a
more general Lean lemma around the same source-boundary predicate.
