# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## W01 Evidence Summary

P079-W01 supplies the first checked evidence for the note. The Lean artifact
`workstreams/P079-W01-support-sumset-lower-bound-formal-gate/SupportSumsetLowerBound.lean`
checks two reusable finite support/sumset lower-bound theorems:
`P079.support_card_le_pair_sumset_card` and
`P079.support_card_le_triple_sumset_card`. These theorems are finite
cardinality gates over duplicate-free support and sumset-support lists soundly
generated from a supplied addition operation; they do not assert Coppersmith
recovery or lattice success.

The CPU replay
`workstreams/P079-W01-support-sumset-lower-bound-formal-gate/support_sumset_replay_result.json`
selects the seven P057 rows named in the work order and recomputes support,
`S+S`, and `S+S+S` metrics from stored support vectors with zero mismatches.
This supports a narrow source/accounting intake table for the named rows only.

## Closure Note

Manager review 2026-05-22T11:23:41Z closes P079 as a completed narrow formal
gate. The supported paper unit is the reusable finite Lean lower-bound gate plus
the seven-row zero-mismatch P057 replay table. The draft must not promote this
as Coppersmith recovery, root recovery, lattice success, ordinary-RSA leakage,
GNFS relevance, an asymptotic factoring improvement, or a practical RSA break.
