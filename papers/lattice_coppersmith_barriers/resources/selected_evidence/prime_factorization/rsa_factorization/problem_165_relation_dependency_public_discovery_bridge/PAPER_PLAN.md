# Paper Plan

## Target Shape

Section potential: a relation-dependency evidence ladder. A non-specialist abstract can say aggregate relation evidence and supplied masks are not public discovery unless replay fields connect them to a nontrivial factor payload.

## Core Claim

Target claim, not yet established: over the named finite P142/P144
RSA-style relation/dependency rows, public-discovery permission is denied for
aggregate-only relation evidence, missing replay fields, endpoint payloads
without dependency replay, supplied-mask-only rows, unsupported discovered
relation/dependency claims, drifted rows, and under-specified rows. The only
allowed finite constructor is a replayable dependency endpoint with retained
named replay fields plus accepted nontrivial endpoint payload evidence.

## Baseline

Primary baselines:

- P094/P110 provide retained source-field and exact join evidence for relation
  replay/payload rows.
- P142 classifies 61 P124 endpoint-boundary rows with zero inherited drift and
  checks a Std-only replay-field obligation gate.
- P144 classifies 67 P122 dependency endpoint rows with zero inherited drift and
  checks a Std-only dependency endpoint permission bridge.
- P035 supplies aggregate relation rows that remain aggregate-only when strict
  replay fields are absent.

## Figure/Table/Theorem Plan

- Table: P165 public-discovery constructor ladder with source artifact, allowed
  or denied permission, required fields, and reason code.
- Theorem: checked finite Lean predicate proving denial for aggregate-only,
  replay-fields-missing, supplied-mask-only, endpoint-without-replay, and
  unsupported constructors; only replay-plus-accepted-nontrivial-endpoint can
  imply public-discovery permission.
- Replay table: P142/P144/P094/P110 source coverage and drift checks inherited
  with no silent drops.

## Reviewer Risks

- This can collapse into a duplicate of P142 or P144 if the worker only renames
  their verdicts. W01 must add the public-discovery permission layer across the
  relation and dependency evidence families.
- The result is a finite retained-row evidence boundary. It must not be
  described as relation discovery, lattice/CVP progress, Coppersmith/GNFS
  progress, public-N factor recovery, asymptotic speed-up, or a practical RSA
  break.

## Next Thread To Tug

P165-W01 completed the first bridge. The next manager decision is paper shaping:
either use the bridge as section/appendix material for the relation-dependency
evidence ladder, or close/deprecate P165 if the completed result is best treated
as a narrow synthesis of P142/P144.
