# Status

Current State: closed as goal achieved on 2026-05-23T21:30:12Z. P287 has a
deterministic CPU-local crosscheck artifact that joins all 156 P264
reconciliation rows exactly once to the P275 minimality classifier rows, maps
each mutation label to the P250 Lean constructor/theorem surface, and confirms
that forbidden or metadata-only labels have zero endpoint-permission and zero
factor-certificate promotions.

Latest Worker Result: `P287-W01-replay-field-minimality-crosscheck` passed.
The report and CSV tables are under
`workstreams/P287-W01-replay-field-minimality-crosscheck/`, and
`artifacts/manifest.json` records input/output paths, SHA256 digests, counts,
constructor/theorem mappings, forbidden-promotion counters, and self-test
status.

Latest Review: `manager_reviews/20260523T213012Z_manager_closure.md`.

Close Decision: record as appendix/footnote material and open no new solver
order. The optional Lean-stub idea would only formalize the already checked
label-level crosswalk theorem surface; it is not required for the finite
empirical barrier claim. Do not widen into lattice reduction, CVP/SVP solving,
relation generation, endpoint synthesis, public-N factor search, GNFS tuning,
GPU/remote compute, paid APIs, private credentials, bounties, or leaderboards.

Blocker: none recorded.
