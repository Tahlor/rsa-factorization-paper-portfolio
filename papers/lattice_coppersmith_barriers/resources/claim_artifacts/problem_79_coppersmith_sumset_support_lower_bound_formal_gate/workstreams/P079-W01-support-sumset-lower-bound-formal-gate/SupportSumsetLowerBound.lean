import Std

/-!
P079-W01 finite support/sumset lower-bound gate.

The reusable gate is intentionally finite: if duplicate-free pair and triple
sumset-support lists are soundly generated from a duplicate-free support list
and contain an embedded support copy, then the support cardinality is bounded
by the corresponding sumset cardinality.  For exponent-vector rows containing
the zero vector, the embedded copy is the anchored `S + 0` or `S + 0 + 0` copy
inside the generated sumset support.
-/

namespace P079

structure FiniteSupportSumsetLowerBoundGate
    (α : Type) (add : α → α → α)
    (support pairSumset tripleSumset : List α) : Prop where
  support_nodup : support.Nodup
  pair_sumset_nodup : pairSumset.Nodup
  triple_sumset_nodup : tripleSumset.Nodup
  pair_sumset_sound :
    ∀ z, z ∈ pairSumset → ∃ x, x ∈ support ∧ ∃ y, y ∈ support ∧ z = add x y
  triple_sumset_sound :
    ∀ z, z ∈ tripleSumset →
      ∃ x, x ∈ support ∧ ∃ y, y ∈ support ∧
        ∃ w, w ∈ support ∧ z = add (add x y) w
  support_copy_in_pair_sumset : support.Sublist pairSumset
  support_copy_in_triple_sumset : support.Sublist tripleSumset

theorem support_card_le_pair_sumset_card
    {α : Type} {add : α → α → α} {support pairSumset tripleSumset : List α}
    (gate : FiniteSupportSumsetLowerBoundGate α add support pairSumset tripleSumset) :
    support.length <= pairSumset.length := by
  exact List.Sublist.length_le gate.support_copy_in_pair_sumset

theorem support_card_le_triple_sumset_card
    {α : Type} {add : α → α → α} {support pairSumset tripleSumset : List α}
    (gate : FiniteSupportSumsetLowerBoundGate α add support pairSumset tripleSumset) :
    support.length <= tripleSumset.length := by
  exact List.Sublist.length_le gate.support_copy_in_triple_sumset

abbrev ExpVec := List Nat

def vecAdd : ExpVec → ExpVec → ExpVec
  | [], [] => []
  | x :: xs, y :: ys => (x + y) :: vecAdd xs ys
  | xs, [] => xs
  | [], ys => ys

def p020PublicSupport : List ExpVec :=
  [[0, 0], [0, 2], [2, 0]]

def p020PublicPairSumset : List ExpVec :=
  [[0, 0], [0, 2], [0, 4], [2, 0], [2, 2], [4, 0]]

def p020PublicTripleSumset : List ExpVec :=
  [[0, 0], [0, 2], [0, 4], [0, 6], [2, 0],
   [2, 2], [2, 4], [4, 0], [4, 2], [6, 0]]

def p020PublicGate :
    FiniteSupportSumsetLowerBoundGate
      ExpVec vecAdd p020PublicSupport p020PublicPairSumset
        p020PublicTripleSumset := by
  exact {
    support_nodup := by decide
    pair_sumset_nodup := by decide
    triple_sumset_nodup := by decide
    pair_sumset_sound := by decide
    triple_sumset_sound := by decide
    support_copy_in_pair_sumset := by decide
    support_copy_in_triple_sumset := by decide
  }

theorem p020_public_pair_lower_bound :
    p020PublicSupport.length <= p020PublicPairSumset.length := by
  exact support_card_le_pair_sumset_card p020PublicGate

theorem p020_public_triple_lower_bound :
    p020PublicSupport.length <= p020PublicTripleSumset.length := by
  exact support_card_le_triple_sumset_card p020PublicGate

def p020GapDeclaredSupport : List ExpVec :=
  [[0], [1]]

def p020GapDeclaredPairSumset : List ExpVec :=
  [[0], [1], [2]]

def p020GapDeclaredTripleSumset : List ExpVec :=
  [[0], [1], [2], [3]]

def p020GapDeclaredGate :
    FiniteSupportSumsetLowerBoundGate
      ExpVec vecAdd p020GapDeclaredSupport p020GapDeclaredPairSumset
        p020GapDeclaredTripleSumset := by
  exact {
    support_nodup := by decide
    pair_sumset_nodup := by decide
    triple_sumset_nodup := by decide
    pair_sumset_sound := by decide
    triple_sumset_sound := by decide
    support_copy_in_pair_sumset := by decide
    support_copy_in_triple_sumset := by decide
  }

theorem p020_gap_declared_pair_lower_bound :
    p020GapDeclaredSupport.length <= p020GapDeclaredPairSumset.length := by
  exact support_card_le_pair_sumset_card p020GapDeclaredGate

theorem p020_gap_declared_triple_lower_bound :
    p020GapDeclaredSupport.length <= p020GapDeclaredTripleSumset.length := by
  exact support_card_le_triple_sumset_card p020GapDeclaredGate

end P079
