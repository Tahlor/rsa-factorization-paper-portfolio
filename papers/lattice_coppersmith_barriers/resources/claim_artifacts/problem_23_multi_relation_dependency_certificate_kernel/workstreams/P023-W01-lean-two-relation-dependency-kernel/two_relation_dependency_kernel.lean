/-!
Standalone two-relation dependency certificate kernel for P023-W01.

The kernel verifies supplied certificates only.  It does not generate
relations.  A relation row states `x_i^2 = y_i (mod N)`.  A two-row dependency
adds an explicit square root for the product `y_1 * y_2`, then derives the
P011-style aggregate square congruence before applying the gcd endpoint.
-/

structure NontrivialFactor (N d : Nat) : Prop where
  dvd_N : d ∣ N
  one_lt : 1 < d
  lt_N : d < N

def squareCongruence (N x y : Nat) : Prop :=
  (x * x) % N = (y * y) % N

theorem squareCongruenceGcdMinusFactor
    {N x y : Nat}
    (_hcong : squareCongruence N x y)
    (hlo : 1 < Nat.gcd (x - y) N)
    (hhi : Nat.gcd (x - y) N < N) :
    NontrivialFactor N (Nat.gcd (x - y) N) := by
  exact ⟨Nat.gcd_dvd_right (x - y) N, hlo, hhi⟩

theorem squareCongruenceGcdPlusFactor
    {N x y : Nat}
    (_hcong : squareCongruence N x y)
    (hlo : 1 < Nat.gcd (x + y) N)
    (hhi : Nat.gcd (x + y) N < N) :
    NontrivialFactor N (Nat.gcd (x + y) N) := by
  exact ⟨Nat.gcd_dvd_right (x + y) N, hlo, hhi⟩

inductive GcdBranch (N d : Nat) : Prop where
  | trivialOne : d = 1 → GcdBranch N d
  | trivialN : d = N → GcdBranch N d
  | nontrivial : NontrivialFactor N d → GcdBranch N d

def RelationRow (N x y : Nat) : Prop :=
  (x * x) % N = y % N

structure TwoRelationDependency
    (N x1 y1 x2 y2 aggregateX aggregateY : Nat) : Prop where
  row1 : RelationRow N x1 y1
  row2 : RelationRow N x2 y2
  aggregate_x : aggregateX = x1 * x2
  dependency_square : (aggregateY * aggregateY) % N = (y1 * y2) % N

theorem relationRowsProductCongruence
    {N x1 y1 x2 y2 : Nat}
    (hrow1 : RelationRow N x1 y1)
    (hrow2 : RelationRow N x2 y2) :
    ((x1 * x2) * (x1 * x2)) % N = (y1 * y2) % N := by
  unfold RelationRow at hrow1 hrow2
  calc
    ((x1 * x2) * (x1 * x2)) % N
        = ((x1 * x1) * (x2 * x2)) % N := by
          rw [show (x1 * x2) * (x1 * x2) = (x1 * x1) * (x2 * x2) by ac_rfl]
    _ = ((x1 * x1) % N * ((x2 * x2) % N)) % N := by
          exact Nat.mul_mod (x1 * x1) (x2 * x2) N
    _ = (y1 % N * (y2 % N)) % N := by
          rw [hrow1, hrow2]
    _ = (y1 * y2) % N := by
          exact (Nat.mul_mod y1 y2 N).symm

theorem twoRelationDependencySquareCongruence
    {N x1 y1 x2 y2 aggregateX aggregateY : Nat}
    (hdep : TwoRelationDependency N x1 y1 x2 y2 aggregateX aggregateY) :
    squareCongruence N aggregateX aggregateY := by
  unfold squareCongruence
  rw [hdep.aggregate_x]
  exact Eq.trans
    (relationRowsProductCongruence hdep.row1 hdep.row2)
    hdep.dependency_square.symm

theorem twoRelationDependencyGcdMinusFactor
    {N x1 y1 x2 y2 aggregateX aggregateY : Nat}
    (hdep : TwoRelationDependency N x1 y1 x2 y2 aggregateX aggregateY)
    (hlo : 1 < Nat.gcd (aggregateX - aggregateY) N)
    (hhi : Nat.gcd (aggregateX - aggregateY) N < N) :
    RelationRow N x1 y1 ∧ RelationRow N x2 y2 ∧
      NontrivialFactor N (Nat.gcd (aggregateX - aggregateY) N) := by
  exact ⟨hdep.row1, hdep.row2,
    squareCongruenceGcdMinusFactor
      (twoRelationDependencySquareCongruence hdep) hlo hhi⟩

theorem twoRelationDependencyGcdPlusFactor
    {N x1 y1 x2 y2 aggregateX aggregateY : Nat}
    (hdep : TwoRelationDependency N x1 y1 x2 y2 aggregateX aggregateY)
    (hlo : 1 < Nat.gcd (aggregateX + aggregateY) N)
    (hhi : Nat.gcd (aggregateX + aggregateY) N < N) :
    RelationRow N x1 y1 ∧ RelationRow N x2 y2 ∧
      NontrivialFactor N (Nat.gcd (aggregateX + aggregateY) N) := by
  exact ⟨hdep.row1, hdep.row2,
    squareCongruenceGcdPlusFactor
      (twoRelationDependencySquareCongruence hdep) hlo hhi⟩

theorem twoRelationDependencyGcdMinusTrivialOne
    {N x1 y1 x2 y2 aggregateX aggregateY : Nat}
    (_hdep : TwoRelationDependency N x1 y1 x2 y2 aggregateX aggregateY)
    (htrivial : Nat.gcd (aggregateX - aggregateY) N = 1) :
    GcdBranch N (Nat.gcd (aggregateX - aggregateY) N) := by
  exact GcdBranch.trivialOne htrivial

theorem twoRelationDependencyGcdMinusTrivialN
    {N x1 y1 x2 y2 aggregateX aggregateY : Nat}
    (_hdep : TwoRelationDependency N x1 y1 x2 y2 aggregateX aggregateY)
    (htrivial : Nat.gcd (aggregateX - aggregateY) N = N) :
    GcdBranch N (Nat.gcd (aggregateX - aggregateY) N) := by
  exact GcdBranch.trivialN htrivial

theorem twoRelationDependencyGcdPlusTrivialOne
    {N x1 y1 x2 y2 aggregateX aggregateY : Nat}
    (_hdep : TwoRelationDependency N x1 y1 x2 y2 aggregateX aggregateY)
    (htrivial : Nat.gcd (aggregateX + aggregateY) N = 1) :
    GcdBranch N (Nat.gcd (aggregateX + aggregateY) N) := by
  exact GcdBranch.trivialOne htrivial

theorem twoRelationDependencyGcdPlusTrivialN
    {N x1 y1 x2 y2 aggregateX aggregateY : Nat}
    (_hdep : TwoRelationDependency N x1 y1 x2 y2 aggregateX aggregateY)
    (htrivial : Nat.gcd (aggregateX + aggregateY) N = N) :
    GcdBranch N (Nat.gcd (aggregateX + aggregateY) N) := by
  exact GcdBranch.trivialN htrivial

example :
    TwoRelationDependency 15 2 4 2 4 4 1 := by
  exact ⟨by unfold RelationRow; decide, by unfold RelationRow; decide,
    by decide, by decide⟩

example :
    squareCongruence 15 4 1 := by
  exact twoRelationDependencySquareCongruence
    (N := 15) (x1 := 2) (y1 := 4) (x2 := 2) (y2 := 4)
    (aggregateX := 4) (aggregateY := 1)
    (by exact ⟨by unfold RelationRow; decide, by unfold RelationRow; decide,
      by decide, by decide⟩)

example :
    RelationRow 15 2 4 ∧ RelationRow 15 2 4 ∧
      NontrivialFactor 15 (Nat.gcd (4 - 1) 15) := by
  exact twoRelationDependencyGcdMinusFactor
    (N := 15) (x1 := 2) (y1 := 4) (x2 := 2) (y2 := 4)
    (aggregateX := 4) (aggregateY := 1)
    (by exact ⟨by unfold RelationRow; decide, by unfold RelationRow; decide,
      by decide, by decide⟩)
    (by decide) (by decide)

example :
    GcdBranch 15 (Nat.gcd (16 - 1) 15) := by
  exact twoRelationDependencyGcdMinusTrivialN
    (N := 15) (x1 := 2) (y1 := 4) (x2 := 8) (y2 := 4)
    (aggregateX := 16) (aggregateY := 1)
    (by exact ⟨by unfold RelationRow; decide, by unfold RelationRow; decide,
      by decide, by decide⟩)
    (by decide)
