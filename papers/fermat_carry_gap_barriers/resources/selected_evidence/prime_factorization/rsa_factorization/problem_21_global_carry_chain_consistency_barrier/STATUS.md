# Status

Current State: closed by manager review 2026-05-21T23:56:30Z as a
branch-growth barrier for the implemented public global carry-chain successor
route. W01 and W02 are complete.

Latest Artifact Assessment: P021-W01 produced a deterministic CPU-local
public-`N` schoolbook carry-prefix counter and JSON result table for two
generated balanced semiprime samples at each total bit size 24, 32, 40, and 48.
The 24-bit and 32-bit rows complete exactly with no singleton mismatches. The
40-bit and 48-bit rows hit the 250,000 live-state cutoff after 19 processed
columns, with 262,144 live states and zero nonpublic forced-bit fraction.
P008-W04 remains only a local-window negative baseline and does not settle the
global state space.

Supported Statement: the W01 positive continuation metric is met for the
adjacent 24-bit and 32-bit sample sets only; no larger-size positive claim is
supported because the 40-bit and 48-bit rows are cutoff branch-growth evidence.
W02 explains the early-column live-state growth from the public schoolbook
carry recurrence: for columns before the balanced top-bit constraint, each
live prefix has exactly two parity-compatible assignments to the next factor
bit pair. See `CLAIMS.yaml` claims `P021-W01-C1` and `P021-W02-C1`.

Manager Closure 2026-05-21T23:56:30Z: close Problem 21. W02 supports the
branch-growth barrier outcome rather than a Lean proof-skeleton continuation.
The 24/32-bit exact rows filter only after early doubling reaches the top-bit
column, while the 40/48-bit rows hit the 250,000 live-state cutoff at column
18 with zero nonpublic forced-bit fraction before the relevant top-bit columns
can reduce branching. No new solver work order is open because the current
evidence identifies no public pruning invariant outside W01/W02.

Next Action: none inside problem_21. Let the scheduler/researcher backlog
refill the active slot with a distinct RSA-factorization candidate.

Blocker: none. The route is closed, not blocked.
