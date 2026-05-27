# Manuscript Outline: Factor-Certificate and Multiplier Control Surfaces

## Abstract

This paper artifact assembles 97 related RSA-semiprime subproblems from multiplier_factor_certificate. It argues that Multiplier and factor-certificate payloads can be made proof-carrying only when public/private source, payload completeness, and mutation agreement controls are explicit and fail closed. The current lane links 6 preserved results, 12 negative-result records, 0 active follow-up nodes, and 79 archive references into one submit-oriented context pack. Manager scoring rates novelty at 78/100, correctness confidence at 82/100, evidence strength at 100/100, and submission readiness at 91/100. The paper explicitly excludes private certificate inference or factor recovery beyond the checked public payload contract.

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
| P028 | preserved_result | multiplier_factor_certificate | 3 | State exact conditions under which a square congruence modulo kN yields a valid factor certificate modulo N, separating certificate transfer from public multiplier search. |
| P033 | preserved_result | multiplier_factor_certificate | 2 | Create a reusable source/precondition gate for supplied public multiplier square-congruence certificates before they are handed to the P028 transfer theorem. |
| P272 | preserved_result | multiplier_factor_certificate | 2 | Formalize the factor-certificate source-union audit as a Lean endpoint guard. |
| P132 | preserved_result | multiplier_factor_certificate | 2 | Formalize when a retained factor certificate is verification-only, factor-seeded, or public-discovery evidence. |
| P360 | preserved_result | multiplier_factor_certificate | 1 | Formalize the factor-certificate public/private source-union crosswalk as a Lean-checkable boundary. |
| P366 | preserved_result | multiplier_factor_certificate | 1 | Formalize the multiplier payload/source supersession audit as a Lean denial boundary. |
| P738 | negative_result | multiplier_factor_certificate | 1 | Splice accepted witness/payload packages onto P723 minimal denied P679 rows and verify that no denied-row payload splice becomes admissible certificate evidence. |
| P216 | negative_result | multiplier_factor_certificate | 1 | Test factor-certificate public-discovery boundaries with adversarial mutations of retained certificate fixtures. |
| P262 | negative_result | multiplier_factor_certificate | 1 | Independently verify the factor-certificate mutation Lean guard and source-union labels. |
| P105 | negative_result | multiplier_factor_certificate | 2 | Check that supplied multiplier square certificates carry enough fields to distinguish Fermat offsets from square-congruence transfer evidence. |
| P254 | negative_result | multiplier_factor_certificate | 1 | Independently verify multiplier payload/source mutation rows against the Lean guard counts. |
| P246 | negative_result | multiplier_factor_certificate | 1 | Audit factor-certificate mutation labels against the cross-family endpoint schema and existing Lean guard. |
| P299 | negative_result | multiplier_factor_certificate | 1 | Roll up factor-certificate minimality classes into a publication-facing source-union table. |
| P290 | negative_result | multiplier_factor_certificate | 1 | Audit factor-certificate dictionary coverage against the closed source-union guard. |
| P219 | negative_result | multiplier_factor_certificate | 1 | Stress-test multiplier certificate transfer permission by mutating retained payload and source fields. |
| P741 | negative_result | multiplier_factor_certificate | 1 | Mix source provenance from one accepted P679 row with witness/payload from a different accepted P679 row and verify that two-donor package composition never promotes an accepted... |
| P750 | negative_result | multiplier_factor_certificate | 1 | Build a CPU-local transition closure over the P733/P735-P749 P679 deletion, graft, swap, summary, and metadata non-evidence artifacts, and verify that no finite composition crea... |
| P739 | negative_result | multiplier_factor_certificate | 1 | Graft complete accepted source provenance plus witness/payload packages onto P723 minimal denied P679 rows and verify that no denied-row full-package graft becomes admissible ce... |
| P030 | archive_reference | multiplier_factor_certificate | 3 | Formalize how explicitly supplied phi(N) or lambda(N) data becomes an exact discriminant and factor certificate, while excluding any ordinary public-N leakage claim. |
| P069 | archive_reference | multiplier_factor_certificate | 2 | Formalize the same-parity minimum-offset boundary for supplied public multiplier Fermat scans. |
| P087 | archive_reference | multiplier_factor_certificate | 3 | Normalize supplied multiplier certificates into Fermat offset accounting boundaries. |
| P748 | archive_reference | multiplier_factor_certificate | 1 | Enumerate metadata-only projections over completed P679 package evidence and verify that filenames, schema labels, theorem labels, problem/work-order labels, and paper-lane cont... |
| P723 | archive_reference | multiplier_factor_certificate | 1 | Reduce the P679 denied family-boundary rows to a row-local minimal counterexample corpus that shows exactly which missing retained field, witness link, product payload, or sourc... |
| P102 | archive_reference | multiplier_factor_certificate | 1 | Separate factor-verification certificates from factor-discovery evidence when a payload or control row already contains p, q, a divisor, or a factor-derived endpoint. |
| P410 | archive_reference | multiplier_factor_certificate | 1 | Build a digest-backed Lean bridge between P377 held-out replay and the P360 factor-certificate source-union surface. |
| P651 | archive_reference | multiplier_factor_certificate | 1 | Pair retained multiplier direct-GCD proof-carrying fixtures with P636 branch-summary noninjectivity classes to formalize why branch summaries and offset counts cannot stand in f... |
| P733 | archive_reference | multiplier_factor_certificate | 1 | Mutate each original accepted P679/P722 row by deleting one required admission field at a time and verify that no mutated original row remains admissible certificate evidence. |
| P737 | archive_reference | multiplier_factor_certificate | 1 | Swap witness/payload packages among already-admissible P679 original and extension rows and verify that no non-self accepted-payload swap remains admissible certificate evidence. |

## Verification

The paper folder is generated from `reports/research_directions/research_directions.json`
and `reports/portfolio_graph/portfolio_graph.json`. Re-run:

```bash
PYTHONPATH=. python3 -m meta_hunter.cli graph check --expected-min-nodes 3
PYTHONPATH=. python3 -m meta_hunter.cli direction check --expected-min-directions 3
```
