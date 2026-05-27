# Manuscript Outline: Fermat, Square-Gap, Carry, and Mixed-Radix Barriers

## Abstract

This paper artifact assembles 141 related RSA-semiprime subproblems from square_gap_fermat, carry_bits_mixed_radix. It argues that Near-square, carry-window, supplied-bit, and mixed-radix structure gives useful audit predicates but does not by itself cross the factoring threshold under the checked local assumptions. The current lane links 11 preserved results, 14 negative-result records, 0 active follow-up nodes, and 116 archive references into one submit-oriented context pack. Manager scoring rates novelty at 79/100, correctness confidence at 75/100, evidence strength at 100/100, and submission readiness at 86/100. The paper explicitly excludes unbounded bit-leakage assumptions or empirical claims outside the recorded semiprime model.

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
| P011 | preserved_result | carry_bits_mixed_radix | 3 | Create a reusable Lean proof-carrying certificate kernel for relation-to-factor claims in RSA semiprime experiments. |
| P025 | preserved_result | square_gap_fermat | 2 | Convert exact Fermat first-success semantics into a Lean-checkable lower bound under explicit balanced-factor and gap hypotheses. |
| P012 | preserved_result | carry_bits_mixed_radix | 2 | Quantify when independent mixed-radix side information crosses from ambiguity to useful RSA semiprime recovery. |
| P034 | preserved_result | square_gap_fermat | 3 | Formalize the exact Fermat-offset boundary for public multiplier near-square claims. |
| P092 | preserved_result | square_gap_fermat | 2 | Classify close-prime square-method windows by whether their endpoints are public functions of N or supplied gap knowledge. |
| P152 | preserved_result | square_gap_fermat | 1 | Formalize the boundary between public square-gap predicates, adaptive transcripts, supplied balance data, and close-prime endpoint successes. |
| P222 | preserved_result | carry_bits_mixed_radix | 1 | Compact mixed-radix and supplied prime-bit source permission into one Lean-checkable endpoint theorem. |
| P174 | preserved_result | square_gap_fermat | 1 | Unify Fermat first-success, window-source, and rounding-policy gates into a Lean endpoint normal form for close-prime claims. |
| P259 | preserved_result | square_gap_fermat | 2 | Formalize square-gap and Fermat policy mutation controls as a Lean endpoint guard. |
| P295 | preserved_result | carry_bits_mixed_radix | 2 | Formalize supplied-bit payload/source deletion minimality as a Lean bridge for finite RSA supplied-bit rows. |
| P318 | preserved_result | carry_bits_mixed_radix |  | Build a theorem citation index for supplied-bit payload/source deletion minimality. |
| P006 | negative_result | square_gap_fermat | 2 | Test and bound adaptive residue filters for Fermat square-gap search after the fixed-predicate barrier was closed. |
| P055 | negative_result | square_gap_fermat | 2 | Gate close-prime square-method factorization claims against exact Fermat first-success certificates and balanced-gap lower bounds. |
| P007 | negative_result | square_gap_fermat | 7 | Formalize and test the source-gate barrier for deriving odd components of the RSA prime gap from public N plus overlapping low-bit leakage. |
| P013 | negative_result | square_gap_fermat | 3 | Formalize the missing finite closest-factor-pair theorem that makes Fermat first-success barriers non-tautological. |
| P021 | negative_result | carry_bits_mixed_radix | 2 | Test whether global multiplication-carry consistency provides a real public-N factor-bit source beyond the closed local carry-window ambiguity theorem. |
| P016 | negative_result | square_gap_fermat | 3 | Audit whether modular square-root lifting creates a real source of RSA midpoint or gap information beyond fixed residue density. |
| P187 | negative_result | square_gap_fermat | 2 | Split the aggregate Fermat rounding-policy evidence into a row-level endpoint audit that preserves the exact first-success boundary and rejects public-window-only reductions. |
| P123 | negative_result | carry_bits_mixed_radix | 1 | Audit mixed-radix and supplied prime-bit leakage rows so residue semantics are not misread as independent public-N Coppersmith hints. |
| P126 | negative_result | square_gap_fermat | 3 | Join square-gap filters, adaptive transcripts, close-prime lower bounds, and Fermat first-success proofs into one public-vs-supplied source policy. |
| P116 | negative_result | square_gap_fermat | 1 | Join multiplier-offset payload classes to Fermat endpoint source policies to block unsupported public speedup claims. |
| P294 | negative_result | square_gap_fermat | 1 | Package the square-gap/Fermat policy guard and independent mismatch into a precise factorization-barrier matrix. |
| P008 | negative_result | carry_bits_mixed_radix | 4 | Use exact carry-propagation experiments to bound whether local multiplication constraints can expose usable RSA factor side information. |
| P017 | negative_result | square_gap_fermat | 1 | Test whether factor-independent public multipliers can make RSA semiprimes meaningfully closer to squares. |
| P345 | negative_result | square_gap_fermat | 1 | Replay square-gap/Fermat digest mismatch evidence into a reusable fail-closed manifest policy bridge. |
| P065 | archive_reference | carry_bits_mixed_radix | 1 | Test whether local carry-window ambiguity witnesses survive global schoolbook prefix constraints in bounded RSA-style semiprime rows. |
| P002 | archive_reference | square_gap_fermat | 7 | Test whether Fermat/square-gap search for balanced semiprimes admits nontrivial residue, recurrence, or density filters that either accelerate a meaningful RSA subfamily or yiel... |
| P009 | archive_reference | square_gap_fermat | 5 | Formalize a finite interval barrier for Fermat-style methods when balanced RSA prime gaps are not explicitly close. |
| P032 | archive_reference | carry_bits_mixed_radix | 2 | Formalize the early-column branch-growth barrier for public carry-prefix RSA semiprime multiplication encodings. |
| P071 | archive_reference | carry_bits_mixed_radix | 3 | Turn supplied prime-bit audit rows into a checked interval-baseline gate before any Coppersmith interpretation is allowed. |
| P677 | archive_reference | square_gap_fermat | 2 | Generate a bounded cross-family corpus showing that public residue summaries and public square-gap summaries can collide on toy semiprimes while the retained CRT-lift and exact-... |
| P752 | archive_reference | square_gap_fermat | 1 | Lift the P724 bounded residue/square-gap collision artifact into a symbolic Std-only Lean guard theorem over the public summary-token predicates, with fresh bounded witness rows... |
| P700 | archive_reference | square_gap_fermat | 2 | Formalize a common interface for multiplier retained direct-GCD rows and square-gap retained exact-witness rows, distinguishing retained payload evidence from branch and gap sum... |
| P067 | archive_reference | square_gap_fermat | 1 | Measure and bound what explicitly supplied balance-ratio intervals imply for Fermat scan offsets on RSA-style semiprimes. |
| P618 | archive_reference | carry_bits_mixed_radix | 2 | Bridge retained multiplier direct-GCD/product certificate controls into P011 proof-carrying fixtures while rejecting branch-summary, source-union, cross-component, and imported... |

## Verification

The paper folder is generated from `reports/research_directions/research_directions.json`
and `reports/portfolio_graph/portfolio_graph.json`. Re-run:

```bash
PYTHONPATH=. python3 -m meta_hunter.cli graph check --expected-min-nodes 3
PYTHONPATH=. python3 -m meta_hunter.cli direction check --expected-min-directions 3
```
