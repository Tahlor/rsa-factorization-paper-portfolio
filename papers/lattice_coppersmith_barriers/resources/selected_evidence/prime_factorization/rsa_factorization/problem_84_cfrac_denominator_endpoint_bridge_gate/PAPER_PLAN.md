# Paper Plan

## Target Shape

Publishable as a certificate-pipeline appendix if it gives a single replayable gate from CFRAC aggregate rows to factor endpoints.

## Core Claim

Supported W01 claim: the named P072 supplied denominator-free CFRAC aggregate
row can be replayed through a single bridge gate that first verifies the square
congruence and then classifies the selected minus endpoint as nontrivial, while
the paired malformed compact row is rejected before endpoint classification.

## Baseline

Baselines:
- P072-W01/P072-W02 denominator-free aggregate evidence and product lemma.
- P082-W01 supplied square-congruence endpoint classifier.
- P059 supplied certificate linter reason-code discipline.

## Figure/Table/Theorem Plan

- Table: W01 two-row replay with expected and observed bridge outcomes, square
  congruence status, endpoint classes, selected branch, and reason code.
- Theorem/proof fragment: W01 standalone finite fixture theorem
  `p084_w01_denominator_free_minus_nontrivial_endpoint`.
- W02 package: paper-facing appendix note, machine-readable table verified
  against W01 JSON, and an explicit import-composition decision note. Complete
  as `workstreams/P084-W02-denominator-endpoint-appendix-package/`.

## Reviewer Risks

- Risk: the bridge may be only packaging if it does not produce a distinct
  replay or proof statement beyond P072 and P082.
- Risk: Lean imports may not compose across problem-local standalone files; this
  is acceptable only if the workstream records the exact blocker and preserves a
  CPU-local combined replay.
- Risk: claims must stay finite-fixture and supplied-certificate bounded.

## Closure

P084 is closed as of manager review 2026-05-22T13:00:35Z. The appendix package
is complete; no distinct theorem remains beyond W01's checked finite bridge
inside the current claim boundary.
