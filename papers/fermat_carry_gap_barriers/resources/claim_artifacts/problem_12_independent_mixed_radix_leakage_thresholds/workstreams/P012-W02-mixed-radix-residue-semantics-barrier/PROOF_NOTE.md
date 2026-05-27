# P012-W02 Proof-Semantics Note

## Scope

This note covers only the explicit mixed-radix sources tested by P012-W01:
`p mod 2^k` together with one odd-modulus source modulo `m` for RSA-style
semiprimes `N = p*q`. It does not claim that ordinary RSA supplies these
sources, and it does not run or prove a Coppersmith/lattice attack.

## Congruence Semantics

Let `r` be a candidate unit residue for `p mod m`. Because `gcd(r,m)=1`,
`q mod m` is determined by `N*r^{-1} mod m`.

For `gap_mod_m`, the supplied leak is `q - p mod m`. The condition is
`N*r^{-1} - r = leak mod m`. Multiplying by `r` gives:

```text
r^2 + leak*r - N = 0 mod m
```

For `sum_mod_m`, the supplied leak is `p + q mod m`. The condition is
`r + N*r^{-1} = leak mod m`. Multiplying by `r` gives:

```text
r^2 - leak*r + N = 0 mod m
```

For `p_mod_m_control`, the odd residue source is direct precision:

```text
r = p mod m
```

## CRT Candidate Classes

Every W01 odd modulus is one of `3, 5, 17, 257, 65537`, so it is coprime to
`2^k`. For each allowed odd residue `r mod m`, the pair

```text
p = low_bit_leak mod 2^k
p = r mod m
```

has a unique CRT class modulo `2^k*m`. W01's direct enumeration is therefore an
enumeration of those finite classes over the balanced interval for `p`, followed
by exact divisibility checks against `N`.

## Reproduction Check

The verifier `mixed_radix_semantics_check.py` recomputes, from the W01 JSON:

- the source leak for each row from the stored `p`, `q`, and `N`;
- the allowed unit residues modulo `m` using the formulas above;
- the CRT classes modulo `2^k*m`;
- the exact number of candidates in the W01 balanced `p` interval.

Command:

```bash
python3 problem_12_independent_mixed_radix_leakage_thresholds/workstreams/P012-W02-mixed-radix-residue-semantics-barrier/mixed_radix_semantics_check.py
python3 -m json.tool problem_12_independent_mixed_radix_leakage_thresholds/workstreams/P012-W02-mixed-radix-residue-semantics-barrier/mixed_radix_semantics_check.json >/dev/null
```

Result:

```text
row_count: 1125
mismatch_count: 0
source_type_coverage: gap_mod_m=375, p_mod_m_control=375, sum_mod_m=375
odd_moduli_coverage: 3, 5, 17, 257, 65537
bit_size_coverage: 32, 48, 64, 80, 96
```

## Barrier Claim and Limits

The strongest supported claim is bounded to the W01 grid and semantics: for all
1,125 W01 rows, the tested explicit mixed-radix leaks reduce to finite CRT
candidate classes for `p`, and the W01 candidate-space counts are reproduced
exactly by the congruence formulas above. Together with W01's zero rows passing
the predeclared at-least-10x Coppersmith follow-up gate, this supports closing
P012 as a checked mixed-radix leakage barrier/catalogue.

This is not an asymptotic impossibility theorem, not a practical RSA break, not
a completed Coppersmith result, and not evidence that ordinary RSA exposes
`gap_mod_m` or `sum_mod_m` leaks.
