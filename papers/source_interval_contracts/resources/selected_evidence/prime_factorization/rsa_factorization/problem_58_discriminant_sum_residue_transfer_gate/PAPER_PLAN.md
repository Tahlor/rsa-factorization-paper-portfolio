# Paper Plan

## Target Shape

A finite transfer table for p+q residue leaks, showing exactly when they do or do not resolve discriminant ambiguity.

## Core Claim

P058-W01 supports a finite barrier claim: for the 15 P015 fixture semiprimes
and 11 tested moduli, explicit `p+q mod M` side information induces
`D mod M` via `D = s^2 - 4N` with zero congruence mismatches, but no row beats
direct CRT enumeration by the predeclared 10x/exact-recovery metric. Its
factor-recovery value must therefore be measured against direct CRT enumeration
rather than counted as independent public leakage.

## Baseline

Primary baseline: P012 direct CRT enumeration for `sum_mod_m`, where unit
residues `r mod m` satisfy `r^2 - leak*r + N = 0 mod m`.

Discriminant ambiguity baseline: P015/P026 finite `D mod M` candidate counts and
non-singleton residue-candidate witnesses.

## Figure/Table/Theorem Plan

- Table 1: completed in P058-W01 JSON: rows by sample, modulus, supplied `s mod M`, induced `D mod M`,
  direct CRT residue count, discriminant-candidate count, exact factor recovery,
  and speed/reduction ratio.
- Figure or compact table: P058-W01 gives only the equivalence/barrier group;
  zero rows are at least 10x better by the predeclared metric.
- Optional theorem target after W01: a finite equivalence statement for
  `D = s^2 - 4N mod M` and roots of `x^2 - sx + N mod M`.

## Reviewer Risks

- Overclaiming an explicit `p+q mod M` leak as ordinary RSA leakage.
- Counting an induced `D mod M` row as independent of the original sum residue.
- Comparing against a weak baseline rather than P012 direct CRT enumeration.
- Treating capped enumeration or toy bit sizes as large-RSA factorization
  evidence.

## Next Thread To Tug

Closed by manager review on 2026-05-22T07:59:50Z as a direct-enumeration
equivalence/barrier. The completed finite catalogue does not support a
positive-row family, and a theorem follow-up would be packaging rather than a
new active RSA-factorization route.
