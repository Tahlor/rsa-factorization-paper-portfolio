# P016-W02 Result: Final-Row Ambiguity Certificate

## Artifact

- Verifier: `final_row_ambiguity_verifier.py`
- Certificate JSON: `final_row_ambiguity_certificate.json`
- Theorem target: `FINITE_AMBIGUITY_THEOREM_TARGET.md`
- Work order: `P016-W02-final-row-ambiguity-certificate`

## Commands

```bash
python3 problem_16_modular_square_root_lift_gate/workstreams/P016-W02-final-row-ambiguity-certificate/final_row_ambiguity_verifier.py --self-test
python3 problem_16_modular_square_root_lift_gate/workstreams/P016-W02-final-row-ambiguity-certificate/final_row_ambiguity_verifier.py
python3 -m json.tool problem_16_modular_square_root_lift_gate/workstreams/P016-W02-final-row-ambiguity-certificate/final_row_ambiguity_certificate.json >/dev/null
```

## Setup

The verifier reads W01
`workstreams/P016-W01-lift-tree-density-enumerator/lift_tree_density_results.json`
and selects exactly the rows where `final_level` is true. It does not generate
new semiprimes or search new modulus families.

For each selected row, the verifier independently recomputes
`{x*x mod M : 0 <= x < M}` and the allowed residues
`{r mod M : r*r - N is a square residue modulo M}`. It verifies the Fermat
identity `a*a == N + g*g`, checks that `true_midpoint_residue == a mod M`, and
checks that both the true residue and the recorded ambiguity witness are
allowed and distinct modulo `M`.

The `--self-test` path uses the hand-checkable case `N = 15`, `a = 4`,
`g = 1`, and `M = 8`, where residues `4` and `0` are distinct allowed
solutions to the same public predicate.

## Pass/Fail Criteria

The work order criteria are met:

- exactly 30 W01 final-level rows were selected;
- all 30 rows passed the recomputed Fermat identity check;
- all 30 true midpoint residues were allowed;
- all 30 recorded ambiguity witnesses were distinct modulo `M` and allowed;
- the certificate JSON is valid and records exactly 30 verified rows;
- the theorem target is finite and bounded to the six generated W01 semiprimes
  and five final named moduli.

Certificate summary:

```json
{
  "all_verification_flags_passed": true,
  "rows_with_distinct_allowed_witness": 30,
  "rows_with_true_midpoint_allowed": 30,
  "verified_final_level_rows": 30
}
```

## Claim Boundary

This artifact supports only the finite statement that the tested public
square-root compatibility predicate is non-unique modulo the recorded final
moduli on the 30 W01 final-level rows. It does not identify the Fermat midpoint
residue modulo `M`.

It does not support factor recovery, an ordinary RSA break, an asymptotic
speed-up, hidden leakage, interval leakage, Coppersmith applicability, GNFS
claims, GPU results, remote-compute results, or paid-API results.

## Paper Impact

This strengthens the finite ambiguity barrier by replacing W01's recorded
witnesses with an independently recomputed certificate and a Lean-ready theorem
target. It reduces reviewer risk around witness validity, but it does not
broaden the problem beyond the W01 generated grid.
