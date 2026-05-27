# Paper Plan

## Target Shape

Appendix or short section for certificate_multiplier_controls: a reader can see why artifact metadata and theorem labels are useful for reproducibility but cannot replace row-local proof-carrying factor-certificate facts. The result is a falsifiable metadata shortcut barrier, not an RSA break.

## Core Claim

Checked W01 evidence supports the bounded claim that metadata-only projections
over the completed local P679 package artifacts do not reconstruct row-local
factor-certificate packages and do not promote any P679 row as admissible
certificate evidence.

## Baseline

P742 package-integrity iff theorem, P732 original-extension admission surface,
P745 digest-alias nonpromotion falsifier, P746 aggregate/count-signature
nonpromotion falsifier, and P747 pairwise summary-reconstruction nonpromotion
falsifier.

## Figure/Table/Theorem Plan

- Table: `metadata_projection_rows.csv` with projection family, metadata class,
  class size, explicit package-id intersection size, missing guards,
  reconstruction status, admission status, and zero-inference counters.
- Report: `report.json` with P742/P747 baseline counts, metadata projection
  family counts, collision classes, zero admissions, zero row-identity
  inference, zero invented fields, zero solver/search/remote/GPU execution, and
  zero unsupported factor claims.
- Lean: `P679MetadataProjectionNonpromotion.lean` with theorem labels
  `metadata_projection_not_certificate`, `theorem_label_not_row_identity`, and
  `no_metadata_projection_factor_claim`.

Current checked values: 238 metadata projection rows across 16 projection
families, 64 collision classes, zero package-integrity reconstructions, zero
metadata admissions, zero row-identity inference, zero invented fields, zero
predecessor-row promotion, and zero unsupported factor claims.

## Reviewer Risks

- Duplicate risk: W01 must not reprint P742 package rows, P732 admission rows,
  P745 alias rows, P746 signature rows, or P747 pairwise rows as a new result.
- Inference risk: metadata labels, filenames, theorem names, graph adjacency,
  predecessor prose, row order, schema labels, and paper-lane context are
  non-evidence unless explicit same-row package guards are present.
- Scope risk: no certificate discovery, factor search, leakage discovery,
  Coppersmith/lattice/GNFS work, remote/GPU compute, or practical RSA-break
  prose.

## Next Thread To Tug

Manager follow-up: review W01 for closure or paper packaging. Do not open W02
unless a future graph refresh records a new nonduplicate artifact delta beyond
metadata-only projection nonpromotion.
