# Paper Plan

## Target Shape

Short appendix or section for Factor-Certificate and Multiplier Control Surfaces: it turns the P750 closure result into a readable certificate-control theorem explaining, for each composed shortcut class, which explicit row-local guard prevents non-evidence from becoming P679/P011 factor-certificate evidence.

## Core Claim

Supported W01 claim: each of the 30 P750 composite non-evidence closure states
has an explicit row-local guard cutset, drawn from the P742 package-integrity
guard surface and witnessed through P743/P744, that blocks admission as
P679/P011 factor-certificate evidence.

## Baseline

P750 proves 30 composite non-evidence closure states and 15 transition families
but does not assign transition-aware guard cutsets. P743 and P744 prove static
guard irredundancy and 63 proper guard-subset witnesses but do not condition the
guards on P750 closure paths.

## Figure/Table/Theorem Plan

- Table: completed `guard_cutset_rows.csv` with one or more explicit blocking guard
  cutsets for every P750 closure state.
- Report: completed `report.json` with zero inferred identities, zero invented fields,
  zero predecessor rows promoted as factor evidence, and zero unsupported factor
  claims.
- Theorem surface: checked `P679CompositeGuardCutset.lean` with
  `composite_cutset_blocks_admission`, `no_summary_metadata_cutset_identity`,
  and `no_cutset_factor_claim`.

## Reviewer Risks

High duplicate pressure around P742/P743/P744/P750. W01 is useful only if it
creates the transition-aware cutset bridge; a reprint of static guard rows,
subset rows, or P750 closure counters should fail closed.

## Next Thread To Tug

Manager review should decide whether the completed W01 is enough for an
appendix/footnote contribution in the certificate-control paper lane or whether
P751 should be closed/archive-only after this bounded artifact.
