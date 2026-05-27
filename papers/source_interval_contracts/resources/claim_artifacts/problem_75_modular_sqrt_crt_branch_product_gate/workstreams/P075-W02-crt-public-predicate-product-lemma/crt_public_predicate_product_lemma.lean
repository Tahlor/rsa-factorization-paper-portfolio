/-
P075-W02 CRT product lemma for public modular-square-root predicates.

The reusable theorem is stated in an integer divisibility congruence form:
`PublicPredicateWitness N m r y` means `y^2` is congruent to `r^2 - N`
modulo the public modulus `m`.
-/

namespace P075W02

def IsSquareMod (M x : Nat) : Prop :=
  exists y : Nat, y < M /\ (y * y) % M = x % M

def PublicPredicate (N M r : Nat) : Prop :=
  IsSquareMod M ((r * r + M - (N % M)) % M)

def PublicPredicateWitness (N : Int) (m : Nat) (r y : Int) : Prop :=
  (m : Int) ∣ (r * r - N) - y * y

def DistinctModulo (m : Nat) (a b : Int) : Prop :=
  ¬ (m : Int) ∣ a - b

theorem int_ofNat_mul_dvd_of_coprime {m1 m2 : Nat} {z : Int}
    (hcop : Nat.Coprime m1 m2)
    (h1 : (m1 : Int) ∣ z)
    (h2 : (m2 : Int) ∣ z) :
    ((m1 * m2 : Nat) : Int) ∣ z := by
  rw [Int.ofNat_dvd_left] at h1
  rw [Int.ofNat_dvd_left] at h2
  rw [Int.ofNat_dvd_left]
  exact hcop.mul_dvd_of_dvd_of_dvd h1 h2

theorem square_sub_dvd_of_sub_dvd {m r r1 : Int}
    (h : m ∣ r - r1) :
    m ∣ r * r - r1 * r1 := by
  have hfac : m ∣ (r - r1) * (r + r1) :=
    Int.dvd_trans h (Int.dvd_mul_right (r - r1) (r + r1))
  have heq : (r - r1) * (r + r1) = r * r - r1 * r1 := by
    grind
  rw [heq] at hfac
  exact hfac

theorem public_predicate_witness_lift_component {N r y r1 y1 : Int} {m : Nat}
    (hpred : PublicPredicateWitness N m r1 y1)
    (hr : (m : Int) ∣ r - r1)
    (hy_sq : (m : Int) ∣ y * y - y1 * y1) :
    PublicPredicateWitness N m r y := by
  dsimp [PublicPredicateWitness] at hpred ⊢
  have hr2 : (m : Int) ∣ r * r - r1 * r1 :=
    square_sub_dvd_of_sub_dvd hr
  have hdiff_dvd :
      (m : Int) ∣ ((r * r - N) - y * y) - ((r1 * r1 - N) - y1 * y1) := by
    have heq :
        ((r * r - N) - y * y) - ((r1 * r1 - N) - y1 * y1) =
          (r * r - r1 * r1) - (y * y - y1 * y1) := by
      grind
    rw [heq]
    exact Int.dvd_sub hr2 hy_sq
  have hsum :
      (m : Int) ∣
        (((r * r - N) - y * y) - ((r1 * r1 - N) - y1 * y1)) +
        ((r1 * r1 - N) - y1 * y1) :=
    Int.dvd_add hdiff_dvd hpred
  have heq2 :
      (((r * r - N) - y * y) - ((r1 * r1 - N) - y1 * y1)) +
        ((r1 * r1 - N) - y1 * y1) =
      ((r * r - N) - y * y) := by
    grind
  rw [heq2] at hsum
  exact hsum

theorem public_predicate_product_of_crt_components
    {N r y r1 y1 r2 y2 : Int} {m1 m2 : Nat}
    (hcop : Nat.Coprime m1 m2)
    (hpred1 : PublicPredicateWitness N m1 r1 y1)
    (hpred2 : PublicPredicateWitness N m2 r2 y2)
    (hr1 : (m1 : Int) ∣ r - r1)
    (hr2 : (m2 : Int) ∣ r - r2)
    (hy1_sq : (m1 : Int) ∣ y * y - y1 * y1)
    (hy2_sq : (m2 : Int) ∣ y * y - y2 * y2) :
    PublicPredicateWitness N (m1 * m2) r y := by
  dsimp [PublicPredicateWitness] at *
  exact int_ofNat_mul_dvd_of_coprime hcop
    (public_predicate_witness_lift_component hpred1 hr1 hy1_sq)
    (public_predicate_witness_lift_component hpred2 hr2 hy2_sq)

theorem left_factor_dvd_product (m1 m2 : Nat) :
    (m1 : Int) ∣ ((m1 * m2 : Nat) : Int) := by
  exact Exists.intro (m2 : Int) (by grind)

theorem right_factor_dvd_product (m1 m2 : Nat) :
    (m2 : Int) ∣ ((m1 * m2 : Nat) : Int) := by
  exact Exists.intro (m1 : Int) (by grind)

theorem distinct_product_of_distinct_left {m1 m2 : Nat} {a b : Int}
    (h : DistinctModulo m1 a b) :
    DistinctModulo (m1 * m2) a b := by
  dsimp [DistinctModulo] at *
  intro hprod
  exact h (Int.dvd_trans (left_factor_dvd_product m1 m2) hprod)

theorem distinct_product_of_distinct_right {m1 m2 : Nat} {a b : Int}
    (h : DistinctModulo m2 a b) :
    DistinctModulo (m1 * m2) a b := by
  dsimp [DistinctModulo] at *
  intro hprod
  exact h (Int.dvd_trans (right_factor_dvd_product m1 m2) hprod)

theorem crt_product_residues_distinct_of_component_distinct
    {m1 m2 : Nat} {a b : Int}
    (_hcop : Nat.Coprime m1 m2)
    (_hm1_pos : 0 < m1)
    (_hm2_pos : 0 < m2)
    (hcomponent : DistinctModulo m1 a b \/ DistinctModulo m2 a b) :
    DistinctModulo (m1 * m2) a b := by
  cases hcomponent with
  | inl hleft => exact distinct_product_of_distinct_left hleft
  | inr hright => exact distinct_product_of_distinct_right hright

theorem w01_true_true_from_product_lemma :
    PublicPredicateWitness 3803090353 (256 * 243) 61753 624 :=
  @public_predicate_product_of_crt_components
    3803090353 61753 624 57 0 31 24 256 243
    (by native_decide : Nat.Coprime 256 243)
    (by
      dsimp [PublicPredicateWitness]
      exact Exists.intro (-14855809 : Int) (by native_decide))
    (by
      dsimp [PublicPredicateWitness]
      exact Exists.intro (-15650576 : Int) (by native_decide))
    (Exists.intro (241 : Int) (by native_decide))
    (Exists.intro (254 : Int) (by native_decide))
    (Exists.intro (1521 : Int) (by native_decide))
    (Exists.intro (1600 : Int) (by native_decide))

theorem w01_true_witness_from_product_lemma :
    PublicPredicateWitness 3803090353 (256 * 243) 13369 48 :=
  @public_predicate_product_of_crt_components
    3803090353 13369 48 57 0 4 33 256 243
    (by native_decide : Nat.Coprime 256 243)
    (by
      dsimp [PublicPredicateWitness]
      exact Exists.intro (-14855809 : Int) (by native_decide))
    (by
      dsimp [PublicPredicateWitness]
      exact Exists.intro (-15650582 : Int) (by native_decide))
    (Exists.intro (52 : Int) (by native_decide))
    (Exists.intro (55 : Int) (by native_decide))
    (Exists.intro (9 : Int) (by native_decide))
    (Exists.intro (5 : Int) (by native_decide))

theorem w01_witness_true_from_product_lemma :
    PublicPredicateWitness 3803090353 (256 * 243) 31 348 :=
  @public_predicate_product_of_crt_components
    3803090353 31 348 31 4 31 24 256 243
    (by native_decide : Nat.Coprime 256 243)
    (by
      dsimp [PublicPredicateWitness]
      exact Exists.intro (-14855818 : Int) (by native_decide))
    (by
      dsimp [PublicPredicateWitness]
      exact Exists.intro (-15650576 : Int) (by native_decide))
    (Exists.intro (0 : Int) (by native_decide))
    (Exists.intro (0 : Int) (by native_decide))
    (Exists.intro (473 : Int) (by native_decide))
    (Exists.intro (496 : Int) (by native_decide))

theorem w01_witness_witness_from_product_lemma :
    PublicPredicateWitness 3803090353 (256 * 243) 13855 924 :=
  @public_predicate_product_of_crt_components
    3803090353 13855 924 31 4 4 33 256 243
    (by native_decide : Nat.Coprime 256 243)
    (by
      dsimp [PublicPredicateWitness]
      exact Exists.intro (-14855818 : Int) (by native_decide))
    (by
      dsimp [PublicPredicateWitness]
      exact Exists.intro (-15650582 : Int) (by native_decide))
    (Exists.intro (54 : Int) (by native_decide))
    (Exists.intro (57 : Int) (by native_decide))
    (Exists.intro (3335 : Int) (by native_decide))
    (Exists.intro (3509 : Int) (by native_decide))

theorem w01_distinct_61753_13369_from_right_component :
    DistinctModulo (256 * 243) 61753 13369 :=
  crt_product_residues_distinct_of_component_distinct
    (by native_decide : Nat.Coprime 256 243)
    (by native_decide : 0 < 256)
    (by native_decide : 0 < 243)
    (Or.inr (by
      dsimp [DistinctModulo]
      native_decide))

theorem w01_four_product_witnesses_from_product_lemma :
    PublicPredicateWitness 3803090353 (256 * 243) 61753 624 /\
    PublicPredicateWitness 3803090353 (256 * 243) 13369 48 /\
    PublicPredicateWitness 3803090353 (256 * 243) 31 348 /\
    PublicPredicateWitness 3803090353 (256 * 243) 13855 924 /\
    DistinctModulo (256 * 243) 61753 13369 := by
  exact And.intro w01_true_true_from_product_lemma
    (And.intro w01_true_witness_from_product_lemma
      (And.intro w01_witness_true_from_product_lemma
        (And.intro w01_witness_witness_from_product_lemma
          w01_distinct_61753_13369_from_right_component)))

end P075W02
