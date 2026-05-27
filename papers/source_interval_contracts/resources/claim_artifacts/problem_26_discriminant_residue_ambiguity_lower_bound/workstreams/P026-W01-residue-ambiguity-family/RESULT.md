# P026-W01 Result: Residue-Modulus Ambiguity Family

## Summary

The extractor/verifier selected the repeated residue family `M = 16` from the
P015 W01 catalogue. It verified 15 residue rows spanning bit sizes `32`, `48`,
`64`, `80`, and `96`. For every selected row, the verifier recomputed the count
of natural numbers `d` in the recorded interval `[L,H]` satisfying
`d % 16 = r`, matched that count against `candidate_space_size`, and recorded
two candidate `D` values satisfying the same interval-plus-residue predicate.

The supported claim is bounded to candidate-discriminant ambiguity under
explicit `D mod 16` side information in the named P015 intervals. No claim is
made that ordinary RSA moduli leak `D`, that residue side information factors
RSA moduli, or that the candidate examples are multiple valid factor-pair
discriminants.

## Artifacts

- `extract_residue_ambiguity_family.py`: deterministic pure-Python extractor and
  verifier.
- `residue_ambiguity_witnesses.json`: compact witness artifact for the selected
  family.
- `THEOREM_TARGET.md`: Lean-ready theorem target for non-singleton residue
  candidate sets.

## Selection Rule

The verifier filters P015 rows to `leakage_model = residue`, `modulus > 1`,
`candidate_space_size > 1`, and
`ambiguity_witness_status.multiple_candidate_d_for_fixed_sample = true`. It
ranks groups by `(distinct bit sizes, row count, minimum candidate_space_size,
modulus)`. The selected group is `M = 16` with:

- 5 distinct bit sizes;
- 15 rows;
- minimum recomputed congruence count `67,104,768`.

## Verification Commands

```text
python3 problem_26_discriminant_residue_ambiguity_lower_bound/workstreams/P026-W01-residue-ambiguity-family/extract_residue_ambiguity_family.py --self-test
python3 problem_26_discriminant_residue_ambiguity_lower_bound/workstreams/P026-W01-residue-ambiguity-family/extract_residue_ambiguity_family.py --input problem_15_discriminant_residue_ambiguity_barrier/workstreams/P015-W01-discriminant-residue-catalogue/discriminant_residue_catalogue_results.json
```

Both commands exited successfully. The self-test covers congruence counting and
candidate example validation. The catalogue run verifies the selected rows and
writes `residue_ambiguity_witnesses.json`.

## Paper Impact

This strengthens the Problem 26 core claim from an unverified target to a
CPU-checked finite family plus a reusable theorem target: if a balanced
semiprime candidate-discriminant interval contains at least two natural numbers
congruent to the supplied residue modulo `M`, then explicit residue side
information leaves a non-singleton candidate-discriminant set. The generated
family instantiates this condition for `M = 16` across the selected P015 rows.

## Claim Boundary

The artifact verifies interval/residue ambiguity only. It does not verify square
conditions, parity conditions, multiplication conditions, Coppersmith
applicability, GNFS relevance, GPU results, remote-compute results, or practical
RSA breakage.
