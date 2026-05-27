/-!
P002-W03 fixed-predicate period-density baseline.

This file proves a narrow counting theorem for full periods.  If a scan keeps
exactly those offsets whose residue `a % M` is accepted by a fixed Boolean
predicate `allowed`, then the number of kept offsets in `periods` complete
periods is exactly

  periods * (number of accepted residues in one period).

The theorem is generic.  It does not state that a square-gap residue filter
accelerates Fermat search, and it does not rule out adaptive or non-residue
filters.
-/

def countWindow (keep : Nat -> Bool) (start len : Nat) : Nat :=
  match len with
  | 0 => 0
  | n + 1 => (if keep start then 1 else 0) + countWindow keep (start + 1) n

def countResidues (allowed : Nat -> Bool) (M : Nat) : Nat :=
  countWindow allowed 0 M

def countFullPeriods (keep : Nat -> Bool) (M periods : Nat) : Nat :=
  match periods with
  | 0 => 0
  | k + 1 => countFullPeriods keep M k + countWindow keep (k * M) M

theorem countWindow_congr
    {p q : Nat -> Bool} {startP startQ len : Nat}
    (h : forall i, i < len -> p (startP + i) = q (startQ + i)) :
    countWindow p startP len = countWindow q startQ len := by
  induction len generalizing startP startQ with
  | zero =>
      rfl
  | succ n ih =>
      unfold countWindow
      have h0 : p startP = q startQ := by
        simpa using h 0 (Nat.zero_lt_succ n)
      have htail :
          forall i, i < n -> p ((startP + 1) + i) = q ((startQ + 1) + i) := by
        intro i hi
        have hs : i + 1 < n + 1 := Nat.succ_lt_succ hi
        have hnext := h (i + 1) hs
        simpa [Nat.add_assoc, Nat.add_comm, Nat.add_left_comm] using hnext
      rw [h0, ih htail]

theorem fixedPredicate_fullPeriods_count
    {keep allowed : Nat -> Bool} {M periods : Nat}
    (h : forall k r, r < M -> keep (k * M + r) = allowed r) :
    countFullPeriods keep M periods = periods * countResidues allowed M := by
  induction periods with
  | zero =>
      simp [countFullPeriods]
  | succ k ih =>
      unfold countFullPeriods
      rw [ih]
      have block : countWindow keep (k * M) M = countResidues allowed M := by
        unfold countResidues
        apply countWindow_congr
        intro i hi
        simpa [Nat.zero_add] using h k i hi
      rw [block]
      rw [Nat.succ_mul]

theorem residuePredicate_fullPeriods_count
    {allowed : Nat -> Bool} {M periods : Nat} :
    countFullPeriods (fun a => allowed (a % M)) M periods =
      periods * countResidues allowed M := by
  apply fixedPredicate_fullPeriods_count
  intro k r hr
  have hmod : (k * M + r) % M = r := by
    have hbase := Nat.add_mul_mod_self_left r M k
    rw [Nat.mul_comm, Nat.add_comm]
    rw [hbase]
    exact Nat.mod_eq_of_lt hr
  simp [hmod]
