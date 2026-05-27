# P066-W02 Finite CRT Source-Composition Proof Note

## Scope

This note records a hand-checkable finite-set lemma for the P066 source
composition artifact. It is about ordered unit-pair enumeration modulo finite
coprime moduli after applying explicit predicates. It is not a factorization
method and does not infer factor residues from a public semiprime alone.

The W01 predicate families instantiated by the verifier are:

- product-only compatibility: `(u * v) mod m = N mod m`;
- supplied `sum_mod_m`: `(u + v) mod m = s`;
- supplied signed `gap_mod_m`: `(v - u) mod m = g`;
- supplied `p_mod_m`: `u mod m = a`.

Here `s`, `g`, and `a` are supplied source values in the W01 rows.

## Theorem

Let `m_1, ..., m_k` be pairwise coprime positive integers and let
`M = product_i m_i`. Let

`E_m(N) = {(u, v) in U_m x U_m : u * v = N mod m}`,

where `U_m` is the finite unit group modulo `m`. For each component choose an
explicit predicate `P_i` on ordered pairs modulo `m_i`, and define

`C_i = {(u_i, v_i) in E_{m_i}(N) : P_i(u_i, v_i)}`.

Let `P_i^M(u, v)` mean `P_i(u mod m_i, v mod m_i)`. Then the CRT image of the
component product `C_1 x ... x C_k` is exactly

`C_M = {(u, v) in E_M(N) : P_i^M(u, v) for every i}`.

Equivalently, composing component-level source-filtered ordered unit-pair
candidates by CRT gives the same finite set as direct enumeration modulo `M`
with the same lifted predicates.

## Proof

The Chinese remainder theorem gives a bijection

`U_M -> U_{m_1} x ... x U_{m_k}`.

Applying it independently to both coordinates gives a bijection

`U_M x U_M -> product_i (U_{m_i} x U_{m_i})`.

For any ordered unit pair `(u, v)` modulo `M`,

`u * v = N mod M`

holds if and only if

`(u mod m_i) * (v mod m_i) = N mod m_i`

for every component `i`, because congruence modulo the product of pairwise
coprime moduli is equivalent to congruence modulo each component. Therefore
the coordinatewise CRT bijection restricts to a bijection between `E_M(N)` and
`product_i E_{m_i}(N)`.

The predicates are explicit component predicates. By definition,
`P_i^M(u, v)` holds exactly when `P_i` holds on the `i`th CRT component pair.
Intersecting both sides of the restricted CRT bijection with these predicate
conditions preserves equality of the selected finite sets. This proves
`CRT(C_1 x ... x C_k) = C_M`.

## Count Corollary

Since the theorem is an equality of finite sets through a bijection,

`|C_M| = product_i |C_i|`.

The verifier checks the W01 rows in the form used by the benchmark:
`source_filtered_direct_count` is `|C_M|`, `crt_composed_count` is the size of
the CRT-composed component product, and the symmetric difference between the
two sets has size zero.

For product-only rows, every `P_i` is true. If `gcd(N, M) = 1`, then

`E_M(N) = {(u, N * u^{-1}) : u in U_M}`,

so `|E_M(N)| = phi(M)`. This is the P022 product-compatibility baseline used
by W01. Any smaller count in W01 is attributed only to supplied component
predicates such as `sum_mod_m`, signed `gap_mod_m`, or `p_mod_m`.

## W01 Audit Result

The verifier
`verify_w01_finite_crt_source_composition.py` reads the W01 report and
recomputes component candidate sets, direct product-modulus candidate sets,
CRT-composed sets, true-pair inclusion, product-modulus consistency, pairwise
coprimality, and source-label requirements for singleton/high-shrinkage rows.

The checked output reports:

- rows: `180`;
- configurations: `4`;
- three-component configurations: `2`;
- family coverage: product-only, one-source, two-source, and three-source;
- CRT/direct mismatch count: `0`;
- product-only `phi(M)` mismatch count: `0`;
- singleton/high-shrinkage explicit-source label violations: `0`.

This supports only the finite source-composition statement above for the W01
grid of deterministic RSA-style semiprime samples and component moduli.
