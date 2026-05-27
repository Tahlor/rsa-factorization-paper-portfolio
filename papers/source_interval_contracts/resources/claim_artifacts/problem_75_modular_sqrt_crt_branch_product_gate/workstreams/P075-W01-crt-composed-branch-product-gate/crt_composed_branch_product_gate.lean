/-
P075-W01 finite product-modulus public-predicate gate.
This file states only checked constants for N = 3803090353 and M = 62208.
-/

namespace P075W01

def IsSquareMod (M x : Nat) : Prop :=
  exists y : Nat, y < M /\ (y * y) % M = x % M

def PublicPredicate (N M r : Nat) : Prop :=
  IsSquareMod M ((r * r + M - (N % M)) % M)

theorem true_true_public_predicate :
    PublicPredicate 3803090353 62208 61753 := by
  dsimp [PublicPredicate, IsSquareMod]
  exact Exists.intro 624 (And.intro (by native_decide) (by native_decide))

theorem true_witness_public_predicate :
    PublicPredicate 3803090353 62208 13369 := by
  dsimp [PublicPredicate, IsSquareMod]
  exact Exists.intro 48 (And.intro (by native_decide) (by native_decide))

theorem witness_true_public_predicate :
    PublicPredicate 3803090353 62208 31 := by
  dsimp [PublicPredicate, IsSquareMod]
  exact Exists.intro 348 (And.intro (by native_decide) (by native_decide))

theorem witness_witness_public_predicate :
    PublicPredicate 3803090353 62208 13855 := by
  dsimp [PublicPredicate, IsSquareMod]
  exact Exists.intro 924 (And.intro (by native_decide) (by native_decide))

theorem branch_product_public_predicate_nonunique :
    PublicPredicate 3803090353 62208 61753 /\
    PublicPredicate 3803090353 62208 13369 /\
    61753 % 62208 != 13369 % 62208 := by
  exact And.intro true_true_public_predicate
    (And.intro true_witness_public_predicate (by native_decide))

theorem all_four_branch_residues_distinct_mod :
    61753 % 62208 != 13369 % 62208 /\
    61753 % 62208 != 31 % 62208 /\
    61753 % 62208 != 13855 % 62208 /\
    13369 % 62208 != 31 % 62208 /\
    13369 % 62208 != 13855 % 62208 /\
    31 % 62208 != 13855 % 62208 := by
  native_decide

end P075W01
