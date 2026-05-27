# P010-W02 Exact Symmetric Leak Semantics Note

## Scope

This note fixes an RSA-style semiprime `N = pq` with odd primes
`1 < p <= q`, and studies only the symmetric side information used by the
P010-W01 benchmark: `s = p + q`, `phi(N)`, and `d = |p - q|`.

The statements below are hand-checkable algebraic semantics for the benchmark
rows. They do not apply to RSA without the named side information, do not
claim practical factorization, and are not a Coppersmith shift-synthesis
result.

## Exact Sum Leak

Proposition 1. For fixed `N`, an exact candidate value `s0` for `p + q`
recovers the factor pair if and only if the following check accepts:

1. Compute `Delta = s0^2 - 4N`.
2. Require `Delta >= 0` and `Delta = r^2` for an integer `r >= 0`.
3. Require `s0 - r` and `s0 + r` to be even.
4. Set `p0 = (s0 - r) / 2` and `q0 = (s0 + r) / 2`.
5. Accept only if `p0 > 1`, `q0 > 1`, and `p0 q0 = N`.

Proof. If `s0 = p + q`, then
`Delta = (p + q)^2 - 4pq = (q - p)^2`, so the square and parity checks hold
and the formulas return `{p, q}`. Conversely, if the check accepts, `p0` and
`q0` are integer factors of the fixed integer `N`, and their sum is `s0`.
Thus an accepted exact sum candidate is factor-equivalent for this fixed `N`.

## Exact Phi Leak

Proposition 2. For fixed `N`, an exact candidate value `f0` for `phi(N)`
recovers the factor pair by first setting

`s0 = N - f0 + 1`

and then applying Proposition 1 to `s0`.

Proof. For `N = pq`, `phi(N) = (p - 1)(q - 1) = N - (p + q) + 1`, so the
true phi value gives the true sum. Conversely, any accepted candidate `f0`
passes only through an accepted sum candidate `s0`, which by Proposition 1
returns integer factors of the fixed `N`. The P010-W01 `phi` rows therefore
test a different leakage encoding of the same fixed-`N` exact-sum recovery
identity, not an independent ordinary-RSA mechanism.

## Exact Absolute-Difference Leak

Proposition 3. For fixed `N`, an exact candidate value `d0` for `|p - q|`
recovers the factor pair if and only if the following check accepts:

1. Compute `T = d0^2 + 4N`.
2. Require `T = s0^2` for an integer `s0 >= 0`.
3. Apply the square-discriminant and parity checks of Proposition 1 to `s0`.

Equivalently, after step 2 one may set
`p0 = (s0 - d0) / 2` and `q0 = (s0 + d0) / 2`, requiring integer positive
factors with product `N`.

Proof. If `d0 = |p - q|`, then
`d0^2 + 4N = (q - p)^2 + 4pq = (p + q)^2`, so the square root is the true sum
and Proposition 1 recovers the factors. Conversely, if the check accepts, it
returns integer factors of the fixed `N`. Thus an accepted exact
absolute-difference candidate is factor-equivalent for this fixed `N`.

## Truncated Candidate Spaces

P010-W01 does not interpret truncated leakage as multiple valid
factorizations of one fixed `N`. Truncation defines a search space of exact
leak candidates, and each candidate is tested by the exact check for its leak
type.

Let `L` be the exact leak value for one of `sum`, `phi`, or `absdiff`, and let
`B = max(1, bit_length(L))`. P010-W01 uses the feasibility window

`0 <= candidate < 2^B`.

### High-Bit Truncation

If the known high prefix has `k` bits, the missing suffix has
`m = B - k` bits. The known prefix is

`a = floor(L / 2^m)`.

The supported candidate interval is

`C_high(a, k, B) = { a 2^m + x : 0 <= x < 2^m }`,

intersected with `0 <= candidate < 2^B`. In P010-W01 this is recorded as
`candidate_lower = a 2^m`, `candidate_space_size = 2^m`, and
`missing_bits = m`. For `k = 0`, the prefix is empty and the interval is the
full W01 feasibility window.

### Low-Bit Truncation

If the known low suffix has `k` bits, the modulus is `M = 2^k` and the
residue is

`b = L mod M`.

The supported candidate congruence class is

`C_low(b, k, B) = { b + tM : t >= 0 and b + tM < 2^B }`.

In P010-W01 this is recorded as `truncation_modulus = M`,
`truncated_value = b`, `candidate_space_size = floor((2^B - 1 - b) / M) + 1`
when `b < 2^B`, and `missing_bits = B - k`. For `k = 0`, this is the full
W01 feasibility window because `M = 1` and `b = 0`.

## P010-W01 Field Mapping

| P010-W01 JSON field | Proof-note role |
| --- | --- |
| `N` | Fixed semiprime modulus for all exact checks. |
| `leak_type` | Selects the exact checker: Proposition 1, 2, or 3. |
| `exact_leak_value` | The true candidate `L` used to validate exact recovery semantics. |
| `exact_leak_factor_equivalent` | Records that the exact candidate is factor-equivalent for fixed `N`. |
| `direct_exact_discriminant_baseline` | One-candidate exact-check baseline for the relevant proposition. |
| `truncation_side` | Selects high-bit interval or low-bit congruence semantics. |
| `known_bits` | The number `k` of known prefix or suffix bits. |
| `total_leak_bits` | The value `B = max(1, bit_length(L))` defining the W01 feasibility window. |
| `missing_bits` | The suffix-width `m = B - k` for high bits, or unknown search dimension for low bits. |
| `truncated_value` | High-bit prefix `a`, or low-bit residue `b`, depending on `truncation_side`. |
| `candidate_lower` | Lower endpoint `a 2^m` for high-bit interval rows. |
| `truncation_modulus` | Modulus `2^k` for low-bit congruence rows; `1` for the `k = 0` full-window case. |
| `candidate_space_size` | Number of exact leak candidates in the interval or congruence class before the enumeration cap. |
| `candidate_space_capped_lower_bound` | Evidence that direct enumeration exceeded the configured cap, not a failed exact-leak theorem. |
| `candidates_tested` | Number of exact candidates actually submitted to the corresponding discriminant check. |
| `recovered`, `recovered_candidate`, `recovery_status` | Direct enumeration outcome inside the truncated candidate space. |
| `collision_witness_status`, `collision_witness_ids` | Distinct-sample side-channel collision metadata, not fixed-`N` ambiguity. |
| `coppersmith_accounting_proxy` | Accounting-only proxy metadata; W01 found no row with `followup_shift_synthesis_justified = true`. |

## Collision Witness Semantics

P010-W01 groups collision witnesses by bit size, leak type, truncation side,
known-bit count, total leak-bit count, and truncated value. A collision means
that distinct generated same-size samples share the same truncated side-channel
description. It does not mean that one fixed `N` has multiple valid
factorizations. For a fixed `N`, each exact candidate accepted by the relevant
discriminant check returns a factor pair for that `N`; truncated leakage only
controls how many exact candidates must be searched before such a check is
applied.

## Consequence for Coppersmith Follow-Up

The P010-W01 JSON records no row with
`followup_shift_synthesis_justified = true`. This note therefore supports the
bounded conclusion that P010 should not claim a Coppersmith result or open
shift synthesis unless a future work order names a specific row family and a
reproducible metric that beats direct exact-leak enumeration. The present
artifact supports closure as a direct-enumeration barrier catalogue, with one
optional sharper theorem target: a machine-checkable formalization of
Propositions 1-3 and the two candidate-space definitions.
