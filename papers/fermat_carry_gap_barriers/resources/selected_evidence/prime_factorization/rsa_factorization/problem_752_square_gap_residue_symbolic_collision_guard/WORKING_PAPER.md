# Working Paper

## Symbolic Summary-Collision Guard

The W01 artifact supports a finite barrier claim over generated toy RSA-style
semiprime rows. It defines two public summary-token predicates:
`PublicResidueSummaryTokenEq`, matching schema, bit bucket, `N mod 8`, `N mod
3`, and `N mod 5`; and `PublicSquareGapSummaryTokenEq`, matching schema, bit
bucket, `ceil_sqrt(N) mod 4`, and `(ceil_sqrt(N)^2-N) mod 8`.

The 16 generated witness rows under 100000 share those public symbolic tokens
while recording retained CRT disagreement and exact square-gap witness
disagreement. The checked Std-only Lean guard records that summary-token
collision does not supply retained witness equality or P011 factor-certificate
evidence.

This section is bounded evidence only. It does not claim factor recovery, Fermat
acceleration, public RSA breakage, broad residue search, modular-square-root
search, Coppersmith/lattice/GNFS execution, GPU/remote execution, or random RSA
distribution behavior.
