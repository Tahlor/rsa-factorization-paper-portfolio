# P014-W02 Result: Optimized CFRAC Benchmark

## Summary

`optimized_cfrac_benchmark.py` implements a deterministic pure-Python
CFRAC-style relation-yield benchmark with incremental dependency
accumulators. The default run used seed `20260521`, two balanced semiprime
samples at each of 32, 40, 48, and 56 bits, public factor-base bound `97`,
and `100000` continued-fraction convergents per sample.

The predeclared adjacent-bit 3x continuation gate is met in the generated
artifact: P014-W02 exceeds 3x the stricter local P003-W02/P004-W01 relation
yield baseline at adjacent pairs `32-40`, `40-48`, and `48-56`. Gcd-verified
nontrivial factor recoveries are recorded only for the 32-bit rows, so factor
recovery claims are limited to those recorded toy instances.

## Commands

```bash
python3 problem_14_continued_fraction_square_relation_barrier/workstreams/P014-W02-optimized-cfrac-benchmark/optimized_cfrac_benchmark.py --self-test
python3 problem_14_continued_fraction_square_relation_barrier/workstreams/P014-W02-optimized-cfrac-benchmark/optimized_cfrac_benchmark.py --samples-per-bits 2 --convergent-cap 100000
python3 -m json.tool problem_14_continued_fraction_square_relation_barrier/workstreams/P014-W02-optimized-cfrac-benchmark/optimized_cfrac_results.json >/dev/null
python3 -m json.tool problem_14_continued_fraction_square_relation_barrier/artifacts/manifest.json >/dev/null
```

## Method

- Samples are deterministic balanced RSA-style semiprimes generated from seed
  `20260521`.
- After sample construction, the benchmark uses public `N` only for
  convergent enumeration, factor-base selection, dependency construction, caps,
  and stop decisions.
- Private `p,q` are used only to construct the samples and to verify that any
  recovered nontrivial gcd factor is a true factor of `N`.
- A relation is counted only when the signed residual `a*a - N*b*b` is fully
  smooth over the predeclared public factor base, including sign parity.
- GF(2) dependency reduction stores an exact accumulator per basis
  combination: `x mod N`, `b_product mod N`, signed residual exponents,
  dependency size, and first/last convergent index. New dependencies are
  verified from this accumulator rather than by replaying all prior relations.

## Aggregate Evidence

| Bits | Samples | Convergents | Relations | rel/100k | 3x target | Gate | Dependencies | GCD recoveries | Runtime s |
| ---: | ---: | ---: | ---: | ---: | ---: | :---: | ---: | ---: | ---: |
| 32 | 2 | 200000 | 32651 | 16325.500 | 29.010 | yes | 32629 | 4 | 1.265 |
| 40 | 2 | 200000 | 5512 | 2756.000 | 3.384 | yes | 5491 | 0 | 0.635 |
| 48 | 2 | 200000 | 1113 | 556.500 | 0.522 | yes | 1090 | 0 | 0.516 |
| 56 | 2 | 200000 | 469 | 234.500 | 0.000 | yes | 446 | 0 | 0.503 |

The compact JSON result is
`workstreams/P014-W02-optimized-cfrac-benchmark/optimized_cfrac_results.json`.

## Claim Boundary

This artifact supports a CPU-local relation-yield comparison for the exact
deterministic 32-56 bit benchmark grid above. It does not support a practical
RSA break, an asymptotic improvement claim, GNFS success, hidden
factor-derived parameter selection, or factor recovery beyond the recorded
gcd-verified toy rows.

## Paper Impact

The work strengthens the paper line from "W01 timed out" to a checked
positive continuation signal for a simple CFRAC null model on the local toy
grid. It reduces reviewer risk around the W01 implementation bottleneck by
using bounded incremental dependency verification.

## Recommendation

Queue one narrow proof-carrying certificate follow-up before promoting any
stronger claim: independently certify the continued-fraction recurrence,
smooth residual vectors, dependency accumulators, and gcd computations for the
recorded W02 JSON rows. Do not widen into larger semiprime sweeps until the
certificate path validates the present artifact.
