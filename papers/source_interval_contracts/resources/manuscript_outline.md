# Manuscript Outline: Source, Interval, and Endpoint Contract Barriers

## Abstract

This paper artifact assembles 267 related RSA-semiprime subproblems from interval_endpoint_schema, residue_modular_sqrt_discriminant, phi_lambda_reciprocal. It argues that Public interval, residue, discriminant, phi/lambda, and endpoint summaries only become usable factoring evidence under explicit source contracts; mutation or compatibility failures stay quarantined. The current lane links 34 preserved results, 34 negative-result records, 0 active follow-up nodes, and 199 archive references into one submit-oriented context pack. Manager scoring rates novelty at 77/100, correctness confidence at 78/100, evidence strength at 100/100, and submission readiness at 84/100. The paper explicitly excludes new interval generation, hidden leakage discovery, or claims that a public endpoint table alone factors an RSA modulus.

## Claim Boundary

This manuscript argues the paper thesis only inside the recorded RSA-semiprime
toy and formal-artifact boundary. It does not claim practical RSA factoring,
new hidden leakage, new factor search, or success outside the cited evidence
paths.

## Proposed Sections

1. Motivation and source model.
2. Shared definitions and retained evidence contract.
3. Preserved positive or formal results.
4. Negative controls and failed promotion cases.
5. Graph-based duplicate and dependency audit.
6. Reproducibility appendix from `evidence_index.json`.

## Selected Results

| Node | Class | Family | Claims | Summary |
| --- | --- | --- | --- | --- |
| P062 | preserved_result | residue_modular_sqrt_discriminant | 3 | Turn the modular square-root lift final-row ambiguity evidence into a reusable Lean-checkable non-singleton barrier. |
| P074 | preserved_result | phi_lambda_reciprocal | 2 | Formalize the finite cofactor-candidate boundary for lambda(N) side information. |
| P075 | preserved_result | residue_modular_sqrt_discriminant | 3 | Formalize how public modular-square-root ambiguity behaves when coprime moduli are composed. |
| P086 | preserved_result | residue_modular_sqrt_discriminant | 2 | Make nonunit gcd preconditions explicit for modular-square-root CRT branch claims. |
| P088 | preserved_result | phi_lambda_reciprocal | 1 | Formalize the boundary between supplied phi/lambda consistency and bare-lambda ambiguity. |
| P027 | preserved_result | interval_endpoint_schema | 1 | Consolidate repeated leakage and Coppersmith barrier outcomes into a source taxonomy that recommends the correct baseline before promotion. |
| P026 | preserved_result | residue_modular_sqrt_discriminant | 2 | Extract a reusable lower-bound family showing that D mod M side information can leave multiple compatible discriminant or factor-pair classes. |
| P029 | preserved_result | phi_lambda_reciprocal | 7 | Turn reciprocal and quotient side-information catalogues into Lean-ready floor-inequality theorems that show the exact direct-interval baseline. |
| P031 | preserved_result | interval_endpoint_schema | 2 | Close the remaining P029 quotient-leakage formalization gap by proving the direct p-interval endpoint from checked p*p bounds. |
| P063 | preserved_result | phi_lambda_reciprocal | 4 | Compose reciprocal and quotient endpoint theorems into a single Lean-checkable interval-to-factor candidate boundary for explicit leakage rows. |
| P070 | preserved_result | residue_modular_sqrt_discriminant | 2 | Formalize the public product-residue multiplicity barrier so residue singleton claims require an explicit nonpublic source. |
| P076 | preserved_result | residue_modular_sqrt_discriminant | 2 | Make the gcd(N,M)=1 precondition explicit for product-residue ambiguity claims. |
| P077 | preserved_result | phi_lambda_reciprocal | 2 | Audit whether stacking explicit reciprocal and quotient hints is anything more than direct interval intersection. |
| P081 | preserved_result | interval_endpoint_schema | 2 | Normalize explicit side-information routes that reduce to intersecting p intervals. |
| P050 | negative_result | phi_lambda_reciprocal | 2 | Build a finite side-information boundary for approximate phi(N) intervals by comparing induced discriminant candidates with direct factor-interval enumeration. |
| P058 | negative_result | residue_modular_sqrt_discriminant | 2 | Test whether residue information about p+q transfers to discriminant candidates beyond direct CRT enumeration, or proves a finite ambiguity barrier. |
| P019 | negative_result | phi_lambda_reciprocal | 1 | Test whether reciprocal or quotient-style RSA side information is anything more than interval leakage with a different coordinate system. |
| P010 | negative_result | phi_lambda_reciprocal | 4 | Map exact recovery and ambiguity thresholds for truncated symmetric leakage such as p+q, phi(N), and p-q in RSA semiprimes. |
| P048 | negative_result | phi_lambda_reciprocal | 4 | Build a finite side-information boundary for approximate phi(N) intervals by comparing induced discriminant candidates with direct factor-interval enumeration. |
| P054 | negative_result | phi_lambda_reciprocal | 3 | Build a finite side-information boundary for approximate phi(N) intervals by comparing induced discriminant candidates with direct factor-interval enumeration. |
| P244 | negative_result | interval_endpoint_schema | 2 | Audit whether the cross-family endpoint schema has minimal positive constructors for supported factor claims. |
| P224 | negative_result | interval_endpoint_schema | 3 | Formalize a cross-family rule that deleting endpoint payload evidence cannot preserve a supported factorization claim. |
| P227 | negative_result | interval_endpoint_schema | 1 | Refresh the endpoint-evidence triage matrix with the latest mutation and endpoint-boundary artifacts. |
| P103 | negative_result | residue_modular_sqrt_discriminant | 1 | Unify residue and CRT predicate precondition rows so direct gcd baselines, lcm overlap, and coprime ambiguity are never counted as independent leakage. |
| P242 | negative_result | phi_lambda_reciprocal | 1 | Independently verify the approximate-phi and balance-interval mutation suite without reusing its implementation. |
| P383 | negative_result | interval_endpoint_schema | 2 | Audit cross-family positive controls against public/private source-union and publication-spine keys. |
| P096 | negative_result | phi_lambda_reciprocal | 2 | Audit mixed supplied prime-bit and supplied-phi intervals as direct source intersections. |
| P099 | negative_result | phi_lambda_reciprocal | 2 | Normalize bare-lambda and lambda-with-cofactor rows into explicit accept/reject reason codes. |
| P064 | archive_reference | residue_modular_sqrt_discriminant | 2 | Extract a checked lower-bound gate from supplied p+q residue to discriminant congruence rows instead of promoting another transfer catalogue. |
| P015 | archive_reference | residue_modular_sqrt_discriminant | 3 | Map when residue or bit leakage of the RSA discriminant is factor-equivalent and when it leaves many compatible candidates. |
| P049 | archive_reference | phi_lambda_reciprocal |  | Build a finite side-information boundary for approximate phi(N) intervals by comparing induced discriminant candidates with direct factor-interval enumeration. |
| P051 | archive_reference | phi_lambda_reciprocal |  | Build a finite side-information boundary for approximate phi(N) intervals by comparing induced discriminant candidates with direct factor-interval enumeration. |
| P053 | archive_reference | phi_lambda_reciprocal |  | Build a finite side-information boundary for approximate phi(N) intervals by comparing induced discriminant candidates with direct factor-interval enumeration. |
| P045 | archive_reference | phi_lambda_reciprocal | 2 | Test and formalize the boundary between bare lambda(N) side information and P030-style lambda-with-cofactor factor certificates. |
| P066 | archive_reference | residue_modular_sqrt_discriminant | 2 | Compose explicitly supplied residue sources across coprime moduli while preserving direct enumeration baselines and source labels. |
| P080 | archive_reference | residue_modular_sqrt_discriminant | 2 | Check the finite ambiguity cardinality behind discriminant square-candidate rows. |
| P082 | archive_reference | interval_endpoint_schema | 3 | Separate valid square congruences from nontrivial factor certificates at the gcd endpoint. |
| P203 | archive_reference | interval_endpoint_schema | 2 | Compact interval, singleton, and supplied-source endpoint provenance into a Lean-checkable barrier for positive-width RSA factor claims. |

## Verification

The paper folder is generated from `reports/research_directions/research_directions.json`
and `reports/portfolio_graph/portfolio_graph.json`. Re-run:

```bash
PYTHONPATH=. python3 -m meta_hunter.cli graph check --expected-min-nodes 3
PYTHONPATH=. python3 -m meta_hunter.cli direction check --expected-min-directions 3
```
