# Paper Plan

## Target Shape

Appendix potential: independent verifier for continued-fraction retention deletion. A non-specialist abstract can say the continued-fraction route only supports factor claims through retained endpoint certificates; deleting the retention payload makes every tested row unsupported, and an independent checker confirms the Lean guard's input table.

## Core Claim

W01 evidence now supports a finite independent-replay claim: over the named
P214/P240 CFRAC retention-deletion artifacts, an independent checker that does
not import or execute P240's implementation reproduces the 47-row deletion
table, the all-unsupported verdict count, the zero-promotion guard counters,
and the P240 Lean guard status.

## Baseline

P214 endpoint-retention boundary report/table/Lean gate and P240
retention-deletion guard report/table/Lean gate.

## Figure/Table/Theorem Plan

- Table: P252 independent row reconciliation with P240 mutation id, P214 source
  row identity, mutation kind, recomputed verdict, denial reason, and evidence
  paths is now available at
  `workstreams/P252-W01-independent-cfrac-deletion-verifier/p252_reconciliation_table.csv`.
- Theorem/status note: W01 checks the P240 Lean guard locally, scans for proof
  placeholders, and confirms all 18 theorem names reported by P240 are present
  in the Lean source without promoting a new theorem.
- Counter summary: W01 records 47 deletion rows, 43 recurrence-deleted rows, 4
  certificate-deleted rows, 47 unsupported verdicts, zero public-claim
  promotions, zero count drift, zero unknown labels, and zero manifest
  inconsistencies.

## Reviewer Risks

- Independence risk: W01 must not import or execute P240's Python checker.
- Scope risk: W01 must not generate new continued-fraction rows or claim factor
  recovery.
- Evidence risk: if P214 source-row identities cannot be matched for all 47
  P240 deletion rows, the result should fail closed as an audit blocker rather
  than promote a claim.

## Next Thread To Tug

Closed after W01. The completed verifier is enough for appendix/footnote
evidence; paper packaging can cite the existing report, reconciliation table,
Lean status summary, and manifest without opening another solver work order.
