# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Evidence Note: P050-W01

The first catalogue studies explicitly supplied approximate `phi(N)` intervals
on generated balanced semiprime samples. For each supplied interval
`[phi_hat - E, phi_hat + E]`, it computes the induced closed interval
`[N - (phi_hat + E) + 1, N - (phi_hat - E) + 1]` for `s=p+q`, checks every
integer `s` candidate by the exact discriminant-square recovery conditions, and
compares the candidate count with exact direct `p` enumeration for the same
record.

The W01 JSON records 120 generated rows and 4 P030 sanity rows. The generated
interval-arithmetic mismatch count is 0, no direct enumeration cap was exceeded,
and 22 generated rows clear the predeclared metric
`direct_p_candidate_count >= 10 * s_candidate_count`. This supports only a
finite side-information boundary: the supplied interval can yield a smaller
`s` certificate than direct `p` enumeration on named generated rows. It does not
claim ordinary public-modulus leakage or a practical RSA attack.

## Manager Note: W02 Boundary Target

The next paper-relevant unit is not another benchmark sweep. It is a compact
certificate note that states the exact interval implication
`phi(N) in [L, U] => p+q in [N-U+1, N-L+1]`, the square-discriminant recovery
condition, and the direct `p`-enumeration comparison used by W01. Any
proposition should be finite and evidence-tied to the W01 JSON rows unless a
worker supplies a separate proof artifact.

## Certificate Boundary: P050-W02

W02 supplies that separate paper-facing proof artifact. For a supplied interval
`[L, U]` containing `phi(N)` and `N = pq`, it uses
`phi(N) = N - (p + q) + 1` to derive the closed candidate interval
`[N - U + 1, N - L + 1]` for `s = p + q`. Each candidate `s` is checked by the
exact discriminant-square certificate: `D = s^2 - 4N` must be nonnegative, a
perfect square, parity-compatible with `s`, and the recovered factors must
multiply back to `N`.

The direct baseline is the W01 integer count of
`2 <= p <= floor(sqrt(N))` satisfying
`s_low * p <= p * p + N <= s_high * p`. Against that same-row baseline, W02
extracts exactly the 22 W01 generated rows where
`direct_p_candidate_count >= 10 * s_candidate_count`. This is a finite
supplied-side-information proposition only; it does not assert a source for the
interval or a practical RSA attack.

Manager closure 2026-05-22T07:20:59Z: W01 and W02 are sufficient for the P050
paper boundary. No additional P050 solver order is open.
