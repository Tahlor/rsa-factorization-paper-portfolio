# Source Audit: Fermat, Square-Gap, Carry, and Mixed-Radix Barriers

Original evidence root: `/home/ubuntu/Projects/prime_factorization`.

This audit lists only claims promoted in `paper.tex`.  The manuscript excludes
any practical RSA break, new factoring algorithm, hidden ordinary-RSA leakage
source, asymptotic speedup, GNFS tuning result, GPU/remote-compute result, or
Coppersmith/lattice attack not present in the local artifacts.

## Handoff Sources

- Assignment and shared instructions:
  `/home/ubuntu/Projects/rsa-factorization-paper-portfolio/worker_prompts/SHARED.md`
  and
  `/home/ubuntu/Projects/rsa-factorization-paper-portfolio/worker_prompts/fermat_carry_gap_barriers.md`.
- Folder resource pack:
  `/home/ubuntu/Projects/rsa-factorization-paper-portfolio/papers/fermat_carry_gap_barriers/resources/README.md`,
  `resources/manifest.json`, `resources/evidence_index.json`,
  `resources/graph_slice.json`, and `resources/manuscript_outline.md`.

## Promoted Claims and Local Evidence

### P011: proof-carrying factor certificate kernel

Promoted claim: P011 verifies supplied factor certificates and toy fixtures,
but does not generate factors.

Evidence:

- `prime_factorization/rsa_factorization/problem_11_proof_carrying_factor_certificate_kernel/CLAIMS.yaml`
- `prime_factorization/rsa_factorization/problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W01-factor-certificate-kernel/factor_certificate_kernel.lean`
- `prime_factorization/rsa_factorization/problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W01-factor-certificate-kernel/RESULT.md`
- `prime_factorization/rsa_factorization/problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W02-certificate-format-spec/CERTIFICATE_FORMAT.md`
- `prime_factorization/rsa_factorization/problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W02-certificate-format-spec/validate_certificates.py`
- `prime_factorization/rsa_factorization/problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W03-json-to-lean-fixture-emitter/generated_w02_fixtures.lean`
- `prime_factorization/rsa_factorization/problem_11_proof_carrying_factor_certificate_kernel/artifacts/manifest.json`

Representative verification recorded upstream:

- `lean problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W01-factor-certificate-kernel/factor_certificate_kernel.lean`
- `python3 problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W02-certificate-format-spec/validate_certificates.py problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W02-certificate-format-spec/*.json`
- `lean problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W03-json-to-lean-fixture-emitter/generated_w02_fixtures.lean`

### P025: balanced-gap Fermat offset lower bound

Promoted claim: under explicit finite gap and balance hypotheses, P025 proves
a lower bound on the Fermat scan offset and supplies deterministic toy rows.

Evidence:

- `prime_factorization/rsa_factorization/problem_25_balanced_gap_fermat_offset_lower_bound/CLAIMS.yaml`
- `prime_factorization/rsa_factorization/problem_25_balanced_gap_fermat_offset_lower_bound/workstreams/P025-W01-balanced-gap-offset-lower-bound/balanced_gap_offset_lower_bound.lean`
- `prime_factorization/rsa_factorization/problem_25_balanced_gap_fermat_offset_lower_bound/workstreams/P025-W01-balanced-gap-offset-lower-bound/generate_balanced_gap_fixtures.py`
- `prime_factorization/rsa_factorization/problem_25_balanced_gap_fermat_offset_lower_bound/workstreams/P025-W01-balanced-gap-offset-lower-bound/balanced_gap_fixtures.json`
- `prime_factorization/rsa_factorization/problem_25_balanced_gap_fermat_offset_lower_bound/workstreams/P025-W01-balanced-gap-offset-lower-bound/RESULT.md`
- `prime_factorization/rsa_factorization/problem_25_balanced_gap_fermat_offset_lower_bound/artifacts/manifest.json`

Representative verification recorded upstream:

- `lean problem_25_balanced_gap_fermat_offset_lower_bound/workstreams/P025-W01-balanced-gap-offset-lower-bound/balanced_gap_offset_lower_bound.lean`
- `python3 problem_25_balanced_gap_fermat_offset_lower_bound/workstreams/P025-W01-balanced-gap-offset-lower-bound/generate_balanced_gap_fixtures.py --self-test --write-json`
- `python3 -m json.tool problem_25_balanced_gap_fermat_offset_lower_bound/workstreams/P025-W01-balanced-gap-offset-lower-bound/balanced_gap_fixtures.json >/dev/null`

### P013: Fermat first-success minimal-pair certificate

Promoted claim: P013 supplies a finite Lean-checked first-success certificate
that turns a minimal eligible odd factor-pair midpoint into exact Fermat
endpoint evidence, with deterministic toy-semiprime fixtures.  It does not
generate factors or assert a distributional prime-gap theorem.

Evidence:

- `prime_factorization/rsa_factorization/problem_13_fermat_first_success_minimal_pair_certificate/CLAIMS.yaml`
- `prime_factorization/rsa_factorization/problem_13_fermat_first_success_minimal_pair_certificate/STATUS.md`
- `prime_factorization/rsa_factorization/problem_13_fermat_first_success_minimal_pair_certificate/workstreams/P013-W01-minimal-pair-fermat-certificate/minimal_pair_fermat_certificate.lean`
- `prime_factorization/rsa_factorization/problem_13_fermat_first_success_minimal_pair_certificate/workstreams/P013-W01-minimal-pair-fermat-certificate/minimal_pair_fixture.py`
- `prime_factorization/rsa_factorization/problem_13_fermat_first_success_minimal_pair_certificate/artifacts/P013-W01-minimal-pair-fixture.json`
- `prime_factorization/rsa_factorization/problem_13_fermat_first_success_minimal_pair_certificate/workstreams/P013-W02-odd-positive-side-condition-closure/odd_positive_side_condition_closure.lean`
- `prime_factorization/rsa_factorization/problem_13_fermat_first_success_minimal_pair_certificate/artifacts/manifest.json`

Representative verification recorded upstream:

- `lean problem_13_fermat_first_success_minimal_pair_certificate/workstreams/P013-W01-minimal-pair-fermat-certificate/minimal_pair_fermat_certificate.lean`
- `python3 problem_13_fermat_first_success_minimal_pair_certificate/workstreams/P013-W01-minimal-pair-fermat-certificate/minimal_pair_fixture.py`
- `python3 -m json.tool problem_13_fermat_first_success_minimal_pair_certificate/artifacts/P013-W01-minimal-pair-fixture.json >/dev/null`
- `lean problem_13_fermat_first_success_minimal_pair_certificate/workstreams/P013-W02-odd-positive-side-condition-closure/odd_positive_side_condition_closure.lean`

### P012: independent mixed-radix leakage thresholds

Promoted claim: the tested supplied mixed-radix residues define finite CRT
candidate classes in the W01 grid; the W01 proxy did not justify a lattice
follow-up.

Evidence:

- `prime_factorization/rsa_factorization/problem_12_independent_mixed_radix_leakage_thresholds/CLAIMS.yaml`
- `prime_factorization/rsa_factorization/problem_12_independent_mixed_radix_leakage_thresholds/workstreams/P012-W01-independent-mixed-radix-threshold-catalogue/mixed_radix_threshold_catalogue.py`
- `prime_factorization/rsa_factorization/problem_12_independent_mixed_radix_leakage_thresholds/workstreams/P012-W01-independent-mixed-radix-threshold-catalogue/mixed_radix_threshold_results.json`
- `prime_factorization/rsa_factorization/problem_12_independent_mixed_radix_leakage_thresholds/workstreams/P012-W01-independent-mixed-radix-threshold-catalogue/RESULT.md`
- `prime_factorization/rsa_factorization/problem_12_independent_mixed_radix_leakage_thresholds/workstreams/P012-W02-mixed-radix-residue-semantics-barrier/PROOF_NOTE.md`
- `prime_factorization/rsa_factorization/problem_12_independent_mixed_radix_leakage_thresholds/workstreams/P012-W02-mixed-radix-residue-semantics-barrier/mixed_radix_semantics_check.py`
- `prime_factorization/rsa_factorization/problem_12_independent_mixed_radix_leakage_thresholds/workstreams/P012-W02-mixed-radix-residue-semantics-barrier/mixed_radix_semantics_check.json`
- `prime_factorization/rsa_factorization/problem_12_independent_mixed_radix_leakage_thresholds/workstreams/P012-W02-mixed-radix-residue-semantics-barrier/RESULT.md`

Representative verification recorded upstream:

- `python3 problem_12_independent_mixed_radix_leakage_thresholds/workstreams/P012-W01-independent-mixed-radix-threshold-catalogue/mixed_radix_threshold_catalogue.py --self-test`
- `python3 problem_12_independent_mixed_radix_leakage_thresholds/workstreams/P012-W02-mixed-radix-residue-semantics-barrier/mixed_radix_semantics_check.py`
- `python3 -m json.tool problem_12_independent_mixed_radix_leakage_thresholds/workstreams/P012-W02-mixed-radix-residue-semantics-barrier/mixed_radix_semantics_check.json >/dev/null`

### P034 and P017: multiplier Fermat offset transfer

Promoted claim: supplied factor pairs for \(kN\) have exact Fermat offset
semantics; the retained P017 multiplier rows replay with zero mismatches.  No
new public multiplier search is claimed.

Evidence:

- `prime_factorization/rsa_factorization/problem_34_multiplier_fermat_offset_transfer_barrier/CLAIMS.yaml`
- `prime_factorization/rsa_factorization/problem_34_multiplier_fermat_offset_transfer_barrier/workstreams/P034-W01-factor-pair-offset-transfer/factor_pair_offset_transfer.lean`
- `prime_factorization/rsa_factorization/problem_34_multiplier_fermat_offset_transfer_barrier/workstreams/P034-W01-factor-pair-offset-transfer/replay_p017_multiplier_offsets.py`
- `prime_factorization/rsa_factorization/problem_34_multiplier_fermat_offset_transfer_barrier/workstreams/P034-W01-factor-pair-offset-transfer/p017_multiplier_offset_replay.json`
- `prime_factorization/rsa_factorization/problem_34_multiplier_fermat_offset_transfer_barrier/workstreams/P034-W01-factor-pair-offset-transfer/RESULT.md`
- `prime_factorization/rsa_factorization/problem_17_public_multiplier_near_square_bias_barrier/STATUS.md`
- `prime_factorization/rsa_factorization/problem_17_public_multiplier_near_square_bias_barrier/artifacts/public_near_square_multiplier_results.json`

Representative verification recorded upstream:

- `lean problem_34_multiplier_fermat_offset_transfer_barrier/workstreams/P034-W01-factor-pair-offset-transfer/factor_pair_offset_transfer.lean`
- `python3 problem_34_multiplier_fermat_offset_transfer_barrier/workstreams/P034-W01-factor-pair-offset-transfer/replay_p017_multiplier_offsets.py --write-json`
- `python3 -m json.tool problem_34_multiplier_fermat_offset_transfer_barrier/workstreams/P034-W01-factor-pair-offset-transfer/p017_multiplier_offset_replay.json >/dev/null`

### P092, P174, P152, P259: Fermat endpoint and source-policy guards

Promoted claim: endpoint permission is retained only for exact endpoint or
payload-backed rows; public-window-only, rounding-policy-only, source-only,
aggregate, payload-deleted, and unsupported labels are denied.

Evidence:

- `prime_factorization/rsa_factorization/problem_92_public_fermat_window_policy_normal_form_gate/CLAIMS.yaml`
- `prime_factorization/rsa_factorization/problem_92_public_fermat_window_policy_normal_form_gate/workstreams/P092-W01-policy-normal-form-gate/policy_normal_form_replay_report.json`
- `prime_factorization/rsa_factorization/problem_92_public_fermat_window_policy_normal_form_gate/workstreams/P092-W01-policy-normal-form-gate/policy_normal_form.lean`
- `prime_factorization/rsa_factorization/problem_174_fermat_window_endpoint_normal_form_kernel/CLAIMS.yaml`
- `prime_factorization/rsa_factorization/problem_174_fermat_window_endpoint_normal_form_kernel/workstreams/P174-W01-fermat-endpoint-normal-form-lean-bridge/fermat_endpoint_normal_form_report.json`
- `prime_factorization/rsa_factorization/problem_174_fermat_window_endpoint_normal_form_kernel/workstreams/P174-W01-fermat-endpoint-normal-form-lean-bridge/fermat_endpoint_normal_form_bridge.lean`
- `prime_factorization/rsa_factorization/problem_152_square_gap_source_policy_lean_bridge/CLAIMS.yaml`
- `prime_factorization/rsa_factorization/problem_152_square_gap_source_policy_lean_bridge/workstreams/P152-W01-source-policy-lean-bridge/source_policy_lean_bridge_report.json`
- `prime_factorization/rsa_factorization/problem_152_square_gap_source_policy_lean_bridge/workstreams/P152-W01-source-policy-lean-bridge/source_policy_permission_theorem.lean`
- `prime_factorization/rsa_factorization/problem_259_square_gap_fermat_policy_mutation_lean_guard/CLAIMS.yaml`
- `prime_factorization/rsa_factorization/problem_259_square_gap_fermat_policy_mutation_lean_guard/workstreams/P259-W01-square-gap-fermat-policy-mutation-lean-guard/p259_w01_policy_guard_report.json`
- `prime_factorization/rsa_factorization/problem_259_square_gap_fermat_policy_mutation_lean_guard/workstreams/P259-W01-square-gap-fermat-policy-mutation-lean-guard/p259_w01_endpoint_permission_guard.lean`

Representative verification recorded upstream:

- `python3 problem_92_public_fermat_window_policy_normal_form_gate/workstreams/P092-W01-policy-normal-form-gate/policy_normal_form_gate.py --self-test`
- `lean problem_92_public_fermat_window_policy_normal_form_gate/workstreams/P092-W01-policy-normal-form-gate/policy_normal_form.lean`
- `python3 problem_174_fermat_window_endpoint_normal_form_kernel/workstreams/P174-W01-fermat-endpoint-normal-form-lean-bridge/fermat_endpoint_normal_form_replay.py --self-test`
- `lean problem_174_fermat_window_endpoint_normal_form_kernel/workstreams/P174-W01-fermat-endpoint-normal-form-lean-bridge/fermat_endpoint_normal_form_bridge.lean`
- `python3 problem_152_square_gap_source_policy_lean_bridge/workstreams/P152-W01-source-policy-lean-bridge/source_policy_lean_bridge_fixture.py --self-test`
- `lean problem_152_square_gap_source_policy_lean_bridge/workstreams/P152-W01-source-policy-lean-bridge/source_policy_permission_theorem.lean`
- `lean problem_259_square_gap_fermat_policy_mutation_lean_guard/workstreams/P259-W01-square-gap-fermat-policy-mutation-lean-guard/p259_w01_endpoint_permission_guard.lean`

### P006, P016, P055: negative Fermat/residue controls

Promoted claim: the tested adaptive filters, close-prime square recurrence,
and square-root lift predicates do not become public factoring shortcuts under
the recorded gates.

Evidence:

- `prime_factorization/rsa_factorization/problem_6_adaptive_square_gap_filter_barrier/STATUS.md`
- `prime_factorization/rsa_factorization/problem_6_adaptive_square_gap_filter_barrier/artifacts/adaptive_transcript_results.json`
- `prime_factorization/rsa_factorization/problem_6_adaptive_square_gap_filter_barrier/artifacts/adaptive_transcript_summary.md`
- `prime_factorization/rsa_factorization/problem_6_adaptive_square_gap_filter_barrier/workstreams/P006-W01-adaptive-transcript-benchmark/RESULT.md`
- `prime_factorization/rsa_factorization/problem_6_adaptive_square_gap_filter_barrier/workstreams/P006-W02-periodic-transcript-lean-barrier/periodic_transcript_barrier.lean`
- `prime_factorization/rsa_factorization/problem_16_modular_square_root_lift_gate/STATUS.md`
- `prime_factorization/rsa_factorization/problem_55_close_prime_square_method_fermat_gate/STATUS.md`

Representative verification recorded upstream:

- P006: 504 benchmark rows and 504 periodicity audits recorded in `STATUS.md`.
- P016: 192 lift-tree rows and 30 final-level ambiguity witnesses recorded in `STATUS.md`.
- P055: self-test and zero strict-reduction result recorded in `STATUS.md`.

### P008 and P021: carry-window and global carry-chain barriers

Promoted claim: the named local carry windows retain ambiguity, and the tested
public global carry-prefix route exhibits branch growth rather than usable
public factor-bit extraction.

Evidence:

- `prime_factorization/rsa_factorization/problem_8_carry_propagation_window_barrier/STATUS.md`
- `prime_factorization/rsa_factorization/problem_8_carry_propagation_window_barrier/CLAIMS.yaml`
- `prime_factorization/rsa_factorization/problem_21_global_carry_chain_consistency_barrier/STATUS.md`
- `prime_factorization/rsa_factorization/problem_21_global_carry_chain_consistency_barrier/CLAIMS.yaml`

Representative verification recorded upstream:

- P008: all-width local ambiguity theorem and width 2--10 checker/table cross-check recorded in `STATUS.md`.
- P021: 24/32-bit exact rows and 40/48-bit cutoff branch-growth rows recorded in `STATUS.md`.

### P123, P222, and P295: supplied-bit and mixed-radix permission compaction

Promoted claim: supplied mixed-radix and supplied-bit rows are not promoted as
independent public hints unless retained endpoint payload or direct
divisibility evidence is present.

Evidence:

- `prime_factorization/rsa_factorization/problem_123_mixed_radix_leakage_public_source_boundary_gate/STATUS.md`
- `prime_factorization/rsa_factorization/problem_222_supplied_bit_mixed_radix_permission_compaction/CLAIMS.yaml`
- `prime_factorization/rsa_factorization/problem_222_supplied_bit_mixed_radix_permission_compaction/workstreams/P222-W01-supplied-bit-mixed-radix-permission-lean-bridge/p222_bridge_report.json`
- `prime_factorization/rsa_factorization/problem_222_supplied_bit_mixed_radix_permission_compaction/workstreams/P222-W01-supplied-bit-mixed-radix-permission-lean-bridge/p222_constructor_table.csv`
- `prime_factorization/rsa_factorization/problem_222_supplied_bit_mixed_radix_permission_compaction/workstreams/P222-W01-supplied-bit-mixed-radix-permission-lean-bridge/p222_permission_bridge.lean`
- `prime_factorization/rsa_factorization/problem_295_supplied_bit_payload_source_deletion_minimality_bridge/CLAIMS.yaml`
- `prime_factorization/rsa_factorization/problem_295_supplied_bit_payload_source_deletion_minimality_bridge/workstreams/P295-W01-deletion-minimality-lean-bridge/p295_deletion_minimality_bridge_report.json`
- `prime_factorization/rsa_factorization/problem_295_supplied_bit_payload_source_deletion_minimality_bridge/workstreams/P295-W01-deletion-minimality-lean-bridge/p295_deletion_minimality_bridge.lean`

Representative verification recorded upstream:

- `python3 problem_222_supplied_bit_mixed_radix_permission_compaction/workstreams/P222-W01-supplied-bit-mixed-radix-permission-lean-bridge/replay_bridge.py --self-test`
- `lean problem_222_supplied_bit_mixed_radix_permission_compaction/workstreams/P222-W01-supplied-bit-mixed-radix-permission-lean-bridge/p222_permission_bridge.lean`
- P295 replay and Lean theorem coverage recorded in `CLAIMS.yaml`.

### P116, P294, and P345: policy join and fail-closed packaging

Promoted claim: source-policy joins and mismatch-aware matrices fail closed;
they do not promote transfer-only, stale, source-only, or nonendpoint evidence.

Evidence:

- `prime_factorization/rsa_factorization/problem_116_multiplier_fermat_offset_source_policy_join_gate/STATUS.md`
- `prime_factorization/rsa_factorization/problem_294_square_gap_fermat_policy_guard_mismatch_matrix/STATUS.md`
- `prime_factorization/rsa_factorization/problem_345_square_gap_digest_mismatch_manifest_policy_bridge/STATUS.md`

Representative verification recorded upstream:

- P116: finite linter and 20-row source-class matrix with zero fail-closed guard violations recorded in `STATUS.md`.
- P294: 126-row P230/P259 matrix and preserved digest mismatch blocker recorded in `STATUS.md`.
- P345: manifest-policy bridge and stale-digest denial recorded in `STATUS.md`.

## Claims Deliberately Excluded

- No claim that Fermat or square-gap filters factor random balanced RSA moduli.
- No claim that carry windows reveal a useful fraction of factor bits.
- No claim that supplied mixed-radix residues are available from ordinary public
  RSA moduli.
- No claim that P012 implements Coppersmith, LLL, BKZ, or any lattice attack.
- No claim that public multipliers produce useful near-square targets beyond
  the retained finite rows.
- No claim that certificate validators generate relations or factors.
- No claim that manager scores in `resources/manifest.json` are mathematical
  evidence; they are only triage metadata.
