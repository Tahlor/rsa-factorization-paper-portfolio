# Handoff

P005 is closed as of manager review 2026-05-21T18:02:04Z. Read
`PROBLEM.yaml` first. `P005-W01-interval-leakage-catalogue` is complete.

Key result: the deterministic catalogue has 90 rows across 15 balanced
semiprime samples, two leakage models, and half-widths 2^4, 2^8, and 2^12.
Direct interval enumeration recovered every row; no Coppersmith-style proxy row
cleared the required feasible-plus-10x-better comparison against Fermat.

Next manager decision: treat this as a bounded Fermat-dominance barrier or
define a materially different leakage model. Do not open a Coppersmith synthesis
order from P005-W01 alone.

Closure decision: treat the completed catalogue as a bounded
Fermat-dominance barrier and do not issue P005-W02. The route triggered its
stop condition because the tested interval widths recover through direct
enumeration and no Coppersmith-style proxy row beats Fermat by 10x. Let the
researcher backlog refill the active slot. Reopen only for a materially
different explicit leakage source with its own falsifiable CPU-local baseline.
