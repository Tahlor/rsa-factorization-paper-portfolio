# Status

Current State: closed as goal achieved on 2026-05-23T06:07:46Z. P222-W01
completed the finite supplied-bit mixed-radix permission bridge.

Latest Evidence: `workstreams/P222-W01-supplied-bit-mixed-radix-permission-lean-bridge/`
contains a CPU-local replay script, JSON report, compact constructor table,
Std-only Lean file, and `RESULT.md`. The self-test passes with exact P012
coverage of 1,125 rows, exact P172/P190 coverage of 2,641 represented source
rows, P190's 90 endpoint-allowed singleton direct-divisibility rows, and zero
promotion guard violations for public-source-only, independent-denied,
source-only, mixed-radix, supplied-bit, positive-width, unsupported,
missing-payload, or unjoined rows.

Latest Manager Review: W01 met the P222 success metric and adds material value
beyond P190 by providing the cross-source Lean bridge over P012/P146/P172/P190,
not just another endpoint table. The route is section/appendix material and is
closed rather than extended with a prose-only solver order.

Next Action: none for this active route. Future work should be a separate
source-artifact problem if new retained supplied-bit, mixed-radix, or endpoint
evidence appears; ordinary paper integration can cite the existing W01 table,
manifest, report, and theorem names.

Blocker: none recorded.

Claim Boundary: finite source/endpoint-permission compaction over named local
RSA-style semiprime artifacts only. No public leakage from `N`, hidden bit
discovery, Coppersmith, lattice, GNFS, asymptotic speed-up, root recovery,
factor search, GPU or remote compute, paid API, private credential, bounty,
leaderboard, or practical RSA break is in scope.

Close Decision: The finite bridge objective is complete. W01 covers the named
predecessor artifacts, preserves exact count/drift checks, denies unsupported
source-only promotions, and Lean-checks the finite permission theorems without
proof escapes. No next solver order is narrower than paper packaging.
