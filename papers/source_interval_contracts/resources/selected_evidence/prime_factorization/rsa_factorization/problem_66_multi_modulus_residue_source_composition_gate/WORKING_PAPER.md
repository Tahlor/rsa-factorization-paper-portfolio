# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Working Scope

P066 studies only explicitly supplied residue sources across coprime component
moduli for RSA-style semiprime samples. The intended finite artifact should
separate three layers:

1. Public product compatibility modulo the product modulus, using the P022
   inverse-graph baseline.
2. Direct enumeration after applying supplied residue-source predicates.
3. CRT recomposition of component-level candidate sets, checked against direct
   enumeration modulo the product modulus.

No current P066 evidence supports a factoring algorithm or ordinary public-N
leakage claim.

## W01 Evidence

`P066-W01-multi-modulus-residue-source-composition-gate` adds a finite
CPU-local source-composition table. It covers `180` rows over `6` deterministic
balanced RSA-style semiprime samples, including component configurations
`(7, 9)`, `(5, 11)`, `(7, 11, 13)`, and `(5, 9, 13)`.

On this checked grid, product-only direct counts matched the P022 `phi(M)`
baseline and CRT-composed source-filtered candidate counts matched direct
product-modulus enumeration with zero recomposition mismatches. Singleton and
high-shrinkage rows in the report are labelled by explicitly supplied
`sum_mod_m`, signed `gap_mod_m`, or `p_mod_m` predicates.

This is a finite checked source-accounting result only. It does not claim an
RSA break, ordinary public-N leakage, Coppersmith/lattice success,
root-recovery, GNFS improvement, remote compute result, or benchmark result.

## W02 Proof-Semantics Evidence

`P066-W02-finite-crt-source-composition-proof-note` adds a hand-checkable
finite-set CRT composition lemma for ordered unit-pair candidate sets under
explicit component predicates. For pairwise-coprime component moduli `m_i` and
`M = product(m_i)`, CRT gives a bijection between component ordered unit-pair
candidates and product-modulus ordered unit-pair candidates. Intersecting with
explicit component predicates commutes with that bijection, so the
CRT-composed filtered set equals direct enumeration modulo `M` under the same
lifted predicates.

The W02 verifier audits the W01 JSON rows against this statement. It reports
`180` rows, `4` configurations, `2` three-component configurations, zero
CRT/direct mismatches, zero product-only `phi(M)` mismatches, zero true-pair
exclusion rows, and zero singleton/high-shrinkage source-label violations.
The checked predicate families are product-only compatibility, supplied
`sum_mod_m`, supplied signed `gap_mod_m`, and supplied `p_mod_m`.

The paper claim remains a finite source-accounting barrier: accumulated
explicit residue predicates across coprime component moduli are direct CRT
enumeration constraints, and public product compatibility alone remains the
`phi(M)` inverse-graph baseline when `gcd(N, M) = 1`.

## Manager Closure

Manager review 2026-05-22T09:21:16Z closed P066 as a bounded barrier result.
The supported paper unit is the W01/W02 finite source-accounting statement, not
a new factorization mechanism. No additional solver work order is open.
