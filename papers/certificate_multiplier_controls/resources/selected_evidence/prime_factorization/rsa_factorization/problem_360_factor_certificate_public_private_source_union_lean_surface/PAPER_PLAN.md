# Paper Plan

## Target Shape

Section/appendix potential: factor-certificate public/private source-union Lean surface. It would give non-specialist readers a checked statement that only three explicit public certificate payload rows count as factor evidence while private controls, malformed rows, missing payloads, and unsupported public claims remain denied.

## Core Claim

Supported W01 claim: over the fixed 42-row P343 crosswalk, the P360 Lean
surface admits public payload status only for mut_006, mut_017, and mut_028,
and denies/fail-closes the 39 malformed, private-control, missing-payload,
unsupported-public-claim, and control rows.

## Baseline

P343 public/private source-union crosswalk; P314 theorem-surface matrix with
allowed=3 and denied=39; P328 public/private theorem index; P232 Lean mutation
guard; P262 independent verifier reconciliation.

## Figure/Table/Theorem Plan

- Table: complete in
  `workstreams/P360-W01-lean-source-union-surface/p360_source_union_surface.csv`.
- Theorem surface: complete in
  `workstreams/P360-W01-lean-source-union-surface/P360SourceUnionSurface.lean`,
  with a checked theorem that public permission implies membership in the three
  named public payload ids.
- Result note: explicitly state that this is not certificate generation, factor
  recovery, public-N factoring, or an asymptotic factoring claim.

## Reviewer Risks

- Risk: Lean file may only prove finite constructor coverage, not validate the
  upstream CSV join inside Lean. Mitigation: pair the Lean surface with a
  deterministic CSV replay and manifest digests.
- Risk: source-union/factor-certificate wording could be mistaken for a new RSA
  attack. Mitigation: keep all claims tied to named local mutation ids and the
  three explicit public payload rows.

## Manager Closure

Closed on 2026-05-24T01:55:33Z as a section/appendix theorem-surface result.
The remaining work is manuscript assembly only, not another solver work order:
cite the Lean theorem surface, the replay report, and the manifest digests, and
keep the result framed as an overclaim-prevention boundary rather than a
factoring method.
