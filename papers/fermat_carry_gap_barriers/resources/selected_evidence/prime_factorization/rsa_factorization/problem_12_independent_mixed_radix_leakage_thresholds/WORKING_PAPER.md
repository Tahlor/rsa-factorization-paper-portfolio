# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Current Scope

P012 studies explicit independent mixed-radix leakage for RSA-style semiprimes:
low bits of `p` combined with an independently supplied odd-modulus residue such
as `q-p mod m` or `p+q mod m`. The first artifact must decide whether this gives
a non-factor-equivalent threshold or only direct enumeration/search-cost
behavior.

## P012-W01 Evidence Note

The first deterministic catalogue generated 1,125 rows over 32, 48, 64, 80, and
96-bit balanced semiprimes, with three samples per bit size. It included
`gap_mod_m`, `sum_mod_m`, and factor-equivalent `p_mod_m_control` rows for odd
moduli `3, 5, 17, 257, 65537`.

Within this tested grid, no row family had an accounting-only Coppersmith proxy
with a reproducible at-least-10x advantage over exact direct enumeration. This
supports a bounded barrier/writeup direction, not a Coppersmith attack or an
ordinary-RSA leakage claim.

## P012-W02 Checked Semantics Note

P012-W02 formalized the W01 residue sources as direct candidate-class
restrictions on `p`. For unit residues `r mod m`, the `gap_mod_m` leak gives
`r^2 + leak*r - N = 0 mod m`, and the `sum_mod_m` leak gives `r^2 - leak*r + N
= 0 mod m`. The `p_mod_m_control` source is direct precision in `p mod m`.

Because every W01 odd modulus is coprime to `2^k`, each allowed odd residue
combines with `p mod 2^k` by CRT into a candidate class modulo `2^k*m`. The W02
verifier recomputed source leaks, allowed odd residues, CRT classes, and
balanced-interval candidate counts for all 1,125 W01 rows with zero mismatches.

Together with W01's zero rows passing the predeclared at-least-10x Coppersmith
follow-up gate, this supports a bounded mixed-radix leakage barrier/catalogue.
It does not prove an asymptotic barrier, identify an ordinary-RSA leakage
source, or demonstrate a Coppersmith/lattice factoring mechanism.

## Closure Note

Manager review 2026-05-21T19:34:13Z closed P012 with W01/W02 as the durable
result. The strongest supported statement is bounded to the tested grid and
explicit leakage semantics: the supplied odd-modulus leaks and `p mod 2^k`
define CRT candidate classes for `p`, and the recorded accounting proxy gives
no evidence-backed Coppersmith successor.
