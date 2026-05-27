# Paper Plan

## Target Shape

Appendix potential: independent verifier for interval mutation evidence. A non-specialist abstract can say interval narrowing from approximate phi or balance hints is not factor evidence unless it reaches a singleton or endpoint payload; the verifier checks the mutation table that enforces this boundary.

## Core Claim

W01 supports an implementation-independent parser/replay claim: the P242
verifier confirms P217's finite 45-row mutation table, exact count/guard
summaries, manifest digest coverage, and available predecessor coverage fields
over retained P129/P153/P167/P191/P203 reports.

## Baseline

Baseline evidence is P217 W01 itself, plus related endpoint-boundary work in
P129, P153, P167, P191, P203, and the broader P239 Lean guard.

## Figure/Table/Theorem Plan

Candidate appendix table: P217 source-family counts, mutation-label counts,
endpoint permission counts, forbidden-promotion guard counters, and manifest
digest verification status as independently recomputed by W01.

## Reviewer Risks

Primary risk: accidental dependence on P217's implementation. W01 mitigates this
with a standard-library verifier that treats P217's replay script as an opaque
file for SHA256 coverage only. Remaining risk: P203 retains aggregate coverage
fields rather than one mapping row per aggregate predecessor row, so P242 records
that retained-field limitation.

## Closure

Manager decision: W01 is enough for an appendix-level verification result. No
additional solver work order is needed for P242 because the bounded verifier
target is complete.
