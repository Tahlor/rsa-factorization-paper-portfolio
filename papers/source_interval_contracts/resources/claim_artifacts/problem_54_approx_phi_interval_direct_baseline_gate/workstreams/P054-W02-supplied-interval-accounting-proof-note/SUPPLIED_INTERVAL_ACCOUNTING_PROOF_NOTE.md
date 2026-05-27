# P054-W02 Supplied-Interval Accounting Proof Note

## Scope

This note covers the W01 row format for RSA-style semiprime rows with
explicitly supplied closed intervals for `phi(N)`. It is an exact-integer
accounting note for supplied side information only. It does not claim that
ordinary public RSA moduli leak `phi(N)`, approximate `phi(N)`, `p+q`, or
factors, and it does not claim a practical RSA break, private-key recovery,
Coppersmith/lattice improvement, side-channel acquisition, GNFS progress, GPU
result, or remote-compute result.

The checked artifact is:

```bash
python3 problem_54_approx_phi_interval_direct_baseline_gate/workstreams/P054-W02-supplied-interval-accounting-proof-note/supplied_interval_accounting_checker.py --audit-w01
```

## Interval Map

Let `N` be a positive integer and let a supplied closed integer interval for
`phi(N)` be

```text
[phi_min, phi_max], with 0 <= phi_min <= phi_max.
```

For any factorization `N = p q` with positive integers `p <= q`,

```text
phi = (p - 1)(q - 1) = N - (p + q) + 1.
```

Writing `s = p + q`, this gives the exact identity

```text
s = N - phi + 1.
```

Therefore the supplied `phi` interval induces the closed `s` interval

```text
s in [N - phi_max + 1, N - phi_min + 1].
```

The W01 generated rows store this interval as `s_interval`, and W02 audits that
the stored interval is exactly this image of the stored `phi_interval`.

## Discriminant Candidates

For an integer `s` in the induced closed interval, define

```text
D = s^2 - 4N.
```

The quadratic `x^2 - s x + N` has integer roots exactly when:

- `D >= 0`;
- `D` is a square, say `D = g^2`;
- `s - g` and `s + g` are both even.

Under these conditions the candidate roots are

```text
p = (s - g) / 2,
q = (s + g) / 2.
```

The W02 accepted discriminant candidate additionally requires `p > 0`,
`q > 0`, and `p q = N`. With that divisibility/product check, the candidate is
a factorization of `N`. Since `s` was drawn from the induced interval, its
computed totient is

```text
N - s + 1,
```

which lies in the supplied `phi` interval by construction.

## Direct `p` Enumeration Equivalence

W01's direct baseline computes a finite integer interval for possible smaller
factors `p <= floor(sqrt(N))` whose value of

```text
p + N/p
```

can fall in the same induced `s` interval. The W02 audit checks only rows where
this direct interval is fully enumerated and not capped.

For a divisibility-checked direct candidate `p`:

1. `p` divides `N`, so `q = N/p` is an integer.
2. The direct candidate is accepted only when
   `(p - 1)(q - 1)` lies in the supplied `phi` interval.
3. Therefore `s = p + q = N - phi + 1` lies in the induced `s` interval.
4. Then `D = s^2 - 4N = (q - p)^2`, so `D` is a square and has the required
   parity with `s`.
5. The discriminant formula recovers the same unordered factor pair.

Conversely, every accepted discriminant-square candidate in this note is
required to pass `p q = N` and therefore corresponds to a divisibility-checked
direct factorization whose computed `phi` lies in the supplied interval.

Thus, under the W01 row hypotheses and the non-capped direct enumeration
condition, the accepted discriminant-square candidates and accepted direct
`p` candidates are the same unordered factor pairs. The statement is an
accounting equivalence for accepted candidates, not a claim about how the
supplied `phi` interval is obtained.

## W01 Audit

The checker re-audits the W01 JSON rows against the hypotheses above.

| Row class | Rows | Violating rows | Result |
| --- | ---: | ---: | --- |
| Generated approximate-`phi` rows | 135 | 0 | Holds |
| P030 exact supplied-`phi` controls | 4 | 0 | Holds as controls |

No generated row violates the interval map, discriminant candidate conditions,
direct enumeration completeness, or accepted-pair equivalence. No P030 exact
control is used as approximate-interval speed-up evidence.

The four W01 generated rows that clear the finite 10x count gate remain:

| Row id | Direct `p` candidate space | Discriminant candidates | Ratio |
| --- | ---: | ---: | ---: |
| `bits_96_radius_16/sample_1/radius_16` | 331 | 33 | 10.030303030303031 |
| `bits_96_radius_32/sample_1/radius_32` | 661 | 65 | 10.169230769230769 |
| `bits_96_radius_64/sample_1/radius_64` | 1323 | 129 | 10.255813953488373 |
| `bits_96_radius_128/sample_1/radius_128` | 2645 | 257 | 10.29182879377432 |

These are finite candidate-space accounting rows. They are not practical RSA
attack claims, solver claims, public leakage claims, or Coppersmith/lattice
claims.

## Claim Boundary

The supported W02 claim is limited to this exact integer statement:

For the W01 row format, a supplied closed `phi(N)` interval maps to the closed
`s=N-phi+1` interval above; accepted discriminant-square candidates and
fully enumerated, divisibility-checked direct `p` candidates agree as unordered
factor pairs; the W01 JSON contains 135 generated approximate-`phi` rows and
four exact P030 controls with zero violations of this accounting check.
