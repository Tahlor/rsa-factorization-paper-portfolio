# P018-W01 Null-Model Proof Note

## Finite Sample Space

This workstream defines a finite CPU-local null model for public-N-only
square-congruence relation yield. The default benchmark constructs two
deterministic balanced RSA-style semiprime samples at each bit size
`32, 40, 48, 56` using fixed seed `1801`. The private factors are used only to
construct the samples and to audit any reported nontrivial gcd certificate.
The emitted benchmark rows expose only `N`, bit size, sample id, public
parameters, relation counts, dependency counts, and verified certificate counts.

For each sample `N`, the finite candidate space is the first `20,000`
candidates emitted by each named distribution below. The factor-base bound is
fixed at `B = 257`, and the factor base is the ordered list of primes `<= B`.

## Public Candidate Distributions

After sample construction, each candidate distribution depends only on `N`, a
fixed public seed, the row index, and fixed public rules:

- `uniform_residue_blake2b`: candidate `x_i` is the BLAKE2b-derived integer
  from `(seed, N, i)` reduced modulo `N`.
- `fermat_midpoint_offsets`: candidate `x_i` is `ceil(sqrt(N)) + t_i` modulo
  `N`, where `t_i` is the deterministic alternating sequence
  `0, -1, 1, -2, 2, ...`.
- `public_lcg_residue`: candidates are produced by a fixed public linear
  congruential recurrence modulo `N`, with public constants and seed material
  derived from `(seed, N)`.

No distribution uses `p`, `q`, `p + q`, `q - p`, divisibility by the factors, or
any factor-derived score.

## Smooth-Residual Predicate

For candidate `x`, the benchmark computes
`r = least_absolute_residue(x^2 mod N)`. A row is counted as a relation exactly
when `r != 0` and `abs(r)` factors completely over the fixed public factor
base. Negative residuals include a sign bit in the parity vector. Residual `1`
is allowed as a smooth residual with the all-zero factor exponent vector.

The finite predicate is therefore:

`Relation_B(N, x) := r != 0 and abs(r) is B-smooth`, where
`r = least_absolute_residue(x^2 mod N)` and `B = 257` by default.

## Dependency Bookkeeping

For each smooth residual, the script stores the exponent parity vector over
`{-1} union factor_base`. It maintains an incremental GF(2) row-reduction basis.
When a newly inserted relation reduces to zero against the existing basis, the
corresponding subset is recorded as one dependency.

Lean-style theorem target, not checked in W01:

`dependency_even_exponents`: if the XOR of the stored parity vectors in a
finite subset is zero, then the product of the signed residuals in that subset
is a square integer modulo `N`.

## GCD Certificate Boundary

For every dependency, the script computes:

- `X = product(x_i) mod N` over the dependency subset.
- `Y = product(p_j^(e_j / 2)) mod N` from the even exponent sums.

A nontrivial gcd certificate is recorded only when:

- `X^2 == Y^2 (mod N)`,
- `1 < gcd(X - Y, N) < N` or `1 < gcd(X + Y, N) < N`,
- `factor * cofactor == N`, and
- the private-factor audit confirms the factor is one of the generated sample
  factors.

This boundary verifies only finite square-congruence certificates for the named
samples and parameters. It does not assert an asymptotic smoothness theorem,
GNFS relevance, hidden-leakage attack, or practical RSA break.

## Future-Generator Gate

A future public relation generator should be compared under identical finite
conditions: same bit size, same semiprime sample rule or declared sample set,
same factor-base bound, same candidate budget, and public candidate selection.
Before promoting a stronger relation-generation claim, require at least `3x`
the matching null-model relation yield and at least one independently verified
nontrivial gcd certificate under the same square-congruence checks.
