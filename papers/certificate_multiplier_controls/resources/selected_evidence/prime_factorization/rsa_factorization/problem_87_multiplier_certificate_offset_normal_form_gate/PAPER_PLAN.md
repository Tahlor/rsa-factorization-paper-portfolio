# Paper Plan

## Target Shape

Publishable as a formal source-boundary note for multiplier-assisted Fermat variants.

## Core Claim

Supported by W01 evidence: a supplied multiplier certificate can be entered
into Fermat offset accounting only after source admissibility and the exact
difference-of-squares normal-form condition are both checked; otherwise it
remains square-congruence transfer evidence, not an offset-improvement row.

## Baseline

P033 source/precondition gate for supplied multiplier certificates; P034
supplied factor-pair Fermat offset transfer; P069 same-parity minimum-midpoint
first-success theorem; P017 bounded public multiplier near-square benchmark.

## Figure/Table/Theorem Plan

- Theorem: exact supplied certificate normal form from
  `x*x = k*N + y*y`, ceil-square-root witness `s`, and same-parity factor-pair
  midpoint data to offset `x - s`; W01 checks
  `exact_certificate_row_at_offset` and
  `exact_certificate_first_success_from_minimum_midpoint`.
- Table: P033 accepted/rejected source rows classified as exact Fermat
  normal-form rows versus transfer-only or rejected rows; W01 reports 5
  transfer-only non-Fermat accepted rows and 7 rejected rows.
- Table: selected P034/P069 retained rows replayed under the same normal-form
  fields; W01 includes all 51 square-found rows with zero offset mismatches.

## Reviewer Risks

- P033 square-congruence rows are not automatically Fermat offset rows; W01
  must fail closed on rows where `x*x - y*y` is a multiple of `k*N` but not
  exactly `k*N`.
- P034/P069 use supplied target/factor-pair information. The paper boundary
  must not imply public multiplier discovery, public-`N`-only factoring, or
  practical RSA breakage.
- P017 rows are retained toy fixtures only; no larger multiplier search or
  asymptotic claim is supported.
- W01's CPU claims are finite-fixture replay claims and should remain separate
  from the checked Lean theorem claims in manuscript language.

## Next Thread To Tug

Collect supplied multiplier rows and encode the exact conditions under which multiplier offset transfer is just Fermat accounting on the supplied factor pair.
