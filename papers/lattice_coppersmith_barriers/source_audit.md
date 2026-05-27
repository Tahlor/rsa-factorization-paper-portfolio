# Source Audit

Paper: `lattice_coppersmith_barriers`

## Promoted Claims

- P003 supports the prime-lattice/CVP assumption boundary, not a practical RSA
  break.  Evidence:
  `resources/selected_evidence/prime_factorization/rsa_factorization/problem_3_prime_lattice_cvp_barriers/STATUS.md`,
  `resources/selected_evidence/prime_factorization/rsa_factorization/problem_3_prime_lattice_cvp_barriers/CLAIMS.yaml`,
  and
  `resources/selected_evidence/prime_factorization/rsa_factorization/problem_3_prime_lattice_cvp_barriers/artifacts/manifest.json`.
- P085, P005, and P257 support Coppersmith template, interval-leakage, and
  witness-payload readiness checks.  Evidence:
  `resources/claim_artifacts/problem_85_coppersmith_template_support_readiness_gate/workstreams/P085-W01-coppersmith-template-readiness-linter/coppersmith_template_readiness_verdicts.json`,
  `resources/claim_artifacts/problem_5_interval_leakage_coppersmith_bridge/workstreams/P005-W01-interval-leakage-catalogue/interval_leakage_catalogue_results.json`,
  and
  `resources/claim_artifacts/problem_257_coppersmith_witness_payload_minimality_lean_guard/workstreams/P257-W01-coppersmith-witness-payload-minimality-lean-guard/P257CoppersmithWitnessPayloadMinimalityGuard.lean`.
- P023, P036, P073, P184, and P436 support relation dependency, rank threshold,
  minimality, endpoint payload, and positive-control claims.  Evidence:
  `resources/claim_artifacts/problem_23_multi_relation_dependency_certificate_kernel/workstreams/P023-W01-lean-two-relation-dependency-kernel/two_relation_dependency_kernel.lean`,
  `resources/claim_artifacts/problem_36_relation_matrix_rank_threshold_gate/workstreams/P036-W01-relation-rank-threshold-replay/relation_rank_threshold_report.json`,
  `resources/claim_artifacts/problem_73_dependency_mask_minimality_gate/workstreams/P073-W01-supplied-mask-minimality-gate/supplied_mask_minimality_report.json`,
  `resources/claim_artifacts/problem_184_dependency_certificate_endpoint_payload_kernel/workstreams/P184-W01-endpoint-payload-kernel/p184_endpoint_payload_kernel_report.json`,
  and
  `resources/claim_artifacts/problem_436_prime_lattice_positive_control_dependency_corpus/workstreams/P436-W01-positive-control-dependency-corpus/p436_positive_control_dependency_report.json`.
- P072 and P699 support CFRAC denominator-free and retained-witness interface
  claims.  Evidence:
  `resources/claim_artifacts/problem_72_cfrac_denominator_free_equivalence_gate/workstreams/P072-W01-denominator-free-equivalence-gate/denominator_free_aggregate.lean`,
  `resources/claim_artifacts/problem_72_cfrac_denominator_free_equivalence_gate/workstreams/P072-W01-denominator-free-equivalence-gate/p072_denominator_free_gate_result.json`,
  `resources/selected_evidence/prime_factorization/rsa_factorization/problem_699_cfrac_square_gap_retained_witness_dependency_interface/STATUS.md`,
  and
  `resources/selected_evidence/prime_factorization/rsa_factorization/problem_699_cfrac_square_gap_retained_witness_dependency_interface/artifacts/manifest.json`.

## Evidence Snapshot

- `resources/selected_evidence/` contains 304 selected-record evidence files.
- `resources/claim_artifacts/` contains 182 resolved claim artifacts, including
  Lean files, replay scripts, JSON reports, CSV tables, and result notes.
- `resources/selected_records.md` lists each selected record with its local
  evidence paths.

## Checked External Sources

LLL, Coppersmith, continued-fraction factoring, quadratic sieve, May's RSA
lattice thesis, and Boneh's RSA attack survey were checked against primary or
standard listings:

- Coppersmith, "Finding a Small Root of a Univariate Modular Equation",
  IACR CryptoDB: `https://www.iacr.org/cryptodb/data/paper.php?pubkey=2167`
- Lenstra--Lenstra--Lovasz, "Factoring Polynomials with Rational
  Coefficients", EuDML: `https://eudml.org/doc/182903`
- Morrison--Brillhart, "A Method of Factoring and the Factorization of
  F_7", AMS Math. Comp. listing:
  `https://www.ams.org/journals/mcom/1975-29-129/S0025-5718-1975-0371800-5/home.html`
- Pomerance, "The Quadratic Sieve Factoring Algorithm", IACR CryptoDB:
  `https://iacr.org/cryptodb/data/paper.php?pubkey=2721`
- Boneh, "Twenty Years of Attacks on the RSA Cryptosystem", Stanford listing:
  `https://crypto.stanford.edu/~dabo/abstracts/RSAattack-survey.html`
- May, "New RSA Vulnerabilities Using Lattice Reduction Methods", University
  of Paderborn listing:
  `https://digital.ub.uni-paderborn.de/hsmig/content/titleinfo/3235`
- Shoup, "A Computational Introduction to Number Theory and Algebra":
  `https://shoup.net/ntb/`

## Reproducibility Commands

- `python3 papers/lattice_coppersmith_barriers/demos/relation_dependency_demo.py`
- Citation-key check:
  `python3 scripts/verify_package.py`
- Evidence-path check:
  `test -f papers/lattice_coppersmith_barriers/resources/evidence_index.json && test -d papers/lattice_coppersmith_barriers/resources/selected_evidence`
- Mandatory manuscript gate:
  `latexmk -pdf -interaction=nonstopmode -halt-on-error -cd papers/lattice_coppersmith_barriers/paper.tex`

## Excluded Claims

- No GNFS tuning or leaderboard comparison is made.
- No unsupported small-root success is claimed.
- No relation count, digest, or rank summary is treated as a retained witness.
