# Paper Plan

## Target Shape

Publishable as a formal source-boundary appendix for totient/Carmichael leakage claims.

## Core Claim

Supported for the finite W01 rows: explicitly supplied `phi(N)`,
`lambda(N)`, and cofactor records must pass a dual-source consistency gate
before they can be used as certificate rows. Bare `lambda(N)` alone is rejected
at the source boundary. The current support is limited to the named toy rows in
`CLAIMS.yaml`.

## Baseline

P030 supplied `phi` and `lambda`-plus-cofactor bridge certificates; P074
lambda/cofactor divisor-set gate; P045 bare-lambda cofactor ambiguity
catalogue.

## Figure/Table/Theorem Plan

- Table: selected accepted dual-source row(s), inconsistent supplied-source
  row(s), and lambda-only ambiguous row(s) with reason codes.
- Theorem/gate: standalone finite Lean predicate or exact blocker for supplied
  `phi = lambda * cofactor`, exact-D discriminant/parity/product checks, and
  rejection of missing cofactor/source fields.
- Replay: CPU-local JSON report comparing selected rows against P030/P074/P045
  baseline outcomes with zero mismatches before claims are promoted.

## Reviewer Risks

- Risk: the gate may be mostly a synthesis of P030 and P074. Mitigation: P088
  must demonstrate the specific dual-source consistency boundary, not restate
  lambda/cofactor acceptance alone.
- Risk: bare-lambda rows could be misread as factor recovery evidence.
  Mitigation: reason codes must reject missing cofactor/source fields and the
  claim boundary must rule out public-`N` or bare-lambda recovery.

## Closure Note

P088 is closed after P088-W01. The finite appendix gate is sufficient for this
problem's recorded success metric; any broader Lean lemma should be opened only
from a new source artifact or theorem target, not as a speculative continuation
of this track.
