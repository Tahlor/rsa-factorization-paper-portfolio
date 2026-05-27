# P436-W01 Result: Positive-Control Dependency Corpus

Status: passed.

## Commands Run

- `python3 problem_436_prime_lattice_positive_control_dependency_corpus/workstreams/P436-W01-positive-control-dependency-corpus/p436_positive_control_dependency_corpus.py --self-test`
- `python3 problem_436_prime_lattice_positive_control_dependency_corpus/workstreams/P436-W01-positive-control-dependency-corpus/p436_positive_control_dependency_corpus.py --update-manifest`
- `python3 -m json.tool problem_436_prime_lattice_positive_control_dependency_corpus/workstreams/P436-W01-positive-control-dependency-corpus/p436_positive_control_dependency_report.json >/dev/null`
- `python3 -m json.tool problem_436_prime_lattice_positive_control_dependency_corpus/artifacts/manifest.json >/dev/null`

## Artifact Outputs

- `p436_positive_control_dependency_corpus.py`: deterministic pure-Python generator and verifier.
- `p436_positive_control_dependency_report.json`: compact JSON report with positive-control rows, deletion controls, counters, and duplicate boundary.
- `p436_positive_control_corpus.csv`: 24-row positive-control corpus.
- `p436_deletion_controls.csv`: 144-row one-field deletion-control table.
- `artifacts/manifest.json`: W01 manifest entry with input paths, output paths, commands, parameters, counters, and SHA-256 digests.

## Corpus Counts

The generator uses six fixed toy semiprimes:
`667`, `1147`, `1763`, `2491`, `3599`, and `4757`, with four positive-control rows per modulus. Each positive-control row contains a two-relation stream, dependency vector `[1, 1]`, factor-base factorization payloads, parity payloads, aggregate `X` and `Y`, square-congruence fields, both gcd endpoints, selected nontrivial factor, cofactor, and verifier verdict.

| counter | value |
| --- | ---: |
| positive_control_rows | 24 |
| nontrivial_gcd_certificates | 24 |
| deletion_control_rows | 144 |
| deletion_family_count | 6 |
| all_positive_controls_verified | true |
| all_deletion_controls_fail_closed | true |

## Deletion Families

Each family has 24 rows and is run through the same verifier as the positive controls:

| family | rows |
| --- | ---: |
| delete_relation_stream | 24 |
| delete_dependency_vector | 24 |
| delete_parity_payload | 24 |
| delete_factorization_payload | 24 |
| delete_square_congruence_payload | 24 |
| delete_gcd_certificate_payload | 24 |

## Success-Metric Counters

| counter | value |
| --- | ---: |
| deleted_payload_factor_promotions | 0 |
| relation_stream_missing_acceptances | 0 |
| dependency_vector_missing_acceptances | 0 |
| parity_payload_missing_acceptances | 0 |
| invented_row_identity_count | 0 |
| unsupported_factor_claims | 0 |

## Duplicate Boundary

The generated graph and duplicate-risk report did not flag P436 as duplicate. This artifact is not another P434/P375/P387 public-discovery replay surface and is not a P402/P417 mutation-denial surface. Its delta is the complete toy positive-control corpus with relation streams, dependency vectors, parity/factorization payloads, square-congruence checks, gcd certificates, and matched one-field deletion controls.

## Claim Boundary

The artifact supports only finite CPU-local facts about the fixed toy semiprime rows in the P436 corpus. It does not claim practical RSA factorization, relation generation for real RSA moduli, smoothness yield, asymptotic speed-up, hidden leakage, lattice/CVP/GNFS progress, or public-N factor recovery beyond the named toy rows.

## Paper Effect

This adds empirical positive-control evidence for the paper plan: it shows what a complete dependency payload looks like in a small checkable setting, and it shows that deleting each required payload family fails closed under the same verifier.

## Recommendation

Manager-ready recommendation: close or move P436 to paper assembly after manager review unless a manager names a nonduplicate paper-facing refinement. The first artifact success metric is met.
