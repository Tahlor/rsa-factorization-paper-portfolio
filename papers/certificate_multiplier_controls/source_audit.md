# Source Audit: Factor-Certificate and Multiplier Control Surfaces

Date: 2026-05-27

Original evidence root: `/home/ubuntu/Projects/prime_factorization`

Paper folder: `/home/ubuntu/Projects/rsa-factorization-paper-portfolio/papers/certificate_multiplier_controls`

## Promoted Claims

| Claim | Local evidence | Commands recorded upstream | Paper use |
| --- | --- | --- | --- |
| A supplied square congruence modulo `k*N` descends to one modulo `N`; gcd branch claims require explicit nontrivial branch premises. | `rsa_factorization/problem_28_multiplier_congruence_certificate_transfer/workstreams/P028-W01-kN-to-N-square-congruence-transfer/kN_transfer_certificate.lean`; `.../fixtures.json`; `.../workstreams/P028-W02-paper-transfer-packaging/w01_transfer_paper_note.md`; `.../w01_transfer_paper_summary.json` | `lean problem_28_multiplier_congruence_certificate_transfer/workstreams/P028-W01-kN-to-N-square-congruence-transfer/kN_transfer_certificate.lean`; `python3 .../validate_fixtures.py --self-test` | Certificate transfer boundary proposition. |
| Supplied public multiplier rows are gated before transfer; P033 emitted only accepted precondition rows. | `rsa_factorization/problem_33_multiplier_certificate_source_gate/workstreams/P033-W01-source-precondition-gate/fixtures.json`; `.../lean_preconditions.json`; `.../validate_source_gate.py`; `.../RESULT.md` | `python3 .../validate_source_gate.py --self-test`; `python3 .../validate_source_gate.py --emit-preconditions` | Multiplier source/precondition boundary. |
| P105 checks multiplier payload completeness without inventing missing per-row data, distinguishing exact Fermat-offset rows from transfer-only square-congruence rows. | `rsa_factorization/problem_105_multiplier_certificate_payload_completeness_gate/workstreams/P105-W01-multiplier-payload-completeness-linter/multiplier_payload_completeness_report.json`; `.../multiplier_payload_completeness_linter.py`; `.../multiplier_payload_completeness_spec.md`; `.../RESULT.md` | `python3 .../multiplier_payload_completeness_linter.py --self-test`; `python3 .../multiplier_payload_completeness_linter.py --write-json`; JSON validation | Payload completeness boundary. |
| Factor-certificate public-discovery permission is narrower than verification of supplied factor material. | `rsa_factorization/problem_132_factor_certificate_public_discovery_permission_lean_gate/workstreams/P132-W01-public-discovery-permission-lean-gate/PublicDiscoveryPermissionGate.lean`; `.../public_discovery_permission_report.json`; `.../public_discovery_permission_summary.csv`; `.../RESULT.md` | `lean .../PublicDiscoveryPermissionGate.lean`; `python3 .../public_discovery_permission_join.py --self-test --update-manifest`; JSON validation; forbidden-token scan | Public/private factor-certificate source boundary. |
| Retained factor-certificate mutations fail closed for malformed, private-seeded-only, unsupported-public-claim, and endpoint-payload-missing rows. | `rsa_factorization/problem_216_factor_certificate_public_private_control_mutation_suite/workstreams/P216-W01-factor-certificate-control-mutation-suite/mutation_suite_report.json`; `.../mutation_table.csv`; `.../factor_certificate_control_mutation_suite.py`; `.../RESULT.md` | `python3 .../factor_certificate_control_mutation_suite.py --self-test`; JSON validation | Mutation-control summary. |
| P246 reconciles P216/P232 factor-certificate mutation labels into a source-union audit with 42 row-level records, 3 allowed positive controls, and 39 denied rows. | `rsa_factorization/problem_246_factor_certificate_mutation_source_union_audit/workstreams/P246-W01-factor-certificate-source-union-audit/p246_factor_certificate_source_union_audit_report.json`; `.../p246_factor_certificate_source_union_audit_table.csv`; `.../p246_factor_certificate_source_union_audit.py`; `.../RESULT.md` | `python3 .../p246_factor_certificate_source_union_audit.py --self-test`; JSON validation; manifest validation | Mutation source-union agreement. |
| P262 independently reparses P216/P232/P246 factor-certificate mutation artifacts and reports 42 reconciliation rows with zero mismatches and a passing Lean guard surface. | `rsa_factorization/problem_262_factor_certificate_mutation_guard_independent_verifier/workstreams/P262-W01-factor-certificate-mutation-guard-independent-verifier/p262_factor_certificate_mutation_guard_independent_verifier_report.json`; `.../p262_factor_certificate_mutation_guard_independent_verifier_table.csv`; `.../p262_factor_certificate_mutation_guard_independent_verifier.py`; `.../RESULT.md` | `python3 .../p262_factor_certificate_mutation_guard_independent_verifier.py --self-test`; `lean problem_232_factor_certificate_mutation_lean_guard/workstreams/P232-W01-factor-certificate-mutation-lean-guard/FactorCertificateMutationGuard.lean`; forbidden-token scan | Independent mutation agreement. |
| P272 adds a finite source-union replay and Lean endpoint guard over named predecessor artifacts, with zero guard-verdict mismatches and zero unsupported endpoint promotions. | `rsa_factorization/problem_272_factor_certificate_source_union_lean_guard/workstreams/P272-W01-factor-certificate-source-union-lean-guard/P272SourceUnionGuard.lean`; `.../p272_source_union_guard_report.json`; `.../p272_source_union_guard_table.csv`; `.../RESULT.md` | `lean .../P272SourceUnionGuard.lean`; `python3 .../p272_source_union_guard_replay.py --self-test`; JSON validation; forbidden-token scan | Source-union guard. |
| P360 represents 42 unique public/private source-union mutation ids, with 3 allowed rows, 39 denied rows, and zero forbidden public promotions. | `rsa_factorization/problem_360_factor_certificate_public_private_source_union_lean_surface/workstreams/P360-W01-lean-source-union-surface/P360SourceUnionSurface.lean`; `.../p360_source_union_surface_report.json`; `.../p360_source_union_surface_summary.md`; `.../RESULT.md` | `python3 .../p360_source_union_surface_replay.py --self-test`; Lean check recorded upstream | Public/private source-union surface. |
| P254 independently reconciles P219/P241 multiplier payload/source bookkeeping over 160 rows without endpoint or unsupported-claim promotions. | `rsa_factorization/problem_254_multiplier_payload_source_independent_verifier/workstreams/P254-W01-p219-p241-independent-verifier/p254_p219_p241_independent_verification_report.json`; `.../p254_p219_p241_summary.csv`; `.../RESULT.md` | `python3 .../p254_p219_p241_independent_verifier.py --verify`; JSON validation | Independent mutation agreement. |
| P366 records a bounded multiplier payload/source supersession boundary, with zero promotion counters. | `rsa_factorization/problem_366_multiplier_payload_supersession_lean_boundary/workstreams/P366-W01-multiplier-supersession-lean-boundary/p366_multiplier_supersession_report.json`; `.../p366_multiplier_supersession_table.csv`; `.../p366_multiplier_supersession_boundary.lean`; `.../RESULT.md` | `python3 .../p366_multiplier_supersession_boundary.py --self-test`; Lean check and token scan recorded upstream | Supersession boundary support. |
| Denied-row payload splices in P738 do not become admissible certificate evidence. | `rsa_factorization/problem_738_p679_denied_payload_splice_nonpromotion_falsifier/workstreams/P738-W01-p679-denied-payload-splice-nonpromotion-falsifier/report.json`; `.../denied_payload_splice_rows.csv`; `.../P679DeniedPayloadSplice.lean`; `.../RESULT.md` | `python3 .../build_p679_denied_payload_splice.py ...`; CSV parse check; `lean .../P679DeniedPayloadSplice.lean` | Splice nonpromotion support. |

## Resource-Pack Checks

The assigned resources state:

- `manifest.json`: 97 linked nodes, 28 selected records, 6 preserved results, 12 negative results, 79 archive references, 0 active nodes.
- `evidence_index.json`: selected records with source paths and preserve classes.
- `graph_slice.json`: 2462 graph edges around the selected lane.
- `manuscript_outline.md`: selected result summaries and claim boundary.
- `selected_records.md`: local summary of selected evidence paths.
- `resources/selected_evidence/` and `resources/claim_artifacts/`:
  supplemental copied evidence snapshots present in this paper folder. The
  promoted claims above still cite the original evidence root as the source of
  record.

These are navigation aids, not independent proof of the mathematical claims.

## Representative Copied Proof Artifacts

The following files are present under `proofs/`:

- `proofs/P028_kN_transfer_certificate.lean`
- `proofs/P132_PublicDiscoveryPermissionGate.lean`
- `proofs/P272_SourceUnionGuard.lean`
- `proofs/P360_SourceUnionSurface.lean`
- `proofs/P738_DeniedPayloadSplice.lean`
- `proofs/README.md`
- `proofs/proof_summary.md`

The original artifact paths above remain the source of record.

## Claims Deliberately Excluded

- A new RSA factoring algorithm.
- A practical RSA break or public-modulus factor recovery claim.
- Hidden private leakage discovery.
- Multiplier search success, relation generation, lattice/Coppersmith/GNFS improvement, GPU/remote-compute relevance, or asymptotic speed-up.
- Promotion of private-seeded, factor-seeded, transfer-only, malformed, payload-incomplete, or grafted rows as public-discovery evidence.

## Reader Rebuild Commands

From `/home/ubuntu/Projects/rsa-factorization-paper-portfolio`:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error -cd papers/certificate_multiplier_controls/paper.tex
python3 papers/certificate_multiplier_controls/demos/check_local_claims.py
python3 papers/certificate_multiplier_controls/demos/multiplier_certificate_demo.py
```

Optional upstream spot checks from `/home/ubuntu/Projects/prime_factorization/rsa_factorization`:

```bash
python3 problem_33_multiplier_certificate_source_gate/workstreams/P033-W01-source-precondition-gate/validate_source_gate.py --self-test
python3 problem_216_factor_certificate_public_private_control_mutation_suite/workstreams/P216-W01-factor-certificate-control-mutation-suite/factor_certificate_control_mutation_suite.py --self-test
python3 problem_254_multiplier_payload_source_independent_verifier/workstreams/P254-W01-p219-p241-independent-verifier/p254_p219_p241_independent_verifier.py --verify
```
