# Working Paper

This draft contains only claims tied to `CLAIMS.yaml`; broader statements remain
conjectural/work-in-progress until separately checked.

## Finite Dual-Source Consistency Gate

P088-W01 adds a finite source-boundary gate for named toy RSA-style semiprime
rows. The checked artifact separates supplied dual-source certificate rows from
bare-lambda ambiguity by requiring explicit `phi`, explicit `lambda`, an
explicit cofactor, `phi = lambda * cofactor`, exact-D square/parity/half-factor
checks, and recovered factors whose product is `N`.

The replay report covers six selected rows from the P030/P074/P045 artifacts:
two accepted supplied dual-source rows and four rejected controls. The accepted
rows include `p030_valid_lambda_cofactor_65` and
`p074_p030_replay_valid_lambda_cofactor_65`. The rejected controls exercise
missing cofactor, phi/lambda/cofactor mismatch, non-square discriminant, and
factor side-condition mismatch reason codes. Baseline accepted/rejected outcome
mismatches are zero.

This is a finite appendix-style result only. It does not claim recovery from
public `N`, bare `lambda(N)`, inferred leaks, private keys, large moduli,
Coppersmith/lattice methods, GNFS, or practical RSA breakage.
