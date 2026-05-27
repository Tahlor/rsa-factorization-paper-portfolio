# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Public Near-Square Multiplier Benchmark

P017-W01 tested whether factor-independent public multipliers selected by the
near-square score `ceil(sqrt(kN))^2 - kN` materially reduce Fermat-style search
against direct Fermat on the same deterministic semiprime samples. The benchmark
covers 32, 40, 48, 56, and 64 bit RSA-style semiprimes with two samples per bit
size, public `k <= 4096`, and three named families: `dense_range`, `b_smooth`,
and `square_neighborhood`.

The generated artifact reports 240 multiplier rows and no positive row under
the predeclared gate requiring at least 10x fewer checked offsets than direct
Fermat plus recovery of a nontrivial factor by `gcd(a-b,N)` or `gcd(a+b,N)`.
This supports only a bounded empirical no-improvement barrier for the named
families and harness parameters; it is not an asymptotic theorem or RSA break.
