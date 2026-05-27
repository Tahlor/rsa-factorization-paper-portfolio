# Paper Plan

## Target Shape

A methods note for RSA relation-generation claims: finite null-model baselines, exact smoothness tables, and certificate boundaries.

## Core Claim

W01 supports a finite, parameter-bound claim: for named public-N-only candidate
distributions and deterministic 32/40/48/56-bit semiprime samples, P018 defines
a reproducible relation-yield null model with explicit B-smooth residual
counting, dependency bookkeeping, and nontrivial gcd certificate boundaries.
Future RSA square-congruence generators should beat the matching finite
null-model yield before stronger factorization claims are promoted.

## Baseline

Closed P003/P004 relation-yield barriers:

- P003-W02 prime-product multiplier proxy: 9.670 rel/100k at 32 bits, 1.128 at
  40 bits, 0.174 at 48 bits, and 0 at 56 bits.
- P004-W01 residue-guided public multiplier families: no 3x improvement over
  P003-W02 at 40 or 48 bits, zero 56-bit relations, and nontrivial recoveries
  only at 32 bits.

## Figure/Table/Theorem Plan

- Table 1: completed in W01 JSON/RESULT, finite null-model relation yield per
  100k candidates by bit size, distribution, factor-base bound, candidate
  budget, and semiprime sample id.
- Table 2: completed in W01 JSON/RESULT, comparison against P003/P004
  relation-yield baselines using finite gate language future generators must
  satisfy.
- Proof-note skeleton: completed in `NULL_MODEL_PROOF_NOTE.md`; W02 completed
  `FINITE_GATE_SPEC.json` and `finite_gate_checker.py`, packaging the finite
  predicate/dependency/certificate boundary as a reusable gate without widening
  the benchmark.

## Reviewer Risks

- The null model may be too loose to distinguish random public candidates from
  the already-closed P003/P004 proxies.
- Finite smoothness tables must not be overstated as asymptotic smoothness
  theorems.
- Candidate distributions must use only public `N`, fixed seeds, fixed bounds,
  and declared public rules after semiprime sample construction.

## Next Thread To Tug

Use the null model as a promotion gate for future lattice/CVP relation
generators. W02 made the gate mechanically reusable; manager review
2026-05-21T23:27:35Z closed P018 because no distinct public generator is ready
for comparison inside this problem boundary.
