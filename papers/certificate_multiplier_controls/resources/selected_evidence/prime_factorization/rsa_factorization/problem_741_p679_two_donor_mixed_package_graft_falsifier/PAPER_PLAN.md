# Paper Plan

## Target Shape

Appendix-scale negative result for certificate_multiplier_controls: certificate evidence is not composable from separately valid rows. A non-specialist triage abstract can say that even mixing source provenance from one accepted P679 certificate and witness/payload from a different accepted certificate cannot manufacture admissible RSA factor evidence for another row.

## Core Claim

Checked by W01: over fixed local P722/P723/P730/P732 and P735-P740 control
artifacts, two-donor mixed source-plus-payload grafting does not create
admissible certificate evidence for accepted or denied recipient identities.
The report covers 13,651,680 pairwise-distinct accepted-recipient grafts and
4,588,800 denied-recipient grafts, with zero admissions, zero P011 validator
acceptances after mixed graft, zero invented fields, and zero inferred row
identities.

## Baseline

P735/P738 cover denied single-component source/payload splices, P736/P737 cover
accepted single-component source/payload swaps, P739 covers denied same-donor
full-package grafts, P740 covers accepted same-donor full-package grafts, and
P732 supplies the original/extension admission surface.

## Figure/Table/Theorem Plan

W01 produced `report.json`, `two_donor_family_pair_rows.csv`,
`two_donor_exception_rows.csv`, `P679TwoDonorMixedPackageGraft.lean`, and
`RESULT.md`. The paper-facing table is the donor-family-pair aggregate; the
exception table is header-only with zero data rows.

## Reviewer Risks

High duplicate pressure around P011/P643/P679/P722/P735-P740. The worker must
not replay same-donor full packages, single-component swaps, predecessor
counters, or graph adjacency as new evidence. Any row identity, source
provenance, witness/payload identity, validator status, or certificate
admissibility must come from explicit local row fields.

## Next Thread To Tug

No successor solver work order is open. Route W01 to paper assembly as appendix
evidence for certificate_multiplier_controls unless a refreshed graph records a
new source-backed nonduplicate artifact delta.
