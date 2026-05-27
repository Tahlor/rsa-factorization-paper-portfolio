# Paper Plan

## Target Shape

Appendix/footnote: square-gap digest mismatch manifest policy bridge. It
explains to a non-specialist that a changed predecessor artifact is quarantined
as a reproducibility failure, so square-gap/Fermat rows are not promoted unless
their manifest evidence matches exactly.

## Core Claim

A finite manifest-policy bridge can quarantine the P259 report digest mismatch
as stale provenance, not endpoint factor evidence, while preserving the P324
row partition: 28 retained endpoint-evidence rows, 11 fail-closed rows, and 87
non-endpoint denied rows over the 126 P294/P324 square-gap/Fermat rows.

W01 now verifies this claim as empirical/replay evidence with a deterministic
standard-library builder, compact JSON report, 126-row CSV bridge table, and
manifest entry. No P345 Lean theorem was emitted.

## Baseline

P324 fail-closed digest Lean boundary, P310 provenance-boundary certificate,
P294 mismatch-aware count matrix, P269 independent verifier, and P259 endpoint
permission guard.

## Figure/Table/Theorem Plan

- Table: W01 126-row bridge keyed by P324/P294 row identity with
  P310/P294/P269/P259 provenance fields and the closed policy decision for each
  row.
- Figure: one digest-gate flow from predecessor manifest mismatch to fail-closed
  provenance blocker to endpoint-permission denial.
- Optional theorem: a Std-only finite policy lemma that
  `deny_stale_manifest_digest` cannot imply endpoint permission.

## Reviewer Risks

- This is a reproducibility and policy-boundary result, not new factorization
  evidence.
- The bridge is only as strong as the finite predecessor artifacts it cites; it
  must fail closed on count drift or digest drift.
- The paper value is likely appendix/footnote unless W01 yields a reusable
  manifest-policy skeleton across several square-gap/Fermat artifacts.

## Manager Closure

P345 is closed as goal achieved. W01 is sufficient appendix/footnote material.
No P345 successor work order is opened; optional Lean packaging of the stale
digest denial belongs to the researcher backlog rather than this completed
active slot.
