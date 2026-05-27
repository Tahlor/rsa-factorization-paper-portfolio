# P642-W01 Result

Status: pass.

## Artifact

Built a CPU-local retained-bridge manifest checker for the eight named
predecessor bridge families P615, P616, P617, P618, P619, P621, P622, and P623.
The builder loads exactly the assigned predecessor bridge reports and fixture
JSON files, validates the fixture JSONs with the local P011 validator, emits one
normalized row per bridge family, and writes a Std-only Lean skeleton proving
the common finite manifest predicate over the normalized rows.

Generated files:

- `build_bridge_manifest.py`
- `retained_bridge_manifest_rows.csv`
- `report.json`
- `RetainedBridgeManifestSoundness.lean`

## Commands Run

```bash
python3 problem_642_retained_bridge_manifest_soundness_theorem/workstreams/P642-W01-retained-bridge-manifest-soundness-theorem/build_bridge_manifest.py --p615-report problem_615_cfrac_retained_certificate_proof_carrying_bridge/workstreams/P615-W01-cfrac-retained-certificate-proof-carrying-bridge/report.json --p615-fixtures problem_615_cfrac_retained_certificate_proof_carrying_bridge/workstreams/P615-W01-cfrac-retained-certificate-proof-carrying-bridge/p545_p011_retained_certificate_fixtures.json --p616-report problem_616_prime_lattice_retained_dependency_proof_carrying_bridge/workstreams/P616-W01-prime-lattice-retained-dependency-proof-carrying-bridge/report.json --p616-fixtures problem_616_prime_lattice_retained_dependency_proof_carrying_bridge/workstreams/P616-W01-prime-lattice-retained-dependency-proof-carrying-bridge/p546_p011_retained_dependency_fixtures.json --p617-report problem_617_coppersmith_retained_exact_root_factor_certificate_bridge/workstreams/P617-W01-coppersmith-retained-exact-root-factor-certificate-bridge/report.json --p617-fixtures problem_617_coppersmith_retained_exact_root_factor_certificate_bridge/workstreams/P617-W01-coppersmith-retained-exact-root-factor-certificate-bridge/p519_p011_exact_root_fixtures.json --p618-report problem_618_multiplier_retained_direct_gcd_proof_carrying_bridge/workstreams/P618-W01-multiplier-retained-direct-gcd-proof-carrying-bridge/report.json --p618-fixtures problem_618_multiplier_retained_direct_gcd_proof_carrying_bridge/workstreams/P618-W01-multiplier-retained-direct-gcd-proof-carrying-bridge/multiplier_p011_direct_product_fixtures.json --p619-report problem_619_square_gap_retained_exact_witness_factor_certificate_bridge/workstreams/P619-W01-square-gap-retained-exact-witness-factor-certificate-bridge/report.json --p619-fixtures problem_619_square_gap_retained_exact_witness_factor_certificate_bridge/workstreams/P619-W01-square-gap-retained-exact-witness-factor-certificate-bridge/p562_p011_exact_witness_fixtures.json --p621-report problem_621_residue_retained_crt_lift_factor_certificate_bridge/workstreams/P621-W01-residue-retained-crt-lift-factor-certificate-bridge/report.json --p621-fixtures problem_621_residue_retained_crt_lift_factor_certificate_bridge/workstreams/P621-W01-residue-retained-crt-lift-factor-certificate-bridge/residue_p011_direct_product_fixtures.json --p622-report problem_622_carry_retained_nonlinear_singleton_factor_certificate_bridge/workstreams/P622-W01-carry-retained-nonlinear-singleton-factor-certificate-bridge/report.json --p622-fixtures problem_622_carry_retained_nonlinear_singleton_factor_certificate_bridge/workstreams/P622-W01-carry-retained-nonlinear-singleton-factor-certificate-bridge/carry_p011_direct_product_fixtures.json --p623-report problem_623_phi_lambda_retained_exact_leakage_factor_certificate_bridge/workstreams/P623-W01-phi-lambda-retained-exact-leakage-factor-certificate-bridge/report.json --p623-fixtures problem_623_phi_lambda_retained_exact_leakage_factor_certificate_bridge/workstreams/P623-W01-phi-lambda-retained-exact-leakage-factor-certificate-bridge/phi_lambda_p011_direct_product_fixtures.json --p632-report problem_632_cross_family_retained_certificate_mutation_invariant/workstreams/P632-W01-cross-family-retained-certificate-mutation-invariant/report.json --out-json problem_642_retained_bridge_manifest_soundness_theorem/workstreams/P642-W01-retained-bridge-manifest-soundness-theorem/report.json --out-csv problem_642_retained_bridge_manifest_soundness_theorem/workstreams/P642-W01-retained-bridge-manifest-soundness-theorem/retained_bridge_manifest_rows.csv --out-lean problem_642_retained_bridge_manifest_soundness_theorem/workstreams/P642-W01-retained-bridge-manifest-soundness-theorem/RetainedBridgeManifestSoundness.lean
lean problem_642_retained_bridge_manifest_soundness_theorem/workstreams/P642-W01-retained-bridge-manifest-soundness-theorem/RetainedBridgeManifestSoundness.lean
python3 -m json.tool problem_642_retained_bridge_manifest_soundness_theorem/workstreams/P642-W01-retained-bridge-manifest-soundness-theorem/report.json >/tmp/p642_retained_bridge_manifest_report_check.json
```

## Checked Totals

- `bridge_count=8`
- `p011_fixture_family_count=8`
- `fixture_case_count=571`
- `accepted_p011_validator_case_count=571`
- `missing_report_count=0`
- `missing_fixture_count=0`
- `retained_payload_missing_count=0`
- `search_counter_total=0`
- `unsupported_factor_claims_total=0`
- `invalid_fixture_output_total=0`
- `invented_counter_count=0`
- `blocker_row_count=0`

The CSV has one header plus exactly eight normalized bridge rows.

## Claim Boundary

This artifact verifies only the finite manifest predicate over the eight
completed local toy bridge reports and their existing P011 fixture JSON files.
It does not generate relations, discover dependencies, run factor search, run
Coppersmith/lattice/GNFS tooling, discover leakage, recover public-N factors, or
claim a practical RSA break.

## P632 Boundary

P632 is used only as a boundary-separation check. P632 covers post-bridge
mutation-suite reports; P642 covers retained bridge reports and does not replay
P632 mutation rows.
