# P096-W02 Source-Set Proof Note

## Scope

This note packages the W01 mixed supplied p-bit and supplied phi-interval
catalogue as a source-accounting statement. It uses only explicitly supplied
source predicates and finite enumeration. It does not claim ordinary public-N
leakage, inferred side-channel leakage, private-key recovery,
Coppersmith/lattice speed-up, GNFS relevance, large-N factoring, or a practical
RSA break.

Primary evidence:

- `workstreams/P096-W01-mixed-bit-phi-direct-intersection-catalogue/RESULT.md`
- `workstreams/P096-W01-mixed-bit-phi-direct-intersection-catalogue/mixed_bit_phi_catalogue_report.json`

## Definitions

Fix an RSA-style semiprime row with public integer `N` and explicitly supplied
source labels.

Let `P_bits(N, x, label)` be the supplied p-bit predicate named by the row's
`p_bit_source_label`. In W01 the predicate families are `high_p`, `low_p`, and
`same_prime_high_low_p`, and the finite search domain is the set of odd
`p_bits`-bit integers.

The bit-source candidate set is

```text
B = { x : x is an odd p_bits-bit integer and P_bits(N, x, label) holds }.
```

Let `[a,b]` be the explicitly supplied closed phi(N) interval named by the
row's `phi_interval_source_label`. The phi-source candidate set is obtained by
scanning every integer `phi0` in `[a,b]`, setting

```text
s = N - phi0 + 1
D = s^2 - 4N,
```

requiring `D >= 0`, `D` a perfect square, `(s - sqrt(D))` even, and then setting

```text
p0 = (s - sqrt(D)) / 2
q0 = (s + sqrt(D)) / 2.
```

Only candidates with `p0 > 1` and `p0*q0 = N` are accepted. Thus

```text
F = { p0 : p0 is produced by the supplied phi-interval scan and p0*q0 = N }.
```

The mixed gate accepts exactly the candidates that satisfy both supplied-source
tests:

```text
M = { x : x in B and x in F }.
```

## Source-Set Equality

Claim: `M = B ∩ F`.

First inclusion: if `x in M`, then by the definition of the mixed gate, `x`
satisfies the supplied p-bit predicate over the finite odd p-bit domain and is
also accepted by the supplied phi-interval discriminant/direct-divisibility
scan. Therefore `x in B` and `x in F`, so `x in B ∩ F`.

Second inclusion: if `x in B ∩ F`, then `x` satisfies the supplied p-bit
predicate and is accepted by the supplied phi-interval scan. These are exactly
the simultaneous tests used by the mixed gate, so `x in M`.

The two inclusions give `M = B ∩ F`. The statement is definitional: it records
that the mixed gate is direct intersection of two explicitly supplied source
sets, not an additional mechanism.

## Singleton Divisibility Certificate

A factor-recovery row may be accepted only when there is an explicit singleton
divisibility certificate:

```text
M = {p0},  1 < p0 < N,  and  N mod p0 = 0.
```

Equivalently, the accepted singleton candidate is a nontrivial divisor of `N`;
then `q0 = N / p0` gives the paired factor. Candidate-count reduction without
this singleton divisibility certificate is not a factor-recovery claim.

## W01 Terminology Cross-Check

W01 uses the same terminology:

- `bit_only_candidates` is `B`.
- `phi_only_candidates` is `F`.
- `mixed_direct_intersection_candidates` is `M`.
- `accepted_singleton_divisibility_certificate` records the singleton
  divisibility certificate condition.

The W01 validator checks every row with
`mixed_direct_intersection_candidates == sorted(set(bit_only_candidates).intersection(phi_only_candidates))`.

W01 aggregate counts used here:

- row count: 90
- predicate family counts: `high_p` 30, `low_p` 30,
  `same_prime_high_low_p` 30
- phi radius counts: radius `0` 30, radius `1` 30, radius `4` 30
- true-factor containment failures: 0
- bit-only singleton count: 0
- phi-only singleton count: 90
- mixed singleton count: 90
- rows where mixed width is less than both single-source widths: 0
- rows claiming improvement beyond direct intersection: 0
- accepted singleton divisibility certificate count: 90
- overclaim without singleton certificate count: 0
- reason code counts: `mixed_direct_intersection_only` 90,
  `accepted_singleton_divisibility_certificate` 90

## Claim Boundary

This note supports only the source-set equality `M = B ∩ F` for explicitly
supplied p-bit predicates and explicitly supplied closed phi(N) intervals, plus
the W01 finite generated-row evidence that its 90 toy rows obeyed that
terminology. It does not support ordinary public-N leakage, inferred
side-channel leakage, private-key recovery, Coppersmith/lattice speed-up, GNFS
relevance, large-N factoring, or practical RSA-break claims.
