namespace P032

def bitVal : Bool -> Nat
  | false => 0
  | true => 1

def allBitPairs : List (Bool × Bool) :=
  [(false, false), (false, true), (true, false), (true, true)]

def pairSum (xy : Bool × Bool) : Nat :=
  bitVal xy.1 + bitVal xy.2

def pairOdd (xy : Bool × Bool) : Bool :=
  Bool.xor xy.1 xy.2

def compatiblePairs (wantOdd : Bool) : List (Bool × Bool) :=
  allBitPairs.filter (fun xy => pairOdd xy == wantOdd)

def requiredNewPairOdd (fixedOdd publicOdd : Bool) : Bool :=
  Bool.xor fixedOdd publicOdd

def columnTotalWithNewPair (fixedTotal : Nat) (xy : Bool × Bool) : Nat :=
  fixedTotal + pairSum xy

def nextCarryWithNewPair (fixedTotal : Nat) (xy : Bool × Bool) : Nat :=
  columnTotalWithNewPair fixedTotal xy / 2

theorem compatiblePairs_false_shape :
    compatiblePairs false = [(false, false), (true, true)] := by
  rfl

theorem compatiblePairs_true_shape :
    compatiblePairs true = [(false, true), (true, false)] := by
  rfl

theorem compatiblePairs_length (wantOdd : Bool) :
    (compatiblePairs wantOdd).length = 2 := by
  cases wantOdd <;> rfl

theorem two_successors_for_public_parity (fixedOdd publicOdd : Bool) :
    (compatiblePairs (requiredNewPairOdd fixedOdd publicOdd)).length = 2 := by
  cases fixedOdd <;> cases publicOdd <;> rfl

theorem next_carry_is_recurrence_value
    (fixedTotal : Nat) (xy : Bool × Bool) :
    nextCarryWithNewPair fixedTotal xy =
      columnTotalWithNewPair fixedTotal xy / 2 := by
  rfl

end P032
