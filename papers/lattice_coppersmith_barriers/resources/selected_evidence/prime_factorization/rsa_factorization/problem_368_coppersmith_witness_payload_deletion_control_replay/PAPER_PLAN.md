# Paper Plan

## Target Shape

Appendix potential: Coppersmith witness-payload deletion replay. It provides an
independent count table showing that deleted or missing witness payloads cannot
be promoted to root-recovery readiness in the named finite chain.

## Core Claim

W01 supports a bounded finite-row claim: in the retained
P243/P257/P266/P298/P308 deletion-control chain, rows with deleted or missing
Coppersmith witness payloads remain fail-closed and do not become
root-recovery-ready or endpoint-ready evidence.

## Baseline

Named predecessor artifacts: P243 deletion controls, P257 Lean guard, P266
independent verifier, P298 family index, P308 no-root-recovery matrix. P349 is a
held-out aggregate consistency check, not an input for row reconstruction.

## Figure/Table/Theorem Plan

Table 1: predecessor coverage and exact count conservation.

Table 2: deletion/family buckets, including 1,531 endpoint-payload-deleted
rows, 1,531 explicit-witness-deleted rows, 177 no-leak-rewrite rows, 610
unsupported-public-claim rows, 249 witness-source-declared rows, 14 P298 family
rows, 14 P308 matrix rows, and zero readiness/promotions.

Appendix note: why missing witness payload, deleted endpoint payload, and
aggregate-only family attachment are not Coppersmith root-recovery evidence.

## Reviewer Risks

Main risk: the result is a replayed finite barrier, not a new theorem or attack.
The paper value depends on independent reconstruction without importing P349 for
row-level facts and on keeping all claims bounded to named local artifacts.

## Closure Note

Manager closure 2026-05-24T02:40:40Z triaged W01 as a bounded barrier appendix
result. No second P368 work order is opened because the finite replay goal is
met; a future route would need a concrete new witness-payload source or endpoint
payload fixture.
