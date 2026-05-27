# P066-W01 Result: Multi-Modulus Explicit-Residue Source Composition Gate

## Artifact

This workstream adds a deterministic pure-Python checker/generator:

- `multi_modulus_source_composition_gate.py`
- `multi_modulus_source_composition_report.json`
- `summary_table.md`

The checker composes component-level product/source candidate sets across
pairwise-coprime component moduli by CRT and compares the composed set with
direct enumeration modulo the product modulus.

## Commands

```bash
python3 problem_66_multi_modulus_residue_source_composition_gate/workstreams/P066-W01-multi-modulus-residue-source-composition-gate/multi_modulus_source_composition_gate.py --self-test
python3 problem_66_multi_modulus_residue_source_composition_gate/workstreams/P066-W01-multi-modulus-residue-source-composition-gate/multi_modulus_source_composition_gate.py --update-manifest
python3 -m json.tool problem_66_multi_modulus_residue_source_composition_gate/workstreams/P066-W01-multi-modulus-residue-source-composition-gate/multi_modulus_source_composition_report.json >/dev/null
python3 -m json.tool problem_66_multi_modulus_residue_source_composition_gate/artifacts/manifest.json >/dev/null
```

## Parameters

- Seed: `6601`
- Balanced RSA-style semiprime samples: two each at total bit sizes `32`, `48`,
  and `64`
- Component-modulus configurations: `(7, 9)`, `(5, 11)`,
  `(7, 11, 13)`, and `(5, 9, 13)`
- Source families: product-only, one-source, two-source, and three-source rows
  where the component count permits them
- Supplied source predicates: `sum_mod_m = (p + q) mod m`,
  signed `gap_mod_m = (q - p) mod m`, and `p_mod_m = p mod m`

## Verification Result

The checker generated `180` composed source rows over `6` deterministic
semiprime samples and `4` coprime component-modulus configurations, including
`2` three-component configurations.

- Self-test failures: `0`
- CRT recomposition mismatch rows: `0`
- Total CRT recomposition mismatches: `0`
- Product-only `phi(M)` mismatches: `0`
- True-pair exclusion rows: `0`
- Rows using `(7, 9)` with supplied `sum_mod_m` on one component and signed
  `gap_mod_m` on the other: `6`
- Rows with explicit `p_mod_m` control source: `84`
- Singleton rows: `5`
- High-shrinkage rows: `130`
- Singleton/high-shrinkage rows without explicit supplied source: `0`

For every row, the script separately enumerates ordered unit pairs modulo each
component modulus and modulo the product modulus. It applies supplied source
predicates componentwise, CRT-composes the component candidate sets, and checks
the composed set against direct product-modulus enumeration under the same
component predicates.

## Claim Boundary

This artifact supports only a finite CPU-local source-composition statement:
on the checked rows, CRT composition of component-level candidate sets for
explicitly supplied residue predicates matched direct enumeration modulo the
product modulus with zero mismatches, while public product-only rows matched
the P022 `phi(M)` inverse-graph baseline.

Any singleton or high-shrinkage row in this report is attributed to the named
supplied source predicates, not to public product compatibility. The artifact
does not claim an RSA break, ordinary-RSA leakage, Coppersmith/lattice success,
root recovery, GNFS improvement, remote compute result, or benchmark-leaderboard
result.

## Paper Effect

The result strengthens the bounded P066 core claim by adding a checked
multi-modulus CRT-composition table rather than only repeating P056-style
single-modulus enumeration. The natural next paper step, if the manager keeps
the track active, is a proof-note version of the finite-set CRT composition
statement. The checked artifact itself does not expose a factorization
mechanism beyond direct enumeration with explicitly supplied residue sources.
