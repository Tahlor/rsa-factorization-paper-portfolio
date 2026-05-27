# Working Paper

## Manager Scope Note, 2026-05-22

P076 is a source-discipline note for product-residue arguments over RSA-style
semiprimes. The unit case belongs to P022/P070: when `gcd(N, M) = 1`, public
product compatibility is an inverse-graph ambiguity over unit residues and does
not isolate `p mod M` or `q mod M`.

The open P076 question is narrower: rows with `gcd(N, M) > 1` should be routed
to a direct gcd/divisibility baseline. Such rows may reveal a divisor of `N`,
but that is not evidence that public product residues leak factor residues in
the unit setting. W01 should supply the first checked CPU/Lean artifact before
any claim is promoted.

## W01 Evidence Note, 2026-05-22

W01 supplied a deterministic CPU replay and a standalone Lean file. The replay
generated 26 toy RSA-style semiprime sample/modulus rows from explicit small
odd primes: 10 unit rows with `gcd(N, M) = 1` and 16 nonunit rows with
`gcd(N, M) > 1`. It reported zero classification mismatches. Unit rows checked
ordered compatible unit-pair count against `phi(M)` and verified true factor
residue compatibility; nonunit rows checked `d = gcd(N, M)`, `1 < d`, `d | N`,
and `d | M`.

The Lean file proves the gcd boundary only: if `1 < Nat.gcd N M`, there is a
common divisor greater than 1 of `N` and `M`; if additionally
`Nat.gcd N M < N`, that divisor is nontrivial for `N`. This supports the paper
boundary that nonunit product-residue rows are direct gcd/divisibility cases,
not public-product-only residue leakage.

## Manager Closure Note, 2026-05-22T11:01:30Z

The manager replayed W01 and closed P076. The contribution is complete as a
precondition gate: product-residue claims should state the `gcd(N, M) = 1`
unit condition explicitly, and rows with `gcd(N, M) > 1` should be routed to
the direct gcd/divisibility baseline. No additional P076 work order is opened
because any successor would either restate the same gate or widen beyond the
RSA-factorization-specific claim boundary.
