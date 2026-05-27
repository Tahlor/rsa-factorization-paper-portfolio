# Working Paper

This draft remains sparse until `CLAIMS.yaml` contains checked evidence.

## Work-In-Progress Theorem Target

P034 already proves that an explicit same-parity factor pair of `T = kN`
determines a Fermat midpoint row and an offset from `ceil_sqrt(T)`. P069 asks
whether the first Fermat success can be stated as the minimum such midpoint
over all same-parity factor pairs of `T`, avoiding P034's explicit
`NoEarlierFermatSquare` premise.

This is not a public multiplier discovery claim. Enumerating all same-parity
factor pairs is hidden-factor-dependent in general; the paper value is a
certificate boundary for supplied multipliers and retained toy fixtures.

## W01 Result

The W01 Lean certificate checks the minimum-midpoint replacement for P034's
explicit no-earlier-square premise. For positive `T`, any Fermat square row
`a*a = T + b*b` induces the same-parity factor pair `(a-b, a+b)` with midpoint
`a`; therefore, if a supplied pair midpoint `A0` is minimum among all
same-parity factor-pair midpoints of `T`, no earlier Fermat square row exists,
and Fermat first succeeds at offset `A0 - s` from a ceil-square-root witness
`s`.

The retained-fixture replay joins all 240 P034/P017 rows. It reports zero
minimum-offset mismatches on 51 square-found rows, verifies 70 `kN == 2 mod 4`
rows have no same-parity factor-pair representation, and derives exact minimum
offsets beyond the P017 cap for all 119 scan-cap-exhausted rows.

These results support a certificate/barrier claim only. The finite replay uses
toy factors and retained small multipliers; it is not evidence for a public
multiplier discovery method or practical RSA factoring speed-up.
