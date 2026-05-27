# Status

Current State: closed on 2026-05-21T18:47:23Z. P010-W01 benchmark artifact
complete and P010-W02 proof-note artifact complete. P010-W01 produced a
deterministic CPU-local benchmark harness and JSON catalogue for truncated
high-bit and low-bit leakage of `p+q`, `phi(N)`, and `|p-q|` on generated
32-96 bit balanced semiprime samples. P010-W02 converted the benchmark
semantics into a compact hand-checkable note for fixed-`N` exact-leak factor
equivalence and truncated candidate spaces.

Checked Evidence:

- Workstream: `workstreams/P010-W01-symmetric-leakage-threshold-catalogue/`
- Result JSON: `symmetric_leakage_threshold_results.json`
- Rows: 450 leakage/truncation rows over 15 generated samples.
- Collision catalogue entries: 26 same-size distinct-sample witnesses.
- Direct exact-discriminant baseline failures: 0.
- Coppersmith proxy rows justified for shift synthesis: 0.
- Proof note: `workstreams/P010-W02-exact-leak-semantics-proof-note/exact_leak_semantics_note.md`.

Next Action: none inside problem_10. Let the scheduler/researcher backlog
refill the active slot if needed. The P010-W01 rows do not justify a
Coppersmith shift-synthesis follow-up, and P010-W02 leaves only optional
machine-checking of already hand-checked semantics.

Blocker: none. Closure basis: all truncated symmetric leaks in this track
reduce to direct exact-leak interval or congruence enumeration, with no sharper
row family or reproducible metric. Keep candidate-count semantics explicit:
for fixed `N`, a tested exact value of any of these symmetric leaks is
factor-equivalent; truncated leakage creates search cost, not multiple valid
factorizations of the same `N`.
