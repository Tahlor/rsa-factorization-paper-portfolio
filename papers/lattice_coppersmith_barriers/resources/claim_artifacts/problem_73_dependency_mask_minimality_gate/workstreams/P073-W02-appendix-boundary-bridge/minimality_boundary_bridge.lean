/-!
P073-W02 standalone appendix boundary bridge.

The bridge is intentionally local and supplied-certificate only.  It models a
P073 supplied-mask side condition beside a P061-shaped supplied aggregate
square-congruence certificate and a P011-shaped gcd endpoint.  It does not
generate relations, discover dependencies, prove smoothness yield, or derive the
aggregate square congruence from minimality.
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

structure SuppliedMaskSideCondition where
  selectedParityValues : List Nat
  earlierPrefixCandidates : List (List Nat)
  properSubmaskCandidates : List (List Nat)
  minimalityResult :
    suppliedMaskMinimality
      earlierPrefixCandidates properSubmaskCandidates selectedParityValues = true

def squareCongruence (N x y : Nat) : Prop :=
  (x * x) % N = (y * y) % N

structure SuppliedAggregateSquareCongruence (N aggregateX aggregateY : Nat) : Prop where
  congruence : squareCongruence N aggregateX aggregateY

structure NontrivialFactor (N d : Nat) : Prop where
  dvd_N : d ∣ N
  one_lt : 1 < d
  lt_N : d < N

theorem sideConditionPreservesMinusGcdEndpoint
    {N aggregateX aggregateY : Nat}
    (_hside : SuppliedMaskSideCondition)
    (_haggregate : SuppliedAggregateSquareCongruence N aggregateX aggregateY)
    (hlo : 1 < Nat.gcd (aggregateX - aggregateY) N)
    (hhi : Nat.gcd (aggregateX - aggregateY) N < N) :
    NontrivialFactor N (Nat.gcd (aggregateX - aggregateY) N) := by
  exact ⟨Nat.gcd_dvd_right (aggregateX - aggregateY) N, hlo, hhi⟩

theorem sideConditionPreservesPlusGcdEndpoint
    {N aggregateX aggregateY : Nat}
    (_hside : SuppliedMaskSideCondition)
    (_haggregate : SuppliedAggregateSquareCongruence N aggregateX aggregateY)
    (hlo : 1 < Nat.gcd (aggregateX + aggregateY) N)
    (hhi : Nat.gcd (aggregateX + aggregateY) N < N) :
    NontrivialFactor N (Nat.gcd (aggregateX + aggregateY) N) := by
  exact ⟨Nat.gcd_dvd_right (aggregateX + aggregateY) N, hlo, hhi⟩

def toySideCondition : SuppliedMaskSideCondition :=
  { selectedParityValues := [1, 1]
    earlierPrefixCandidates := []
    properSubmaskCandidates := [[1], [1]]
    minimalityResult := by native_decide }

example :
    SuppliedAggregateSquareCongruence 15 16 4 := by
  exact ⟨by unfold squareCongruence; native_decide⟩

example :
    NontrivialFactor 15 (Nat.gcd (16 - 4) 15) := by
  exact sideConditionPreservesMinusGcdEndpoint
    (N := 15) (aggregateX := 16) (aggregateY := 4)
    toySideCondition
    (by exact ⟨by unfold squareCongruence; native_decide⟩)
    (by native_decide)
    (by native_decide)
