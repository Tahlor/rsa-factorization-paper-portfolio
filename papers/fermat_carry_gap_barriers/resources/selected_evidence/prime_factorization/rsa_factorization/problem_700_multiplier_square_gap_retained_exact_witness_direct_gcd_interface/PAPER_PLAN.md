# Paper Plan

## Target Shape

Appendix potential: a precise bridge showing when multiplier direct-GCD evidence and square-gap exact witnesses are retained factor-certificate evidence, and why branch or gap summaries are insufficient.

## Core Claim

Checked W01 claim: over fixed local P673 multiplier retained direct-GCD rows
and P676 square-gap retained exact-witness rows, a common retained interface
admits retained positives only when explicit retained payload, product or
certificate payload, source provenance, row identity, no-inference guard, P643
retained-field support, and P679/P011 witness linkage are present. Branch and
gap summaries remain non-evidence.

## Baseline

P673 and P676 are family-local theorem surfaces. P643 supplies the retained
field schema and P679 supplies explicit P011 witness-link checks. P692 is the
nearest negative predecessor, but it covers branch-summary nontransfer rather
than a positive retained-interface theorem. P686 and P695 are adjacent common
interfaces over different family pairs.

## Figure/Table/Theorem Plan

- Table: normalized P673/P676 common-interface rows with retained positives and
  denied summary/mutation/control rows.
- Report: counters for family count, retained controls, summary negatives,
  P011 witness links, missing common fields, summary acceptances, invented or
  inferred fields, duplicate promotion, solver execution, and unsupported
  factor claims.
- Lean: Std-only finite constants and theorem labels for retained-interface
  sufficiency, summary rejection, explicit P011-link requirement, no invented
  fields, no duplicate predecessor-row promotion, no search/solver execution,
  and no unsupported factor claim.

## Reviewer Risks

- Duplicate risk is high because P692, P686, and P695 are nearby. W01 must keep
  them as duplicate-boundary context only and must not repackage their theorem
  surfaces.
- P679 witness rows may establish explicit linkage but must not be promoted as
  new factor evidence.
- Missing retained payload, product/certificate payload, source, row, P643, or
  P679 fields must fail closed; no field invention or inferred joins.
- No practical RSA break, multiplier search, square-gap search, factor search,
  Coppersmith/lattice/GNFS work, remote compute, or GPU work is in scope.

## Next Thread To Tug

Manager consolidation review on 2026-05-25T05:44:22Z chose
`manager_action=mark_supporting`. The checked W01 interface is sufficient
supporting appendix material for `fermat_carry_gap_barriers`; do not broaden
into solver/search work or open a W02 unless a future graph refresh identifies a
new nonduplicate retained row class.

## W01 Evidence Snapshot

W01 checked 2026-05-25T05:29:16Z with `exact_witness_family_count=2`, 24
accepted multiplier retained positives, 24 accepted square-gap retained
positives, 240 denied summary/mutation/support controls, 48 P679/P011 witness
links, and zero missing-field, summary-acceptance, invented/inferred,
predecessor-promotion, search/execution, or unsupported-factor counters.
