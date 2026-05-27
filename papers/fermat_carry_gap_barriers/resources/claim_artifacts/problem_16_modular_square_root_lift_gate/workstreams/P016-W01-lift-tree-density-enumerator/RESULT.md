# P016-W01 Result: Lift-Tree Density Enumerator

## Artifact

- Script: `lift_tree_density_enumerator.py`
- Result JSON: `lift_tree_density_results.json`
- Work order: `P016-W01-lift-tree-density-enumerator`

## Commands

```bash
python3 problem_16_modular_square_root_lift_gate/workstreams/P016-W01-lift-tree-density-enumerator/lift_tree_density_enumerator.py --self-test
python3 problem_16_modular_square_root_lift_gate/workstreams/P016-W01-lift-tree-density-enumerator/lift_tree_density_enumerator.py --samples-per-bits 2
python3 -m json.tool problem_16_modular_square_root_lift_gate/workstreams/P016-W01-lift-tree-density-enumerator/lift_tree_density_results.json >/dev/null
```

## Setup

The script uses deterministic CPU-local generation with seed `1601`.
It generated two balanced odd semiprime samples at each of 32, 48, and
64 bits. Each row records `N`, `p`, `q`, Fermat midpoint `a`, half-gap `g`,
and verifies `a*a == N + g*g` before enumeration.

Square testing is exact for the tested small moduli: the script enumerates the
set `{x*x mod M : 0 <= x < M}` and accepts residues
`r mod M` exactly when `r*r - N mod M` belongs to that set.

Named nested modulus chains:

- `pow2_to_2^8`: `2, 4, ..., 256`
- `pow2_to_2^10`: `2, 4, ..., 1024`
- `pow3_to_3^5`: `3, 9, ..., 243`
- `pow5_to_5^4`: `5, 25, ..., 625`
- `mixed_3^3_5^2`: `3, 9, 27, 135, 675`

## Pass/Fail Criteria

The branch-collapse gate was:

1. zero false negatives for the true midpoint residue; and
2. at least `10x` pruning beyond the fixed-predicate density baseline
   `allowed_count / M`.

The generated JSON records 192 rows. The true midpoint residue was retained in
all rows. No row met the `10x` beyond-density branch-collapse gate.

Final-level ambiguity witnesses were present in all 30 final rows. Each witness
is an allowed residue distinct from the true midpoint residue, together with
its compatible square residue `r*r - N mod M`.

## Summary From JSON

```json
{
  "candidate_branch_collapse_rows": 0,
  "false_negative_count": 0,
  "final_row_count": 30,
  "final_rows_with_ambiguity_witness": 30,
  "recommendation": "pivot_to_Lean_ready_finite_ambiguity_theorem",
  "row_count": 192
}
```

Final-level density variants observed in the six generated samples:

- `pow2_to_2^8`: allowed counts `16`, `32`, or `64` out of `256`.
- `pow2_to_2^10`: allowed counts `48`, `128`, or `256` out of `1024`.
- `pow3_to_3^5`: allowed counts `22` or `81` out of `243`.
- `pow5_to_5^4`: allowed counts `147` or `250` out of `625`.
- `mixed_3^3_5^2`: allowed counts `28`, `40`, `63`, or `90` out of `675`.

## Claim Boundary

This artifact supports only bounded finite observations about the generated
RSA-style semiprimes and the named modulus chains above. It does not support a
factor-recovery claim, ordinary RSA break claim, asymptotic speed-up claim,
GNFS comparison, hidden-leakage claim, or interval/Coppersmith claim.

The recorded lift tree is treated as a representation of the public fixed
predicate on `a mod M` unless a later artifact proves an independent
branch-collapse rule. This run did not find such a rule.

## Paper Impact

This weakens the branch-collapse route for the tested grid and reduces reviewer
risk by recording true-branch retention plus explicit ambiguity witnesses. The
next step should be a Lean-ready finite ambiguity theorem target, not a broader
factorization experiment. A manager may alternatively close the route as a
fixed-density ambiguity barrier if no stronger theorem target is wanted.
