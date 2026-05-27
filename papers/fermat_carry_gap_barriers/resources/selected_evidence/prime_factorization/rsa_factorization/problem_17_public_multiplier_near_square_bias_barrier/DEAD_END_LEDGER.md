# Dead-End Ledger

Record failed pivots, negative results, blockers, and whether each item is a
useful paper result or only an execution obstacle.

## 2026-05-21: Public Near-Square Multiplier Benchmark

P017-W01 tested `dense_range`, `b_smooth`, and `square_neighborhood` public
multiplier families under a deterministic CPU-local harness. No row cleared the
10x fewer checked offsets plus gcd-recovered-factor gate, and no family cleared
the required 40, 48, 56, and 64 bit gate.

Outcome: useful negative evidence. This is a bounded no-improvement barrier for
the tested public near-square multiplier objective, not an execution blocker.
