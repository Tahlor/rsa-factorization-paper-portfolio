# P015-W01 Result

## Scope

Built a deterministic CPU-local catalogue for explicit side information about `D=(p+q)^2-4N=(p-q)^2` on generated balanced semiprimes. The artifact treats residues and bit windows as candidate exact-discriminant searches; it does not claim ordinary RSA moduli leak `D` or that practical RSA is broken.

## Artifacts

- `discriminant_residue_catalogue.py`: deterministic harness.
- `discriminant_residue_catalogue_results.json`: JSON catalogue rows and ambiguity witnesses.
- `RESULT.md`: this note.

## Verification Commands

```bash
python3 problem_15_discriminant_residue_ambiguity_barrier/workstreams/P015-W01-discriminant-residue-catalogue/discriminant_residue_catalogue.py --self-test
python3 problem_15_discriminant_residue_ambiguity_barrier/workstreams/P015-W01-discriminant-residue-catalogue/discriminant_residue_catalogue.py --samples-per-bits 3
python3 -m json.tool problem_15_discriminant_residue_ambiguity_barrier/workstreams/P015-W01-discriminant-residue-catalogue/discriminant_residue_catalogue_results.json >/dev/null
python3 -m json.tool problem_15_discriminant_residue_ambiguity_barrier/artifacts/manifest.json >/dev/null
```

## Summary

- Samples: 15 across bit sizes [32, 48, 64, 80, 96].
- Rows: 240 (75 residue, 75 high-bit, 75 low-bit, 15 exact-D baselines).
- Exact-D baseline failures: 0.
- Rows meeting 10x direct-interval reduction: 210.
- Fixed-sample ambiguity witnesses: 195.
- Cross-sample collision witnesses: 23.

## Claim Boundary

The checked claim is limited to these generated CPU-local samples and the explicit side-information models in the JSON rows. Residues give periodic candidate pruning and bit windows give direct candidate-space restriction; neither is reported as an ordinary-RSA attack.

## Paper Effect

Recommendation: `pivot_to_proof_skeleton`. The rows supply exact-D recovery baselines plus fixed-sample and cross-sample ambiguity witnesses. They support a narrow Lean-ready ambiguity/exact-recovery note; no row records a Coppersmith-specific profile beyond direct candidate enumeration.
