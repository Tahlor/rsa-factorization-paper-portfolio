# Paper Plan

## Target Shape

Appendix or short section for certificate_multiplier_controls: a non-specialist reader can see why aggregate counts and compact histograms are useful audit summaries but cannot replace row-local certificate facts. The result is a falsifiable barrier around an evidence-compression shortcut, not an RSA break.

## Core Claim

Checked W01 evidence: aggregate/count-only signatures over the fixed
P679/P011/P732/P742-P745 local package lane are audit summaries, not row-local
factor-certificate evidence.

## Baseline

P742 package-integrity iff rows, P744 guard-subset lattice rows, P745
digest-alias nonpromotion rows, and P732 admission-surface rows.

## Figure/Table/Theorem Plan

- Table: `aggregate_count_signature_rows.csv`, 74 generated aggregate/count
  signature classes.
- Report: counters for 240 P742 positive packages, six guards, 12280 P745
  alias rows, seven signature kinds, 61 collision classes, zero
  count-signature admissions, and no-inference/no-solver safety counters.
- Lean: `P679AggregateCountSignatureNonpromotion.lean` with
  `aggregate_count_signature_not_certificate`,
  `histogram_collision_not_row_identity`, and
  `no_count_signature_factor_claim`.

## Reviewer Risks

- Duplicate risk is high: W01 must not reprint P742 package rows, P744 subset
  rows, P745 digest-alias rows, or P732 admission rows as the result.
- Any aggregate-only row identity, source, payload, or admission inference is a
  blocker, not evidence.
- The claim is finite and local; it is not a statistical cryptanalysis result
  and not an RSA break.

## Next Thread To Tug

No W02 is open. Use the W01 artifact as an appendix or short section unless a
future graph refresh records a genuinely new nonduplicate aggregate/count
signature delta.
