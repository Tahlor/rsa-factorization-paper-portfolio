# Source Audit

Paper: `source_interval_contracts`

## Promoted Claims

- Residue and modular-square-root summaries are barrier evidence unless an
  explicit branch, CRT precondition, nonunit gcd baseline, or endpoint theorem
  is supplied.
- Lambda/cofactor and phi/lambda summaries are promoted only when source fields
  and finite candidate checks are explicit.
- Discriminant-residue summaries remain ambiguity evidence when multiple
  candidate discriminants share the same interval/residue predicate.
- Reciprocal and quotient summaries reduce to explicit interval endpoint
  contracts; they are not independent public factoring methods.
- Source labels are part of the theorem statement: public rewrites, supplied
  leaks, exact certificates, and direct interval enumeration are kept separate.

## Exact Local Support

| Claim area | Promoted nodes | Supporting local artifacts |
| --- | --- | --- |
| Modular square-root ambiguity | P062 | `resources/claim_artifacts/problem_62_modular_sqrt_lift_ambiguity_lean_gate/workstreams/P062-W01-final-row-ambiguity-lean-gate/final_row_public_predicate_witnesses.lean`; `resources/claim_artifacts/problem_62_modular_sqrt_lift_ambiguity_lean_gate/workstreams/P062-W01-final-row-ambiguity-lean-gate/replay_summary.json`; `resources/claim_artifacts/problem_62_modular_sqrt_lift_ambiguity_lean_gate/workstreams/P062-W01-final-row-ambiguity-lean-gate/coverage_table.md` |
| CRT branch-product barrier | P075 | `resources/claim_artifacts/problem_75_modular_sqrt_crt_branch_product_gate/workstreams/P075-W01-crt-composed-branch-product-gate/crt_composed_branch_product_gate.lean`; `resources/claim_artifacts/problem_75_modular_sqrt_crt_branch_product_gate/workstreams/P075-W01-crt-composed-branch-product-gate/crt_composed_branch_product_replay.json`; `resources/claim_artifacts/problem_75_modular_sqrt_crt_branch_product_gate/workstreams/P075-W02-crt-public-predicate-product-lemma/crt_public_predicate_product_lemma.lean` |
| Nonunit CRT and residue preconditions | P086, P076 | `resources/claim_artifacts/problem_86_modular_sqrt_nonunit_crt_precondition_gate/workstreams/P086-W01-sqrt-nonunit-crt-precondition-replay/SqrtNonunitCrtPreconditionGate.lean`; `resources/claim_artifacts/problem_86_modular_sqrt_nonunit_crt_precondition_gate/workstreams/P086-W01-sqrt-nonunit-crt-precondition-replay/sqrt_nonunit_crt_precondition_replay.json`; `resources/claim_artifacts/problem_76_nonunit_product_residue_gcd_precondition_gate/workstreams/P076-W01-nonunit-product-residue-gcd-precondition-gate/NonunitProductResidueGcdGate.lean`; `resources/claim_artifacts/problem_76_nonunit_product_residue_gcd_precondition_gate/workstreams/P076-W01-nonunit-product-residue-gcd-precondition-gate/nonunit_product_residue_gcd_gate_report.json` |
| Public product-residue multiplicity | P070 | `resources/claim_artifacts/problem_70_public_product_residue_multiplicity_lean_barrier/workstreams/P070-W01-public-product-residue-multiplicity-lean-barrier/PublicProductResidueMultiplicity.lean`; `resources/claim_artifacts/problem_70_public_product_residue_multiplicity_lean_barrier/workstreams/P070-W01-public-product-residue-multiplicity-lean-barrier/p056_product_only_replay.json`; `resources/claim_artifacts/problem_70_public_product_residue_multiplicity_lean_barrier/workstreams/P070-W02-unit-projection-bijection-lean-theorem/UnitProjectionBijection.lean` |
| Lambda/cofactor and dual-source phi/lambda gates | P074, P088 | `resources/claim_artifacts/problem_74_lambda_cofactor_divisor_set_formal_gate/workstreams/P074-W01-lambda-cofactor-divisor-set-formal-gate/LambdaCofactorGate.lean`; `resources/claim_artifacts/problem_74_lambda_cofactor_divisor_set_formal_gate/workstreams/P074-W01-lambda-cofactor-divisor-set-formal-gate/replay_report.json`; `resources/claim_artifacts/problem_88_phi_lambda_dual_source_consistency_gate/workstreams/P088-W01-dual-source-consistency-gate/DualSourceConsistencyGate.lean`; `resources/claim_artifacts/problem_88_phi_lambda_dual_source_consistency_gate/workstreams/P088-W01-dual-source-consistency-gate/replay_report.json` |
| Discriminant-residue ambiguity | P026 | `resources/claim_artifacts/problem_26_discriminant_residue_ambiguity_lower_bound/workstreams/P026-W01-residue-ambiguity-family/residue_ambiguity_witnesses.json`; `resources/claim_artifacts/problem_26_discriminant_residue_ambiguity_lower_bound/workstreams/P026-W01-residue-ambiguity-family/THEOREM_TARGET.md`; `resources/claim_artifacts/problem_26_discriminant_residue_ambiguity_lower_bound/workstreams/P026-W02-residue-candidate-lean-formalization/residue_candidate_certificate.lean` |
| Reciprocal, quotient, and endpoint contracts | P029, P031, P063 | `resources/claim_artifacts/problem_29_reciprocal_quotient_interval_exactness_theorem/workstreams/P029-W01-reciprocal-floor-interval-exactness/reciprocal_floor_interval_exactness.lean`; `resources/claim_artifacts/problem_29_reciprocal_quotient_interval_exactness_theorem/workstreams/P029-W01-reciprocal-floor-interval-exactness/reciprocal_floor_p019_replay.json`; `resources/claim_artifacts/problem_29_reciprocal_quotient_interval_exactness_theorem/workstreams/P029-W02-quotient-square-interval-exactness/quotient_square_interval_exactness.lean`; `resources/claim_artifacts/problem_29_reciprocal_quotient_interval_exactness_theorem/workstreams/P029-W02-quotient-square-interval-exactness/quotient_square_p019_replay.json`; `resources/claim_artifacts/problem_31_quotient_square_root_endpoint_kernel/workstreams/P031-W01-sqrt-free-endpoint-kernel/sqrt_free_endpoint_kernel.lean`; `resources/claim_artifacts/problem_63_reciprocal_quotient_interval_composition_kernel/workstreams/P063-W01-reciprocal-band-composition-kernel/reciprocal_band_composition_kernel.lean`; `resources/claim_artifacts/problem_63_reciprocal_quotient_interval_composition_kernel/workstreams/P063-W02-quotient-band-witness-composition-kernel/quotient_band_witness_composition_kernel.lean` |
| Leakage/source taxonomy | P027 | `resources/claim_artifacts/problem_27_leakage_source_taxonomy_gate/workstreams/P027-W01-leakage-source-taxonomy-json/leakage_source_taxonomy.py`; `resources/claim_artifacts/problem_27_leakage_source_taxonomy_gate/workstreams/P027-W01-leakage-source-taxonomy-json/leakage_source_taxonomy_report.json` |

## Evidence Snapshot

- `resources/selected_evidence/` contains 304 selected-record evidence files.
- `resources/claim_artifacts/` contains 164 resolved proof, replay, fixture,
  report, and package files.
- `resources/selected_records.md` lists selected records and declared evidence.
- `resources/manifest.json`, `resources/evidence_index.json`,
  `resources/graph_slice.json`, and `resources/manuscript_outline.md` match the
  source handoff and original candidate package byte-for-byte by SHA256.

## Replay and Verification Commands Recorded Upstream

The local result files record these representative commands. They are included
as provenance for promoted claims; the paper build gate is listed separately in
the worker verification log.

```sh
python3 problem_62_modular_sqrt_lift_ambiguity_lean_gate/workstreams/P062-W01-final-row-ambiguity-lean-gate/replay_emit_final_row_ambiguity.py --self-test
lean problem_62_modular_sqrt_lift_ambiguity_lean_gate/workstreams/P062-W01-final-row-ambiguity-lean-gate/final_row_public_predicate_witnesses.lean
python3 problem_75_modular_sqrt_crt_branch_product_gate/workstreams/P075-W01-crt-composed-branch-product-gate/replay_crt_composed_branch_product_gate.py --self-test
lean problem_75_modular_sqrt_crt_branch_product_gate/workstreams/P075-W01-crt-composed-branch-product-gate/crt_composed_branch_product_gate.lean
python3 problem_86_modular_sqrt_nonunit_crt_precondition_gate/workstreams/P086-W01-sqrt-nonunit-crt-precondition-replay/replay_sqrt_nonunit_crt_precondition.py --self-test
lean problem_86_modular_sqrt_nonunit_crt_precondition_gate/workstreams/P086-W01-sqrt-nonunit-crt-precondition-replay/SqrtNonunitCrtPreconditionGate.lean
python3 problem_76_nonunit_product_residue_gcd_precondition_gate/workstreams/P076-W01-nonunit-product-residue-gcd-precondition-gate/nonunit_product_residue_gcd_gate.py --self-test
lean problem_76_nonunit_product_residue_gcd_precondition_gate/workstreams/P076-W01-nonunit-product-residue-gcd-precondition-gate/NonunitProductResidueGcdGate.lean
lean problem_70_public_product_residue_multiplicity_lean_barrier/workstreams/P070-W01-public-product-residue-multiplicity-lean-barrier/PublicProductResidueMultiplicity.lean
python3 problem_70_public_product_residue_multiplicity_lean_barrier/workstreams/P070-W01-public-product-residue-multiplicity-lean-barrier/replay_p056_product_only.py --write-json
lean problem_74_lambda_cofactor_divisor_set_formal_gate/workstreams/P074-W01-lambda-cofactor-divisor-set-formal-gate/LambdaCofactorGate.lean
python3 problem_74_lambda_cofactor_divisor_set_formal_gate/workstreams/P074-W01-lambda-cofactor-divisor-set-formal-gate/replay_lambda_cofactor_gate.py --self-test
python3 problem_88_phi_lambda_dual_source_consistency_gate/workstreams/P088-W01-dual-source-consistency-gate/dual_source_consistency_replay.py --self-test
lean problem_88_phi_lambda_dual_source_consistency_gate/workstreams/P088-W01-dual-source-consistency-gate/DualSourceConsistencyGate.lean
python3 problem_26_discriminant_residue_ambiguity_lower_bound/workstreams/P026-W01-residue-ambiguity-family/extract_residue_ambiguity_family.py --self-test
lean problem_26_discriminant_residue_ambiguity_lower_bound/workstreams/P026-W02-residue-candidate-lean-formalization/residue_candidate_certificate.lean
lean problem_29_reciprocal_quotient_interval_exactness_theorem/workstreams/P029-W01-reciprocal-floor-interval-exactness/reciprocal_floor_interval_exactness.lean
python3 problem_29_reciprocal_quotient_interval_exactness_theorem/workstreams/P029-W01-reciprocal-floor-interval-exactness/replay_reciprocal_floor_p019.py --write-json
lean problem_29_reciprocal_quotient_interval_exactness_theorem/workstreams/P029-W02-quotient-square-interval-exactness/quotient_square_interval_exactness.lean
python3 problem_29_reciprocal_quotient_interval_exactness_theorem/workstreams/P029-W02-quotient-square-interval-exactness/replay_quotient_square_p019.py --write-json
lean problem_31_quotient_square_root_endpoint_kernel/workstreams/P031-W01-sqrt-free-endpoint-kernel/sqrt_free_endpoint_kernel.lean
lean problem_63_reciprocal_quotient_interval_composition_kernel/workstreams/P063-W01-reciprocal-band-composition-kernel/reciprocal_band_composition_kernel.lean
lean problem_63_reciprocal_quotient_interval_composition_kernel/workstreams/P063-W02-quotient-band-witness-composition-kernel/quotient_band_witness_composition_kernel.lean
python3 problem_27_leakage_source_taxonomy_gate/workstreams/P027-W01-leakage-source-taxonomy-json/leakage_source_taxonomy.py --self-test
```

## Machine-Checked Local Summaries

- P062 replay: 30 rows, 90 checked theorem-shaped rows, zero fixture
  mismatches, all verification flags true.
- P075 replay: four distinct branch residues modulo 62208, zero mismatches.
- P086 replay: 44 rows, 24 coprime CRT ambiguity rows, 20 nonunit direct-gcd
  rows, zero classification mismatches, self-tests passed.
- P076 replay: 26 rows, 10 unit rows, 16 nonunit rows, zero classification
  mismatches, self-tests passed.
- P070 replay: 12 product-only rows, all checks passed, zero count mismatches.
- P074 replay: 2 rows, zero mismatches, no missing source-field blockers.
- P088 replay: 6 rows, 2 accepted, 4 rejected, zero baseline/reason
  mismatches.
- P026 replay: 15 witnesses across 32-, 48-, 64-, 80-, and 96-bit rows with
  minimum recomputed congruence count 67,104,768.
- P029 replays: 396 reciprocal rows and 396 quotient rows, zero mismatches in
  each, checking intervals, widths, and expected-factor containment.
- P027 taxonomy: 40 templates, zero mismatches, with source classes preserved.

## Checked External Sources

Live source checks on 2026-05-27 used:

- RSA original paper: `https://people.csail.mit.edu/rivest/Rsapaper.pdf`
- Handbook of Applied Cryptography: `https://cacr.uwaterloo.ca/hac/`
- Shoup, Computational Introduction to Number Theory and Algebra:
  `https://shoup.net/ntb/`
- IACR CryptoDB record for Coppersmith's small-root paper:
  `https://www.iacr.org/cryptodb/data/paper.php?pubkey=2167`

These sources support only standard background: RSA semiprimes, Euler phi,
Carmichael-style private summaries, congruences, CRT, modular square roots,
and known lattice/small-root context. They do not supply or contradict the
local source-contract packaging claim.

## Excluded Claims

- No new interval-generation method is claimed.
- No hidden leakage discovery is claimed.
- No public endpoint table is claimed to factor RSA without an endpoint
  theorem or supplied nonpublic source.
