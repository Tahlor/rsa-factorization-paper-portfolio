# Working Paper

## Close-Prime Square-Method Fermat Gate

The W01 artifact tests the close-prime square-method recurrence
`D_k = (ceil_sqrt(N) + k)^2 - N` and a public predictive `x`-scan against exact
Fermat first-success offsets on five deterministic close-prime prime semiprime
toy families. The checked rows cover constant half-gap, logarithmic half-gap,
power-of-two half-gap, square-root-scale toy half-gap, and fixed-bit-window
half-gap families.

For every row, the certificate `A * A == N + h * h` holds with
`A = (p + q) // 2` and `h = (q - p) // 2`. The recurrence first succeeds
exactly at `k = A - ceil_sqrt(N)`, matching inclusive Fermat replay. The public
predictive `x`-scan does not seed from known factors or the true half-gap and
does not produce a strict candidate-count reduction over inclusive Fermat
replay on any W01 row.

This is a bounded negative result for the tested toy-family gate only. It does
not support a practical RSA break, RSA challenge factorization, average-case RSA
claim, prime-distribution theorem, hidden leakage claim, GNFS tuning,
Coppersmith/lattice speed-up, GPU claim, or remote-compute claim.

Manager closure on 2026-05-22T07:38:34Z treats this as a complete bounded
negative note, not as a prompt for broader close-prime benchmarking.
