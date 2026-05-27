# Paper Plan

## Target Shape

Section potential: a relation-dependency certificate guard. A non-specialist abstract can say a dependency mask or public-discovery label is not enough to support an RSA factor claim; the replay fields and endpoint payload must still join exactly before a relation-derived certificate is evidence.

## Core Claim

Promoted by W01: over the finite retained P110/P198/P234/P236 predecessor
artifacts named in the W01 report, a dependency row is endpoint-supported only
when retained replay/payload endpoint evidence or an equivalent accepted P236
endpoint constructor remains. Missing replay fields, missing payload joins,
dependency-mask-only, public-discovery-only, endpoint-payload-only, unsupported
dependency-claim, and malformed/drift rows are denied.

## Baseline

P110 relation/payload join matrix; P198 public-discovery payload Lean bridge;
P234 replay/payload mutation suite; P236 cross-family endpoint-schema Lean core.

## Figure/Table/Theorem Plan

- Table: W01 now provides `p248_replay_payload_guard_summary.csv`, preserving
  P234 mutation families, counts, verdicts, mapped P248 constructors, endpoint
  support decisions, denial reasons, and evidence-path counts.
- Theorem: W01 now provides `ReplayPayloadGuardSupported` iff the row is
  drift-free and has retained endpoint payload or an accepted P236 endpoint
  constructor.
- Denial lemmas: W01 now proves denial for replay-field missing,
  payload-join missing, dependency-mask-only, public-discovery-only,
  endpoint-payload-only, unsupported dependency claim, and malformed/drift rows.
- Appendix note: exact predecessor counts and guard counters inherited from
  P110/P198/P234/P236.

## Reviewer Risks

- The guard must not imply relation generation, dependency discovery, strict
  all-recorded replay, or factor recovery.
- The worker must fail closed on unmapped P234 labels or on any count drift in
  predecessor reports.
- P236 endpoint constructors may be grouped/bucketed; the worker must avoid
  inventing row-level joins across predecessor schemas.
- If an existing Lean file already proves the same P234 replay/payload deletion
  semantics, P248 should be closed as subsumed rather than duplicating it.

## Next Thread To Tug

No solver thread remains inside P248. The next useful step is publication
packaging: cite W01 as the relation-dependency replay/payload endpoint guard,
or open a new scoped source-schema integration problem if broader mechanization
is needed.
