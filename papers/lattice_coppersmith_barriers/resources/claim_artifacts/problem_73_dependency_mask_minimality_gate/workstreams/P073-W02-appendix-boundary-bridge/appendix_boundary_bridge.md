# Appendix Boundary Bridge: Supplied-Mask Minimality

This note packages the W01 supplied-mask validity/minimality gate as a bounded
appendix bridge. The gate is a side condition for supplied finite masks. It
does not replace the supplied aggregate square-congruence certificate shape
checked by P061 or the gcd endpoint shape checked by P011.

## Fixture Table

| fixture | supplied mask | validity | minimality | square-congruence branch | gcd branch | claim boundary |
| --- | --- | --- | --- | --- | --- | --- |
| P036/P014 `32-0` | `[6, 8]` | pass | pass | supplied aggregate square congruence passes in W01 | nontrivial minus branch; `2386591561 = 47609 * 50129` | finite supplied P036/P014 row only; no relation-generation or dependency-discovery claim |
| P036/P018 `32:0:uniform_residue_blake2b` | `[0, 14, 23, 32]` | pass | pass | supplied aggregate square congruence passes in W01 | gcd-trivial branch; minus gcd is `3297186733`, plus gcd is `1` | finite supplied P036/P018 row only; no factor claim is promoted |
| P073 toy `toy-valid-nonminimal` | `[0, 1, 2, 3]` | pass | reject | not applicable to P061 aggregate endpoint | not applicable to P011 gcd endpoint | explicit toy side-condition fixture only; rejection is because proper submask `[0, 1]` is already zero-parity |

The table is derived from
`workstreams/P073-W01-supplied-mask-minimality-gate/supplied_mask_minimality_report.json`,
whose summary records zero expected-vs-observed mismatches for the three rows
above.

## Boundary Statement

The P073 minimality gate is a supplied finite-mask side condition. It checks
whether a named mask over named finite parity vectors is valid and, when
requested, prefix-minimal against supplied earlier-prefix and proper-submask
candidates.

This side condition does not generate relations, discover dependencies, prove
smoothness yield, or factor an RSA-style modulus. It also does not establish
the aggregate square congruence or the gcd endpoint by itself. Those remain
separate supplied-certificate obligations:

1. A P061-style supplied aggregate square-congruence certificate verifies that
   the chosen finite relation rows yield an aggregate square congruence.
2. A P011-style gcd endpoint verifies that a nontrivial gcd branch gives a
   nontrivial factor certificate, or records that the branch is trivial.
3. The P073 supplied-mask minimality result may accompany those certificates as
   certificate hygiene, but removing or adding that side condition does not
   change the endpoint theorem's required square-congruence and gcd-bound
   hypotheses.

## Lean Bridge

`minimality_boundary_bridge.lean` is a standalone checked bridge using local
definitions with the same boundary shape:

- `SuppliedMaskSideCondition` records only a Boolean side-condition result for a
  supplied mask.
- `SuppliedAggregateSquareCongruence` records the supplied aggregate
  square-congruence certificate.
- `NontrivialFactor` and the two `sideCondition...Gcd...Factor` theorems mirror
  the P011 gcd endpoint shape.

The checked theorems show only that, given a supplied side-condition result, a
supplied aggregate square-congruence certificate, and nontrivial gcd bounds, the
same gcd endpoint remains a nontrivial factor certificate. The side condition is
carried as an explicit hypothesis, but it is not used to derive the square
congruence or gcd bounds.
