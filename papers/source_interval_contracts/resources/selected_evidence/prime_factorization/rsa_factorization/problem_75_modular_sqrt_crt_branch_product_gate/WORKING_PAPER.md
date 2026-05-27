# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Working Target

P075 asks whether the public predicate from P016/P062 remains non-singleton
when two coprime public moduli for the same generated RSA-style semiprime are
combined by CRT. The current target is finite and named: P016 source rows 7
and 22 / P062 rows 00 and 02 for `N = 3803090353`, moduli `256` and `243`,
with product modulus `62208`.

## Checked W01 Evidence

W01 produced a finite CPU replay and Lean gate for the selected rows. The replay
reports zero mismatches against P016/P062 source data for source rows 7 and 22,
and checks four CRT branch residues modulo `62208`: `61753`, `13369`, `31`,
and `13855`. These residues are distinct modulo `62208`; each satisfies the
P062-style public predicate
`PublicPredicate 3803090353 62208 r`.

The Lean artifact checks the finite theorem
`P075W01.branch_product_public_predicate_nonunique`, stating that residues
`61753` and `13369` both satisfy the product-modulus public predicate and are
distinct modulo `62208`. This is a finite product-modulus gate, not a general
CRT theorem and not a factorization claim.

## Checked W02 Lemma

W02 produced a Lean-checked CRT product-predicate lemma in integer congruence
form. `PublicPredicateWitness N m r y` means that `y^2` is congruent to
`r^2 - N` modulo the public modulus `m`. The checked theorem
`P075W02.public_predicate_product_of_crt_components` states that for coprime
public moduli `m1` and `m2`, component public-predicate witnesses compose to a
product-modulus witness when the product residue reduces to the component
residues and the product square witness has square residue matching each
component square witness.

The checked theorem
`P075W02.crt_product_residues_distinct_of_component_distinct` states that
noncongruence modulo either component implies noncongruence modulo the product
under the same coprime positive-modulus theorem context. The finite theorem
`P075W02.w01_four_product_witnesses_from_product_lemma` instantiates this for
the W01 residues over `N = 3803090353`, `m1 = 256`, `m2 = 243`, and product
modulus `62208`.

This W02 result is a congruence-witness theorem; it does not separately prove
existence of arbitrary CRT representatives or support claims beyond public
predicate composition and the named W01 finite rows.
