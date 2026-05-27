# Paper Plan

## Target Shape

Appendix-note potential: define a completeness checklist for multiplier square certificates. The non-specialist story is that checking a supplied square relation is useful, but it is not the same as discovering the first Fermat offset unless the payload proves that exact boundary.

## Core Claim

Supported finite claim: on the retained P087/P091 source artifacts checked by
W01, a supplied multiplier square certificate is not promoted to exact
Fermat-offset evidence unless it carries source/gate status, `k` and retained
`T = k*N` or equivalent, parity/same-parity status, ceil-square-root or
midpoint/offset data, an exact square-gap witness, and nontrivial
endpoint/factor-branch fields. Transfer-only square-congruence rows remain a
separate certificate class.

## Baseline

P087 normal-form gate over P033/P034/P069 rows and P091 fail-closed payload
normal-form validator. Earlier baselines are P033 source/precondition gating,
P034 factor-pair offset transfer, and P069 same-parity minimum-offset replay.

## Figure/Table/Theorem Plan

- Table: required payload fields by verdict class
  (`reject_source_or_transfer_gate`, `accept_transfer_only_non_fermat`,
  `accept_offset_fixture_from_p034_p069`, `reject_no_same_parity_no_square_kN_2_mod_4`,
  `non_normal_form_scan_cap_exhausted_minimum_offset_recorded`).
- Table: W01 row counts and zero-drift verdict checks across P033 fixtures,
  P033 emitted rows, P087 P034/P069 retained-row summaries, and P091 fixtures.
- No theorem note is required for P105; W01 is a CPU-local finite payload
  linter and table-check artifact.

## Reviewer Risks

- This gate is a completeness and claim-boundary linter, not a multiplier search
  or a new factoring mechanism.
- P087's report stores compact P034/P069 selected rows plus aggregate counts, so
  W01 must avoid inventing per-row fields where only aggregate evidence is
  retained.
- P091 validates other certificate families; W01 may reuse its fail-closed
  pattern but must keep multiplier-specific payload requirements distinct.

## Closure

Closed as an appendix/footnote gate on 2026-05-22T21:40:04Z. A successor would
need a new retained multiplier-certificate source artifact; otherwise it would
only duplicate the W01 linter or widen outside the supplied-certificate payload
boundary.
