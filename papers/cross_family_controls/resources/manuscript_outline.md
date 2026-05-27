# Manuscript Outline: Cross-Family Controls and Research-Context Hygiene

## Abstract

This paper artifact assembles 11 related RSA-semiprime subproblems from other. It argues that Cross-family positive controls, duplicate-risk gates, and context packing are research infrastructure results: they explain how to keep future work focused without mistaking packaging for new factor evidence. The current lane links 0 preserved results, 1 negative-result records, 0 active follow-up nodes, and 10 archive references into one submit-oriented context pack. Manager scoring rates novelty at 82/100, correctness confidence at 84/100, evidence strength at 61/100, and submission readiness at 85/100. The paper explicitly excludes claiming a new cryptanalytic result from dashboard organization alone.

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
| P751 | negative_result | other | 1 | Build a CPU-local report/CSV and Std-only Lean skeleton that maps every P750 composite non-evidence closure state to the minimal P742 package-integrity guard cutsets that block... |
| P078 | archive_reference | other | 2 | Formalize the first-success equivalence behind the close-prime square-method gate. |
| P355 | archive_reference | other | 1 | Formalize cross-family missing-identity blocker classes in Lean. |
| P746 | archive_reference | other | 1 | Construct aggregate/count-only signatures over accepted P679 package-integrity evidence and verify that cardinality summaries, guard-count vectors, admission-class counts, or ro... |
| P411 | archive_reference | other | 1 | Mutate P403 cross-family positive-control theorem labels and citation keys so unsupported joins fail closed. |
| P427 | archive_reference | other | 1 | Adversarially mutate P409 reviewer-risk and public/private positive-control fields to test fail-closed evidence handling. |
| P409 | archive_reference | other | 1 | Formalize P383's public/private positive-control join audit and reviewer-risk table as a compact Lean surface. |
| P412 | archive_reference | other | 2 | Mutate P403 cross-family positive-control theorem labels and citation keys so unsupported joins fail closed. |
| P403 | archive_reference | other | 1 | Turn the cross-family positive-control ledger into a compact theorem/citation index. |
| P435 | archive_reference | other | 1 | Formalize P427 public/private reviewer-risk mutation outcomes as a checked no-factor-evidence surface. |
| P642 | archive_reference | other | 1 | Build a cross-family manifest checker and Lean skeleton showing that completed retained bridges emit only P011-compatible direct-product or square-congruence fixtures, with no h... |

## Verification

The paper folder is generated from `reports/research_directions/research_directions.json`
and `reports/portfolio_graph/portfolio_graph.json`. Re-run:

```bash
PYTHONPATH=. python3 -m meta_hunter.cli graph check --expected-min-nodes 3
PYTHONPATH=. python3 -m meta_hunter.cli direction check --expected-min-directions 3
```
