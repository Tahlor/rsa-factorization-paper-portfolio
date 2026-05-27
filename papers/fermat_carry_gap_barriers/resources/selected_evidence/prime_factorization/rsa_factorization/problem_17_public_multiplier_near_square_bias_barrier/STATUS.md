# Status

Current State: closed by manager review 2026-05-21T23:18:00Z after the
bounded public near-square multiplier benchmark failed the positive gate. The
worker artifact exists and supports a bounded no-improvement barrier for the
tested public near-square multiplier families.

Latest Assessment: `P017-W01-public-near-square-multiplier-benchmark` tested
three factor-independent public multiplier families (`dense_range`,
`b_smooth`, and `square_neighborhood`) on deterministic 32, 40, 48, 56, and
64 bit semiprime samples with two samples per bit size. The harness retained
the eight best near-square-scored `k` values per family/sample from public
`k <= 4096`, scanned up to 50000 Fermat offsets for `kN`, and verified square
rows by `gcd(a-b,N)` and `gcd(a+b,N)`. No row cleared the 10x fewer checked
offsets plus gcd-recovered-factor gate; no named family cleared the required
40, 48, 56, and 64 bit gate.

Manager Closure 2026-05-21T23:18:00Z:

- Close P017 as a bounded public near-square multiplier barrier. The problem's
  stop condition is met: the best bounded public multipliers failed to beat
  the direct Fermat gate under the predeclared CPU-local harness.
- Do not issue a follow-up invariant/proof order from this artifact, because no
  named public family cleared the positive gate.
- Let the scheduler/researcher backlog refill the active slot. Reopen only if a
  future candidate supplies a distinct RSA-specific, factor-independent
  multiplier mechanism with CPU-local success criteria.

Next Action: none inside problem_17.

Blocker: none recorded. The route is closed, not blocked.
