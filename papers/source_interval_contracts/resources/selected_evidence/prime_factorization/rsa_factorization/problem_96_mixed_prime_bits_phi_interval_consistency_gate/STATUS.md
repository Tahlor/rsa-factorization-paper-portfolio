# Status

Current State: closed by manager review 2026-05-22T21:01:53Z. P096 has a
deterministic CPU-local mixed-source catalogue under
`workstreams/P096-W01-mixed-bit-phi-direct-intersection-catalogue/` and a
source-set proof note under `workstreams/P096-W02-source-set-proof-note/`. The
route supports a bounded direct-intersection barrier only.

Latest Manager Decision: preserve P096 as appendix/footnote source-intersection
evidence and close the route. W02 records that the mixed gate is exactly the
direct intersection of the supplied p-bit candidate set and the supplied
phi-interval candidate set, with factor recovery only when an explicit
singleton divisibility certificate is present. No new P096 work order is open.

Latest Worker Result: `P096-W01-mixed-bit-phi-direct-intersection-catalogue`
generated 90 toy RSA-style semiprime rows across high-bit p, low-bit p, and
same-prime high+low p predicate families, with phi radii 0, 1, and 4. The
replay reports zero true-factor containment failures, 90 phi-only singleton
rows, 90 mixed singleton rows, 90 accepted singleton divisibility certificates,
and zero rows claiming improvement beyond direct source intersection.

Active Work Order: none.

Latest W02 Result: `P096-W02-source-set-proof-note` produced `PROOF_NOTE.md`,
`source_set_checklist.json`, and `RESULT.md`. The proof note defines `B`, `F`,
and `M`, proves `M = B ∩ F` by both inclusions, records the singleton
divisibility certificate condition, and cites W01's exact aggregate counts.

Manager Verification 2026-05-22T21:01:53Z: re-ran the W01 self-test, validated
the W01 report JSON, W02 checklist JSON, and artifact manifest JSON, and
checked all seven manifest SHA256 digests. The W01 self-test again reported 90
rows, zero containment failures, and zero overclaim-without-certificate rows.

Blocker: none recorded. The route is closed because W01 and W02 complete the
bounded source-intersection barrier; further work would restate the same
source-set accounting, add optional Lean checking for a low-risk prose note, or
widen outside the P096 claim boundary.

Claim Boundary: explicitly supplied p-bit predicates and explicitly supplied
closed phi(N) intervals for generated toy RSA-style semiprimes only. No ordinary
public-N leakage, Coppersmith/lattice speed-up, side-channel acquisition,
private-key recovery, GNFS relevance, remote compute, GPU result, paid API,
external factor database, leaderboard, or practical RSA break is supported.
