/-!
Standalone finite-list dependency certificate kernel for P061-W01.

The kernel verifies supplied certificates only.  It does not generate
relations or discover dependencies.  A finite certificate supplies relation
rows `x_i^2 = y_i (mod N)`, an aggregate `x` product, and an explicit square
root for the product of the selected `y_i` values.  The file derives the
aggregate square congruence before applying P011-style gcd endpoints.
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

structure SuppliedRelationRow (N : Nat) : Type where
  x : Nat
  y : Nat
  row : RelationRow N x y

def rowX {N : Nat} (row : SuppliedRelationRow N) : Nat :=
  row.x

def rowY {N : Nat} (row : SuppliedRelationRow N) : Nat :=
  row.y

def aggregateXProduct {N : Nat} (rows : List (SuppliedRelationRow N)) : Nat :=
  rows.foldr (fun row acc => rowX row * acc) 1

def aggregateYProduct {N : Nat} (rows : List (SuppliedRelationRow N)) : Nat :=
  rows.foldr (fun row acc => rowY row * acc) 1

theorem relationRowsProductCongruenceNil
    (N : Nat) :
    ((aggregateXProduct ([] : List (SuppliedRelationRow N))) *
      (aggregateXProduct ([] : List (SuppliedRelationRow N)))) % N =
      (aggregateYProduct ([] : List (SuppliedRelationRow N))) % N := by
  simp [aggregateXProduct, aggregateYProduct]

theorem relationRowsProductCongruenceCons
    {N : Nat}
    (row : SuppliedRelationRow N)
    (rows : List (SuppliedRelationRow N))
    (ih :
      ((aggregateXProduct rows) * (aggregateXProduct rows)) % N =
        (aggregateYProduct rows) % N) :
    ((aggregateXProduct (row :: rows)) *
      (aggregateXProduct (row :: rows))) % N =
      (aggregateYProduct (row :: rows)) % N := by
  have hrow : (row.x * row.x) % N = row.y % N := row.row
  have ih_unfolded :
      (rows.foldr (fun row acc => row.x * acc) 1 *
        rows.foldr (fun row acc => row.x * acc) 1) % N =
        (rows.foldr (fun row acc => row.y * acc) 1) % N := by
    simpa [aggregateXProduct, aggregateYProduct, rowX, rowY] using ih
  unfold aggregateXProduct aggregateYProduct
  unfold rowX rowY
  calc
    ((row.x * rows.foldr (fun row acc => row.x * acc) 1) *
        (row.x * rows.foldr (fun row acc => row.x * acc) 1)) % N
        = ((row.x * row.x) *
            (rows.foldr (fun row acc => row.x * acc) 1 *
              rows.foldr (fun row acc => row.x * acc) 1)) % N := by
          rw [show
            (row.x * rows.foldr (fun row acc => row.x * acc) 1) *
              (row.x * rows.foldr (fun row acc => row.x * acc) 1) =
                (row.x * row.x) *
                  (rows.foldr (fun row acc => row.x * acc) 1 *
                    rows.foldr (fun row acc => row.x * acc) 1) by ac_rfl]
    _ = (((row.x * row.x) % N) *
          ((rows.foldr (fun row acc => row.x * acc) 1 *
            rows.foldr (fun row acc => row.x * acc) 1) % N)) % N := by
          exact Nat.mul_mod (row.x * row.x)
            (rows.foldr (fun row acc => row.x * acc) 1 *
              rows.foldr (fun row acc => row.x * acc) 1) N
    _ = ((row.y % N) *
          ((rows.foldr (fun row acc => row.y * acc) 1) % N)) % N := by
          rw [hrow, ih_unfolded]
    _ = (row.y * rows.foldr (fun row acc => row.y * acc) 1) % N := by
          exact (Nat.mul_mod row.y
            (rows.foldr (fun row acc => row.y * acc) 1) N).symm

theorem relationRowsProductCongruence
    {N : Nat}
    (rows : List (SuppliedRelationRow N)) :
    ((aggregateXProduct rows) * (aggregateXProduct rows)) % N =
      (aggregateYProduct rows) % N := by
  induction rows with
  | nil =>
      exact relationRowsProductCongruenceNil N
  | cons row rows ih =>
      exact relationRowsProductCongruenceCons row rows ih

structure FiniteListDependency
    (N aggregateX aggregateY : Nat) : Type where
  rows : List (SuppliedRelationRow N)
  aggregate_x : aggregateX = aggregateXProduct rows
  dependency_square : (aggregateY * aggregateY) % N = (aggregateYProduct rows) % N

theorem finiteListDependencySquareCongruence
    {N aggregateX aggregateY : Nat}
    (hdep : FiniteListDependency N aggregateX aggregateY) :
    squareCongruence N aggregateX aggregateY := by
  unfold squareCongruence
  rw [hdep.aggregate_x]
  exact Eq.trans
    (relationRowsProductCongruence hdep.rows)
    hdep.dependency_square.symm

theorem finiteListDependencyGcdMinusFactor
    {N aggregateX aggregateY : Nat}
    (hdep : FiniteListDependency N aggregateX aggregateY)
    (hlo : 1 < Nat.gcd (aggregateX - aggregateY) N)
    (hhi : Nat.gcd (aggregateX - aggregateY) N < N) :
    NontrivialFactor N (Nat.gcd (aggregateX - aggregateY) N) := by
  exact squareCongruenceGcdMinusFactor
    (finiteListDependencySquareCongruence hdep) hlo hhi

theorem finiteListDependencyGcdPlusFactor
    {N aggregateX aggregateY : Nat}
    (hdep : FiniteListDependency N aggregateX aggregateY)
    (hlo : 1 < Nat.gcd (aggregateX + aggregateY) N)
    (hhi : Nat.gcd (aggregateX + aggregateY) N < N) :
    NontrivialFactor N (Nat.gcd (aggregateX + aggregateY) N) := by
  exact squareCongruenceGcdPlusFactor
    (finiteListDependencySquareCongruence hdep) hlo hhi

theorem finiteListDependencyGcdMinusTrivialOne
    {N aggregateX aggregateY : Nat}
    (_hdep : FiniteListDependency N aggregateX aggregateY)
    (htrivial : Nat.gcd (aggregateX - aggregateY) N = 1) :
    GcdBranch N (Nat.gcd (aggregateX - aggregateY) N) := by
  exact GcdBranch.trivialOne htrivial

theorem finiteListDependencyGcdMinusTrivialN
    {N aggregateX aggregateY : Nat}
    (_hdep : FiniteListDependency N aggregateX aggregateY)
    (htrivial : Nat.gcd (aggregateX - aggregateY) N = N) :
    GcdBranch N (Nat.gcd (aggregateX - aggregateY) N) := by
  exact GcdBranch.trivialN htrivial

theorem finiteListDependencyGcdPlusTrivialOne
    {N aggregateX aggregateY : Nat}
    (_hdep : FiniteListDependency N aggregateX aggregateY)
    (htrivial : Nat.gcd (aggregateX + aggregateY) N = 1) :
    GcdBranch N (Nat.gcd (aggregateX + aggregateY) N) := by
  exact GcdBranch.trivialOne htrivial

theorem finiteListDependencyGcdPlusTrivialN
    {N aggregateX aggregateY : Nat}
    (_hdep : FiniteListDependency N aggregateX aggregateY)
    (htrivial : Nat.gcd (aggregateX + aggregateY) N = N) :
    GcdBranch N (Nat.gcd (aggregateX + aggregateY) N) := by
  exact GcdBranch.trivialN htrivial

def toyThreeRows : List (SuppliedRelationRow 15) :=
  [⟨2, 4, by unfold RelationRow; decide⟩,
   ⟨2, 4, by unfold RelationRow; decide⟩,
   ⟨4, 1, by unfold RelationRow; decide⟩]

example :
    aggregateXProduct toyThreeRows = 16 := by
  decide

example :
    aggregateYProduct toyThreeRows = 16 := by
  decide

example :
    FiniteListDependency 15 16 4 := by
  exact ⟨toyThreeRows, by decide, by decide⟩

example :
    squareCongruence 15 16 4 := by
  exact finiteListDependencySquareCongruence
    (N := 15) (aggregateX := 16) (aggregateY := 4)
    (by exact ⟨toyThreeRows, by decide, by decide⟩)

example :
    NontrivialFactor 15 (Nat.gcd (16 - 4) 15) := by
  exact finiteListDependencyGcdMinusFactor
    (N := 15) (aggregateX := 16) (aggregateY := 4)
    (by exact ⟨toyThreeRows, by decide, by decide⟩)
    (by decide) (by decide)
