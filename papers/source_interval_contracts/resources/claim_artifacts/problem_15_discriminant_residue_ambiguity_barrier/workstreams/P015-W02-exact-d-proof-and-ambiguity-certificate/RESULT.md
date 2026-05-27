# P015-W02 Result: Exact-D Proof Skeleton and Ambiguity Certificate

## Artifact

- Verifier: `exact_d_ambiguity_verifier.py`
- Certificate JSON: `exact_d_ambiguity_certificate.json`
- Theorem target: `EXACT_D_THEOREM_TARGET.md`
- Work order: `P015-W02-exact-d-proof-and-ambiguity-certificate`

## Commands

```bash
python3 problem_15_discriminant_residue_ambiguity_barrier/workstreams/P015-W02-exact-d-proof-and-ambiguity-certificate/exact_d_ambiguity_verifier.py --self-test
python3 problem_15_discriminant_residue_ambiguity_barrier/workstreams/P015-W02-exact-d-proof-and-ambiguity-certificate/exact_d_ambiguity_verifier.py --input problem_15_discriminant_residue_ambiguity_barrier/workstreams/P015-W01-discriminant-residue-catalogue/discriminant_residue_catalogue_results.json
python3 -m json.tool problem_15_discriminant_residue_ambiguity_barrier/workstreams/P015-W02-exact-d-proof-and-ambiguity-certificate/exact_d_ambiguity_certificate.json >/dev/null
```

## Setup

The verifier reads W01
`workstreams/P015-W01-discriminant-residue-catalogue/discriminant_residue_catalogue_results.json`.
It does not generate new semiprimes, run Lean, run Coppersmith accounting, use
GPU/remote compute, or broaden the W01 sweep.

The self-test covers exact-D recovery and residue, high-bit, and low-bit
candidate-count checks on tiny hand-checkable inputs.

## Pass/Fail Criteria

The verifier exits successfully only after checking:

- the declared W01 summary: 15 samples, 240 rows, bit sizes `[32, 48, 64, 80,
  96]`, zero exact-D baseline failures, 195 fixed-sample ambiguity witnesses,
  and 23 cross-sample collision witnesses;
- all 15 exact-D baseline rows by recomputing that `D` is a square, `D+4N` is a
  square, parity is integral, recovered `p` and `q` multiply to `N`, and the
  recovered factors match the generated sample record;
- all 225 non-baseline rows by recomputing candidate-space counts for residue,
  high-bit, and low-bit leakage, plus the direct-interval reduction field and
  10x flag;
- 15 selected fixed-sample witnesses, one per leakage model and bit size, with
  listed candidate examples checked against row bounds and leakage predicates;
- all 10 cross-sample collision examples recorded in the W01 ambiguity
  catalogue, with each key recomputed from the full row table.

Certificate summary:

```json
{
  "all_verification_flags_passed": true,
  "selected_fixed_sample_witnesses": 15,
  "verified_cross_sample_collision_examples": 10,
  "verified_exact_d_baseline_rows": 15,
  "verified_non_baseline_rows": 225
}
```

## Claim Boundary

This artifact supports only a finite, generated-catalogue claim: explicit exact
`D` is factor-equivalent for the checked fixed `N` baseline rows, and the W01
residue/high-bit/low-bit side-information rows have independently recomputed
candidate counts plus compact ambiguity witnesses.

It does not support an ordinary RSA attack, a claim that ordinary moduli leak
`D`, practical RSA breakage, asymptotic speed-up, Coppersmith applicability,
GNFS tuning, GPU/remote-compute results, paid APIs, or private credentials.

## Paper Impact

This strengthens the paper line by replacing W01's recorded exact-D and
ambiguity summaries with an independently checked finite certificate and a
Lean-ready theorem target. It reduces reviewer risk around arithmetic recovery,
candidate-count semantics, and recorded ambiguity examples without broadening
the claim beyond the W01 generated catalogue.
