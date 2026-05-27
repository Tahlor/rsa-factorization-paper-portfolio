/-!
Finite supplied-mask minimality predicate for P073-W01.

This file is intentionally finite and supplied-data only.  It checks a mask
predicate over explicit parity-vector values and explicit finite candidate
lists; it does not generate relations or discover dependencies.
-/

def xorList (values : List Nat) : Nat :=
  values.foldl Nat.xor 0

def validMask (selected : List Nat) : Bool :=
  !selected.isEmpty && xorList selected == 0

def noneValid (candidates : List (List Nat)) : Bool :=
  candidates.all (fun candidate => !validMask candidate)

def suppliedMaskMinimality
    (earlierPrefixCandidates properSubmaskCandidates : List (List Nat))
    (selected : List Nat) :
    Bool :=
  validMask selected &&
    noneValid earlierPrefixCandidates &&
    noneValid properSubmaskCandidates

theorem valid_pair_mask : validMask [1, 1] = true := by
  native_decide

theorem minimal_pair_example :
    suppliedMaskMinimality [] [[1], [1]] [1, 1] = true := by
  native_decide

theorem valid_toy_nonminimal_mask : validMask [1, 1, 2, 2] = true := by
  native_decide

theorem nonminimal_fixture_rejected :
    suppliedMaskMinimality [[1, 1]] [[1, 1], [2, 2]] [1, 1, 2, 2] = false := by
  native_decide
