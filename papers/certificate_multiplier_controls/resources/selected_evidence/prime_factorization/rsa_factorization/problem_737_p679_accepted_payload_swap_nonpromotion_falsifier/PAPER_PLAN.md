# Paper Plan

## Target Shape

Appendix-scale negative result for the certificate_multiplier_controls lane: even valid P679 certificate payloads remain row-local evidence. A non-specialist reader can see that an accepted witness/payload cannot be moved to a neighboring accepted row to manufacture RSA factor evidence; the result supports the paper's no-private-inference and fail-closed source-control thesis.

## Core Claim

Checked W01 claim: over the fixed P722/P729/P730/P732/P736 local artifacts, no
ordered nonself swap of an accepted P679 witness/payload package between the
240 admissible original and extension rows remains admissible certificate
evidence. This is a finite row-local nonpromotion claim, not a factor-recovery
claim.

## Baseline

Baseline artifacts: P722 accepted-witness P011 validator replay, P729 original
partition, P730 extension partition, P731/P733 required-field deletion
falsifiers, P732 original-extension admission surface, P734 key-collision
falsifier, P735 denied source-splice falsifier, and P736 accepted source-swap
falsifier.

## Figure/Table/Theorem Plan

Table: `accepted_payload_swap_rows.csv` with 57,360 ordered nonself mutation
rows, including subject row, payload-package row, original/extension class
status, validator/admission status, no-inference guard, duplicate-boundary flag,
and claim-boundary note.

Report: `report.json` with counters from the W01 success metric.

Theorem surface: `P679AcceptedPayloadSwap.lean` with Std-only finite constants
and theorem labels for total mutation coverage, original/extension nonpromotion,
zero validator acceptance after payload swap, zero class misclassification,
zero invented payload fields, zero inferred row identity, zero predecessor-row
promotion, zero solver/search execution, and zero unsupported factor claim.

W01 status: complete. The report records 57,360 ordered nonself payload-swap
mutations and zero admissions or unsupported promotions.

## Reviewer Risks

- High duplicate pressure around P011/P643/P679/P722/P732/P736. W01 is useful
  only if it emits the accepted-to-accepted witness/payload mutation corpus; a
  replay of source-swap, deletion, admission-surface, or partition counters is
  duplicate packaging.
- Payload packages must be explicit row-local fields. Missing witness/payload
  data must become blocker rows rather than inferred identities.
- The artifact must not imply public multiplier discovery, private certificate
  inference, factor search, Coppersmith/lattice/GNFS execution, or practical RSA
  breakage.

## Next Thread To Tug

No successor solver work order is open. Route the checked W01 artifact to
manager review/publication assembly unless a refreshed graph records a new
nonduplicate certificate_multiplier_controls delta.
