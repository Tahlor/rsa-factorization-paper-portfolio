# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## P058-W01 Finite Catalogue Result

P058-W01 evaluates explicit `s = p+q mod M` side information on the 15 P015
fixture semiprimes and the 11 moduli `3, 5, 7, 11, 13, 16, 17, 64, 105, 256,
1155`. Across 165 rows, the induced congruence
`D = s^2 - 4N mod M` has zero mismatches against the actual
`D = (p-q)^2`.

The same catalogue records the P012-style direct CRT baseline by enumerating
unit roots of `r^2 - s_mod_M*r + N = 0 mod M` and the corresponding p-interval
candidate count. No row beats that baseline by the predeclared metric: zero
rows have a 10x candidate reduction and zero rows have exhaustive exact
transfer factor recovery.

This supports only a finite explicit-leakage barrier claim for the tested
catalogue. It does not support ordinary-RSA leakage, a large-modulus claim, a
Coppersmith handoff, or a practical factorization claim.
