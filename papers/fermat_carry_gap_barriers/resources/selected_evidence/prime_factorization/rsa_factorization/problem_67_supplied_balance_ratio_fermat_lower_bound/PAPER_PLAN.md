# Paper Plan

## Target Shape

A finite barrier table showing how supplied balance intervals translate to
lower bounds, not speed-ups, for Fermat scans.

## Core Claim

For the finite W01 catalogue, explicitly supplied balance-ratio or
factor-interval records induce checked intervals on the Fermat success midpoint
and lower-bound/accounting rows for scan offsets. The evidence does not create
a public-N-only speed-up over direct enumeration of the supplied
side-information interval.

## Baseline

P005 direct midpoint/gap interval enumeration is the primary baseline. P025 is
the finite balanced-gap lower-bound theorem to compare against, and P009 is the
explicit gap identity used for arithmetic replay.

## Figure/Table/Theorem Plan

- Done in W01 JSON: deterministic toy semiprime rows with supplied `q/p` bands
  and factor-interval bands, induced `p`, `q`, `A=(p+q)/2`, and offset
  intervals.
- Done in W01 JSON: exact first Fermat offset `A-ceil_sqrt(N)`, certified
  lower bound, direct candidate count, and mismatch flags.
- Optional theorem note after W01: interval-to-midpoint lower-bound implication
  only if the manager wants paper packaging beyond the finite table.

## Reviewer Risks

- A supplied ratio band is side information, not public RSA data.
- Too-wide bands may only restate direct Fermat enumeration; that is a valid
  stop condition, not a solver result.
- Generated toy rows support finite accounting only and do not justify
  average-case prime-gap or practical-break claims.

## Next Thread To Tug

None inside P067 after manager closure 2026-05-22T09:17:33Z. The reusable
paper contribution is the finite W01 table and its claim boundary. A separate
proof-note-only task is not opened because it would package the same result
rather than add a distinct RSA-factorization-specific solver artifact.
