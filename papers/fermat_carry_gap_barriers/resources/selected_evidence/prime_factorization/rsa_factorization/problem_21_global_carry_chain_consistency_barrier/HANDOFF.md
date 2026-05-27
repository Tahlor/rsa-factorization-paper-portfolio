# Handoff

Read `PROBLEM.yaml` first, then `STATUS.md`, `CLAIMS.yaml`, the
2026-05-21T23:39:14Z manager review,
`workstreams/P021-W01-global-carry-branch-counter/RESULT.md`, and
`workstreams/P021-W02-carry-prefix-growth-note/RESULT.md`.

P021-W01 is complete. It built the first deterministic global-carry branch
counter for public `N`, bit-length bounds, and schoolbook carry recurrences.
The 24-bit and 32-bit rows completed exactly, while the 40-bit and 48-bit rows
hit the live-state cutoff with zero nonpublic forced-bit fraction.

Current bounded outcome: the W01 positive continuation metric is met only for
the adjacent 24-bit and 32-bit sample sets. The 40-bit and 48-bit rows are
branch-growth cutoff evidence, not larger-size positive evidence. Do not
restate this as a practical RSA factoring claim or as a theorem for all global
carry mechanisms. True factors were used only for sample generation and
post-run singleton checks.

P021-W02 is complete. It records the bounded barrier outcome: before the
balanced top-bit column, the public schoolbook prefix recurrence gives each
live state exactly two parity-compatible assignments for the next factor-bit
pair. This explains W01's early live-state doubling. The 24/32-bit rows later
filter to the two labeled leaves, but the 40/48-bit rows hit the live-state
cutoff at column 18 with zero nonpublic forced-bit fraction before this gives
a scaling mechanism.

Next manager action: close or deprecate this carry-successor route as a
branch-growth barrier unless a new public pruning invariant outside W01/W02 is
explicitly proposed in a separate work order. Keep this file short. Put run
logs in `.agent_runs/`, not here.

Manager closure at 2026-05-21T23:56:30Z:

- Closed Problem 21 as a branch-growth barrier for the implemented public
  schoolbook carry-chain successor route.
- The final supported state is W01 small-instance exact completion at 24/32
  bits, W01 cutoff branch-growth rows at 40/48 bits, and W02's recurrence note
  explaining early two-successor branching before the balanced top-bit column.
- No new solver work order is open. Reopen only for a future distinct
  RSA-specific candidate that supplies a new public pruning invariant outside
  the W01/W02 recurrence, without widening into SAT/SMT benchmarking, GNFS
  tuning, Coppersmith accounting, or practical-break claims.
