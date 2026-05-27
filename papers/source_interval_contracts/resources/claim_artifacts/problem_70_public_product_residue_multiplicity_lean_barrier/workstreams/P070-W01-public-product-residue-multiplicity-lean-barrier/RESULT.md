# P070-W01 Result: Public Product-Residue Multiplicity Lean Barrier

## Scope

This workstream adds a checked finite Lean predicate/theorem layer over the
P022 public-product ambiguity barrier, then replays P056 product-only fixture
rows for `M = 15` and `M = 21` with exact CPU arithmetic.

The artifact is a barrier/source-gate result only. It does not claim practical
RSA breakage, public-product-only factor recovery, ordinary-RSA leakage,
Coppersmith/lattice success, GNFS improvement, GPU use, paid API use, or remote
accelerator use.

## Artifacts

- `PublicProductResidueMultiplicity.lean`: standalone Lean 4 file importing
  only `Std`.
- `replay_p056_product_only.py`: deterministic pure-Python replay script.
- `p056_product_only_replay.json`: compact replay report.

## Lean Statement

The Lean file defines:

```lean
def compatibleUnitPair (M n a b : Nat) : Prop := ...
def ProductCompatiblePairs (M n : Nat) : Type := ...
```

The finite residue-domain convention is explicit: residues are natural numbers
strictly below the modulus, both coordinates must be units modulo `M`, and the
coordinate product must match the public product residue.

Checked theorem:

```lean
theorem M15_residue4_public_product_non_singleton :
    ∃ p q : ProductCompatiblePairs 15 4, p ≠ q
```

The witnesses are `(1, 4)` and `(2, 2)`. Both are ordered unit residue pairs
modulo `15` compatible with public product residue `4`, and they are distinct.
This instantiates the P022 barrier in a reusable Lean predicate layer for a
composite modulus fixture: public product compatibility over unit residues is
not singleton even in this small explicit composite instance.

I did not add a general `phi(M)` theorem. Generalization would require a
checked finite-unit or unit-group cardinality layer proving that projection
from compatible pairs to unit residues is a bijection for arbitrary `M` and
unit public residue. That is beyond this bounded W01 artifact.

## Replay

The replay script reads:

`problem_56_product_plus_sum_residue_source_gate/workstreams/P056-W01-product-plus-sum-residue-source-gate/product_plus_source_gate_report.json`

It filters rows with `family == "product_only"` and `M in {15, 21}`. For each
row, it recomputes `N mod M`, enumerates ordered unit residue pairs, computes
`phi(M)`, and compares the observed count with `phi(M)`, P056 `count`, and
P056 `product_only_count`.

Replay result:

- Rows covered: `12`
- Selected moduli: `15`, `21`
- `phi(M)` mismatches: `0`
- P056 `count` mismatches: `0`
- P056 `product_only_count` mismatches: `0`

## Commands

```bash
lean problem_70_public_product_residue_multiplicity_lean_barrier/workstreams/P070-W01-public-product-residue-multiplicity-lean-barrier/PublicProductResidueMultiplicity.lean
rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" problem_70_public_product_residue_multiplicity_lean_barrier/workstreams/P070-W01-public-product-residue-multiplicity-lean-barrier
python3 problem_70_public_product_residue_multiplicity_lean_barrier/workstreams/P070-W01-public-product-residue-multiplicity-lean-barrier/replay_p056_product_only.py --write-json
python3 -m json.tool problem_70_public_product_residue_multiplicity_lean_barrier/workstreams/P070-W01-public-product-residue-multiplicity-lean-barrier/p056_product_only_replay.json >/dev/null
```

## Claim Boundary

Supported claim: the named Lean theorem checks locally and certifies a
non-singleton public-product compatible ordered unit-pair set for modulus `15`
and residue `4`; the P056 replay confirms zero product-only count mismatches on
the 12 selected fixture rows for `M = 15` and `M = 21`.

The replay rows are finite fixtures. The Lean theorem is a finite composite
modulus instance, not a general `phi(M)` theorem.

## Paper Effect

This strengthens the paper track relative to P022 prose by adding a reusable
Lean predicate and a checked non-singleton theorem name, while the replay table
ties the theorem layer back to P056 public-product-only fixture rows. It reduces
reviewer risk around source accounting but leaves a future general `phi(M)`
formalization as a separate theorem-development task.

