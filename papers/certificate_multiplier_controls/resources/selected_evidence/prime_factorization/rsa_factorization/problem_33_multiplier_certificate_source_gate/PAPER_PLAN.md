# Paper Plan

## Target Shape

A compact verifier appendix for multiplier square-congruence certificates, separating valid transfer preconditions from invalid kN congruence coincidences.

## Core Claim

Evidenced by P033-W01 for a finite fixture table: a reusable CPU-local
source/precondition gate classifies 12 supplied multiplier square-congruence
certificate rows before P028 transfer, separating valid transfer inputs,
branch-ready rows, transfer-only rows, and precise rejection reasons.

## Baseline

Primary baseline: P028 `squareCongruenceMulLeftTransfer` and P028 W01/W02
fixture packaging. Certificate endpoint baseline: P011 square-congruence gcd
certificate kernel.

## Figure/Table/Theorem Plan

- Table: 12 supplied certificate rows with `k` source, `N`, `k`, `x`,
  `y`, transfer premise status, selected branch, branch gcd status, expected
  disposition, and rejection reason.
- Appendix artifact: deterministic validator output plus Lean-ready
  precondition list for rows accepted by the gate.
- No new theorem is planned for W01; it is a CPU-local precondition/emitter
  artifact that targets P028's existing theorem shape.

## Reviewer Risks

- Risk: the gate may collapse to P028's existing three-fixture validator. W01
  added reusable source labels and isolated rejection reasons across 12 rows.
- Risk: invalid examples could smuggle in hidden factor-derived `k` values.
  W01 must reject such source labels and avoid search-derived rows.
- Risk: accepting rows with only trivial gcd branches could be confused with
  factor production. W01 must distinguish transfer acceptance from
  factor-branch readiness.

## Next Thread To Tug

None inside P033 after manager closure 2026-05-22T06:04:32Z. Package the W01
fixture table and emitter output by citation from the existing artifacts; do
not open a packaging-only solver order.
