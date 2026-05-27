# P075-W02 Result

Status: complete.

## Artifact

- `crt_public_predicate_product_lemma.lean`

## What Checked

The Lean file defines the P062-style `%` predicate as `PublicPredicate` and uses
the equivalent integer congruence witness
`PublicPredicateWitness N m r y`, meaning `y^2` is congruent to `r^2 - N`
modulo the public modulus `m`.

Checked theorem names:

- `P075W02.public_predicate_product_of_crt_components`
- `P075W02.crt_product_residues_distinct_of_component_distinct`
- `P075W02.w01_four_product_witnesses_from_product_lemma`

The product theorem states that, for coprime public moduli `m1` and `m2`, if a
product residue `r` matches component residues modulo `m1` and `m2`, and a
product square witness `y` has square residue matching the component square
witnesses modulo each component, then `y` witnesses the public predicate modulo
`m1 * m2`.

The distinctness theorem states that if two product residues are noncongruent
modulo either component, then they are noncongruent modulo the product. The
statement carries the same coprime positive-modulus assumptions used by the
product branch setting; the proof itself only needs divisibility through a
factor of the product.

The W01 instantiation checks the four product witnesses for
`N = 3803090353`, `m1 = 256`, `m2 = 243`, and product modulus `62208`, and
derives distinctness of residues `61753` and `13369` from their right-component
noncongruence.

## Commands

```text
lean problem_75_modular_sqrt_crt_branch_product_gate/workstreams/P075-W02-crt-public-predicate-product-lemma/crt_public_predicate_product_lemma.lean
rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" problem_75_modular_sqrt_crt_branch_product_gate/workstreams/P075-W02-crt-public-predicate-product-lemma
python3 -m json.tool problem_75_modular_sqrt_crt_branch_product_gate/artifacts/manifest.json >/dev/null
```

Lean returned exit code 0. The placeholder scan returned no matches. The
manifest JSON check passed before the W02 manifest update.

## Claim Boundary

This artifact supports only CRT composition of public modular-square-root
predicate witnesses and branch distinctness over public coprime moduli, plus
the named finite W01 instantiation. It does not support factor recovery, hidden
leakage, asymptotic speed-up, lattice/Coppersmith/GNFS relevance, or practical
RSA breakage.
