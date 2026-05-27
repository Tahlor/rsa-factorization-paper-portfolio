# Source Audit

Paper: `cross_family_controls`

## Promoted Claims

- P751 supports guard-cutset mapping for composite non-evidence closures.
  - Artifacts: `resources/claim_artifacts/problem_751_p679_composite_guard_cutset_lean_surface/workstreams/P751-W01-p679-composite-guard-cutset-lean-surface/RESULT.md`, `report.json`, `guard_cutset_rows.csv`, and `P679CompositeGuardCutset.lean`.
  - Recorded checks: `lean problem_751_p679_composite_guard_cutset_lean_surface/workstreams/P751-W01-p679-composite-guard-cutset-lean-surface/P679CompositeGuardCutset.lean`; `python3 -m json.tool problem_751_p679_composite_guard_cutset_lean_surface/workstreams/P751-W01-p679-composite-guard-cutset-lean-surface/report.json`.
- P746 supports aggregate/count signature nonpromotion.
  - Artifacts: `resources/claim_artifacts/problem_746_p679_aggregate_count_signature_nonpromotion_falsifier/workstreams/P746-W01-p679-aggregate-count-signature-nonpromotion-falsifier/RESULT.md`, `report.json`, `aggregate_count_signature_rows.csv`, and `P679AggregateCountSignatureNonpromotion.lean`.
  - Recorded checks: `lean problem_746_p679_aggregate_count_signature_nonpromotion_falsifier/workstreams/P746-W01-p679-aggregate-count-signature-nonpromotion-falsifier/P679AggregateCountSignatureNonpromotion.lean`; `python3 -m json.tool problem_746_p679_aggregate_count_signature_nonpromotion_falsifier/workstreams/P746-W01-p679-aggregate-count-signature-nonpromotion-falsifier/report.json`.
- P078 supports the close-prime square-method first-success positive control.
  - Artifacts: `resources/claim_artifacts/problem_78_close_prime_square_method_first_success_lean_gate/workstreams/P078-W01-close-prime-first-success-lean-replay/RESULT.md`, `close_prime_recurrence_first_success.lean`, `p055_replay_report.json`, and `replay_p055_close_prime_square_gate.py`.
  - Recorded checks: `lean problem_78_close_prime_square_method_first_success_lean_gate/workstreams/P078-W01-close-prime-first-success-lean-replay/close_prime_recurrence_first_success.lean`; `python3 problem_78_close_prime_square_method_first_success_lean_gate/workstreams/P078-W01-close-prime-first-success-lean-replay/replay_p055_close_prime_square_gate.py --write-json`.
- P355 supports missing-identity blocker classes.
  - Artifacts: `resources/claim_artifacts/problem_355_cross_family_missing_identity_blocker_lean_surface/workstreams/P355-W01-cross-family-missing-identity-blocker-lean-surface/p355_cross_family_missing_identity_blocker_lean_surface_report.json`, `p355_constructor_count_table.csv`, and `P355CrossFamilyMissingIdentityBlockerLeanSurface.lean`; source claim file `resources/selected_evidence/prime_factorization/rsa_factorization/problem_355_cross_family_missing_identity_blocker_lean_surface/CLAIMS.yaml`.
  - Recorded checks: `lean problem_355_cross_family_missing_identity_blocker_lean_surface/workstreams/P355-W01-cross-family-missing-identity-blocker-lean-surface/P355CrossFamilyMissingIdentityBlockerLeanSurface.lean`; `python3 problem_355_cross_family_missing_identity_blocker_lean_surface/workstreams/P355-W01-cross-family-missing-identity-blocker-lean-surface/p355_cross_family_missing_identity_blocker_lean_surface.py --self-test --update-manifest`.
- P403, P411, and P412 support cross-family theorem indexes and fail-closed
  mutation suites.
  - P403 artifacts: `resources/claim_artifacts/problem_403_cross_family_positive_control_theorem_index/workstreams/P403-W01-positive-control-theorem-index/RESULT.md`, `p403_positive_control_theorem_index_report.json`, `p403_positive_control_theorem_index.csv`, and `P403PositiveControlTheoremIndex.lean`.
  - P411 artifacts: `resources/claim_artifacts/problem_411_cross_family_positive_control_theorem_mutation_suite/workstreams/P411-W01-p403-theorem-mutation-suite/RESULT.md`, `p411_p403_theorem_mutation_report.json`, and `p411_p403_theorem_mutation_matrix.csv`.
  - P412 artifacts: `resources/claim_artifacts/problem_412_cross_family_positive_control_theorem_mutation_suite/workstreams/P412-W01-p403-theorem-mutation-fail-closed-suite/RESULT.md`, `p412_p403_theorem_mutation_fail_closed_report.json`, and `p412_p403_theorem_mutation_matrix.csv`.
  - Recorded checks include the P403 Lean check and the P411/P412 `--self-test --update-manifest` commands listed in the corresponding `RESULT.md` files.
- P409, P427, and P435 support public/private positive-control risk mutation
  handling.
  - P409 artifacts: `resources/claim_artifacts/problem_409_public_private_positive_control_risk_lean_surface/workstreams/P409-W01-p383-public-private-risk-lean-surface/RESULT.md`, `p409_p383_public_private_risk_surface_report.json`, `p409_p383_reviewer_risk_table.csv`, `p409_p383_row_class_projection.csv`, and `P409PublicPrivateRiskSurface.lean`.
  - P427 artifacts: `resources/claim_artifacts/problem_427_public_private_positive_control_risk_mutation_suite/workstreams/P427-W01-p409-risk-public-private-mutation-suite/RESULT.md`, `p427_p409_risk_public_private_mutation_report.json`, `p427_p409_risk_public_private_mutation_matrix.csv`, and `p427_p409_risk_class_summary.csv`.
  - P435 artifacts: `resources/claim_artifacts/problem_435_public_private_risk_mutation_lean_surface/workstreams/P435-W01-p427-risk-mutation-lean-surface/p435_p427_risk_mutation_lean_surface_report.json`, `p435_p427_risk_mutation_theorem_index.csv`, and `P435PublicPrivateRiskMutationLeanSurface.lean`.
  - Recorded checks include the P409/P435 Lean checks and the P427 `--self-test --update-manifest` command listed in the corresponding result/report files.
- P642 supports retained bridge manifest soundness.
  - Artifacts: `resources/claim_artifacts/problem_642_retained_bridge_manifest_soundness_theorem/workstreams/P642-W01-retained-bridge-manifest-soundness-theorem/RESULT.md`, `report.json`, `retained_bridge_manifest_rows.csv`, `RetainedBridgeManifestSoundness.lean`, and `build_bridge_manifest.py`.
  - Recorded checks: `lean problem_642_retained_bridge_manifest_soundness_theorem/workstreams/P642-W01-retained-bridge-manifest-soundness-theorem/RetainedBridgeManifestSoundness.lean`; `python3 -m json.tool problem_642_retained_bridge_manifest_soundness_theorem/workstreams/P642-W01-retained-bridge-manifest-soundness-theorem/report.json`.

## Evidence Snapshot

- `resources/selected_evidence/` contains 88 selected-record evidence files.
- `resources/claim_artifacts/` contains 66 representative claim-artifact files
  across 19 artifact directories.
- `resources/selected_records.md` lists selected records and declared evidence.

## Checked External Sources

Only standard RSA, number-theory, and Lean references are used as background:
Rivest--Shamir--Adleman for RSA, Menezes--van Oorschot--Vanstone and Shoup for
standard number-theoretic cryptography background, and de Moura--Kong--Avigad--van
Doorn--von Raumer for Lean. Live source checks on 2026-05-27 found no external
source needed for the local method claims; the paper does not depend on a new
external cryptanalytic claim.

## Excluded Claims

- No new cryptanalytic result is claimed.
- Dashboard organization and context packing are not treated as factor
  evidence.
- Aggregate counts and digests are not treated as substitutes for row-local
  payloads.
- The package does not claim that the local artifact names or dashboard
  categories are standard terminology outside this portfolio.
