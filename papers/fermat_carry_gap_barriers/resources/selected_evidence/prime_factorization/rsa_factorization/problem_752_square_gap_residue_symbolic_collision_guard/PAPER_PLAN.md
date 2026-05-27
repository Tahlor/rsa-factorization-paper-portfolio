# Paper Plan

## Target Shape

Section potential for Fermat, Square-Gap, Carry, and Mixed-Radix Barriers: a non-specialist reader can see that public residue and near-square summaries can collide for structural reasons, while the retained witness fields needed for a factor certificate remain separate, explicit evidence. This is a precise barrier theorem, not a factoring method.

## Core Claim

W01 supports a finite symbolic-guard claim: public residue-summary and
square-gap-summary token equality is a symbolic collision condition only; it
does not imply retained CRT payload equality, exact square-gap witness equality,
or P011 factor-certificate evidence without explicit retained fields.

## Baseline

P724 supplies the bounded generated-row theorem surface; P717 supplies the
bounded construction rows; P676, P677, and P681 supply retained exact-witness,
finite collision, and P011 nonpromotion controls.

## Figure/Table/Theorem Plan

Table: `symbolic_collision_guard_rows.csv` with 16 fresh bounded witness rows
under 100000 and explicit nonpromotion counters.

Theorem surface: `SquareGapResidueSymbolicCollisionGuard.lean` with
`summary_token_collision_not_retained_witness`,
`retained_fields_required_for_p011`, and
`no_symbolic_collision_factor_claim`.

Current W01 status: complete and checked.

## Reviewer Risks

- Duplicate risk: W01 is useful only if it abstracts public-summary token
  predicates and generates fresh witness-exclusion rows, not if it reprints P724
  or P717 rows.
- Inference risk: missing retained CRT, exact square-gap witness, source,
  product, or row identity fields must be blocker rows, never inferred from
  public summaries.
- Scope risk: no factor recovery, Fermat acceleration, residue search,
  Coppersmith/lattice/GNFS execution, remote/GPU compute, or practical
  RSA-break claims.

## Next Thread To Tug

Fold W01 into the Fermat, Square-Gap, Carry, and Mixed-Radix Barriers
manuscript as the symbolic public-summary token guard section. The
2026-05-26T05:52:29Z manager review retained W01 only for that bounded
nonduplicate artifact delta after checking the generated
2026-05-26T05:48:41+00:00 graph/context pack, with
`manager_decision: continue_current_paper_lane`,
`manager_action: retain_independent`, `main_search_effort: priority`, and
priority 81.
Do not open broader solver/search work without a refreshed graph-backed
nonduplicate artifact delta.
