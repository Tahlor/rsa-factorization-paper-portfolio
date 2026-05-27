# P070-W02 Result: Unit Projection-Bijection Lean Theorem

## Scope

This workstream adds a standalone Lean 4 theorem for the reusable
source-gate layer left open after W01. It uses the same finite residue
representative convention: residues are natural numbers below `M`, unit
residues satisfy `Nat.gcd a M = 1`, and public product compatibility is
`(a * b) % M = n % M`.

The artifact remains a barrier theorem about source accounting. It does not
claim practical RSA breakage, public-product-only factor recovery,
ordinary-RSA leakage, Coppersmith/lattice success, root recovery, GNFS
improvement, GPU use, paid API use, private credential use, or remote
accelerator use.

## Artifact

- `UnitProjectionBijection.lean`: standalone Lean 4 file importing only `Std`.

## Lean Statement

The file defines:

```lean
def UnitResidue (M : Nat) : Type := ...
def CompatibleUnitPairs (M n : Nat) : Type := ...
def HasUniqueCompatibleSecond (M n : Nat) : Prop := ...
def firstProjection {M n : Nat} (p : CompatibleUnitPairs M n) :
    UnitResidue M := ...
```

Checked theorem:

```lean
theorem publicProductUnit_firstProjection_bijective_of_unique_second
    (M n : Nat)
    (hPublicUnit : Nat.gcd n M = 1)
    (hExistsUnique : HasUniqueCompatibleSecond M n) :
    Nat.gcd n M = 1 ∧ Bijective (firstProjection (M := M) (n := n))
```

The theorem proves that, once the unit-domain inverse graph is available as an
explicit unique compatible second-coordinate hypothesis, projection from
public product-compatible ordered unit pairs to the first unit coordinate is
bijective. Surjectivity is witnessed by the chosen unique partner for each
unit coordinate. Injectivity follows because two compatible pairs with the
same first coordinate must have the same unique second coordinate.

## Claim Boundary

W02 upgrades P070 beyond W01's finite non-singleton fixture by checking the
general projection-bijection layer for an explicitly stated unique-partner
source gate. It does not prove from `Nat.gcd n M = 1` alone that
`HasUniqueCompatibleSecond M n` holds; in this local `Std`-only Lean artifact,
that modular inverse existence-and-uniqueness layer remains an assumption.
Accordingly, W02 supports a conditional source-gate theorem, not an
unconditional `phi(M)` cardinality theorem.

## Commands

```bash
lean problem_70_public_product_residue_multiplicity_lean_barrier/workstreams/P070-W02-unit-projection-bijection-lean-theorem/UnitProjectionBijection.lean
rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" problem_70_public_product_residue_multiplicity_lean_barrier/workstreams/P070-W02-unit-projection-bijection-lean-theorem
python3 -m json.tool problem_70_public_product_residue_multiplicity_lean_barrier/artifacts/manifest.json >/dev/null
```

`lean` exited successfully. The placeholder scan returned no matches.

## Paper Effect

This reduces reviewer risk around the formal source-gate step: public product
compatibility over unit residues has the same multiplicity as the unit
coordinate domain whenever the expected inverse-graph uniqueness fact is
supplied. The remaining formalization gap is the stronger `Std`-local theorem
that derives `HasUniqueCompatibleSecond M n` directly from the unit assumptions
on `n` and the coordinates.
