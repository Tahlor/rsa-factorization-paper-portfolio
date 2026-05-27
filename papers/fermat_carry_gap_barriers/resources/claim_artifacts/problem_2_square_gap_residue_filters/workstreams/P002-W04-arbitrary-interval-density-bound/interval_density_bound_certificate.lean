import Std

/-!
P002-W04 arbitrary-interval density bound for fixed residue predicates.

This file extends the P002-W03 complete-period theorem to arbitrary scan
intervals.  For a fixed predicate `fun a => allowed (a % M)`, the survivor
count on `[start, start + len)` differs from the complete-period contribution
between the two endpoint prefixes by at most `2 * M`.

The result is only about fixed predicates determined by `a mod M`.  It does not
state a practical Fermat/RSA speed-up and does not cover adaptive or
non-residue square-gap methods.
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

theorem countWindow_le_len (keep : Nat -> Bool) (start len : Nat) :
    countWindow keep start len <= len := by
  induction len generalizing start with
  | zero =>
      simp [countWindow]
  | succ n ih =>
      unfold countWindow
      cases h : keep start
      · simp
        exact Nat.le_trans (ih (start + 1)) (Nat.le_succ n)
      · simp
        have htail := ih (start + 1)
        omega

theorem countWindow_split
    (keep : Nat -> Bool) (start left right : Nat) :
    countWindow keep start (left + right) =
      countWindow keep start left + countWindow keep (start + left) right := by
  induction left generalizing start with
  | zero =>
      simp [countWindow]
  | succ n ih =>
      rw [Nat.succ_add]
      unfold countWindow
      have htail :
          countWindow keep (start + 1) (n + right) =
            countWindow keep (start + 1) n +
              countWindow keep (start + (n + 1)) right := by
        have h := ih (start + 1)
        simpa [Nat.add_assoc, Nat.add_comm, Nat.add_left_comm] using h
      rw [htail]
      rw [Nat.add_assoc]
      cases right <;> rfl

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

theorem countFullPeriods_eq_countWindow
    (keep : Nat -> Bool) (M periods : Nat) :
    countFullPeriods keep M periods = countWindow keep 0 (periods * M) := by
  induction periods with
  | zero =>
      simp [countFullPeriods, countWindow]
  | succ k ih =>
      unfold countFullPeriods
      rw [ih]
      have hsplit :=
        countWindow_split keep 0 (k * M) M
      rw [Nat.succ_mul]
      simpa [Nat.zero_add, Nat.add_comm, Nat.add_left_comm, Nat.add_assoc]
        using hsplit.symm

theorem residuePredicate_prefix_decomposition
    {allowed : Nat -> Bool} {M n : Nat} :
    countWindow (fun a => allowed (a % M)) 0 n =
      (n / M) * countResidues allowed M +
        countWindow (fun a => allowed (a % M)) ((n / M) * M) (n % M) := by
  have hfull :=
    residuePredicate_fullPeriods_count
      (allowed := allowed) (M := M) (periods := n / M)
  have hfullWindow :=
    countFullPeriods_eq_countWindow
      (fun a => allowed (a % M)) M (n / M)
  have hsplit :=
    countWindow_split (fun a => allowed (a % M)) 0 ((n / M) * M) (n % M)
  have hlen : (n / M) * M + n % M = n := by
    simpa [Nat.mul_comm] using (Nat.div_add_mod n M)
  calc
    countWindow (fun a => allowed (a % M)) 0 n =
        countWindow (fun a => allowed (a % M)) 0 ((n / M) * M + n % M) := by
      rw [hlen]
    _ =
        countWindow (fun a => allowed (a % M)) 0 ((n / M) * M) +
          countWindow (fun a => allowed (a % M)) ((n / M) * M) (n % M) := by
      simpa [Nat.zero_add] using hsplit
    _ =
        (n / M) * countResidues allowed M +
          countWindow (fun a => allowed (a % M)) ((n / M) * M) (n % M) := by
      rw [← hfullWindow]
      rw [hfull]

theorem residuePredicate_interval_boundary_bound
    {allowed : Nat -> Bool} {M start len : Nat} (hM : 0 < M) :
    let completeContribution :=
      ((start + len) / M) * countResidues allowed M -
        (start / M) * countResidues allowed M
    let actual :=
      countWindow (fun a => allowed (a % M)) start len
    actual <= completeContribution + 2 * M ∧
      completeContribution <= actual + 2 * M := by
  intro completeContribution actual
  let keep := fun a => allowed (a % M)
  let beforeBase := (start / M) * countResidues allowed M
  let afterBase := ((start + len) / M) * countResidues allowed M
  let beforeTail := countWindow keep ((start / M) * M) (start % M)
  let afterTail :=
    countWindow keep (((start + len) / M) * M) ((start + len) % M)
  have hbefore :
      countWindow keep 0 start = beforeBase + beforeTail := by
    simpa [keep, beforeBase, beforeTail]
      using residuePredicate_prefix_decomposition
        (allowed := allowed) (M := M) (n := start)
  have hafter :
      countWindow keep 0 (start + len) = afterBase + afterTail := by
    simpa [keep, afterBase, afterTail]
      using residuePredicate_prefix_decomposition
        (allowed := allowed) (M := M) (n := start + len)
  have hsplit :
      countWindow keep 0 (start + len) =
        countWindow keep 0 start + countWindow keep start len := by
    simpa [keep, Nat.zero_add] using
      countWindow_split keep 0 start len
  have heq : beforeBase + beforeTail + actual = afterBase + afterTail := by
    rw [← hafter, hsplit, hbefore]
  have hbase : beforeBase <= afterBase := by
    have hdiv : start / M <= (start + len) / M := by
      exact Nat.div_le_div_right (Nat.le_add_right start len)
    exact Nat.mul_le_mul_right (countResidues allowed M) hdiv
  have hbeforeTail : beforeTail <= M := by
    have hlt : start % M < M := Nat.mod_lt start hM
    exact Nat.le_trans (countWindow_le_len keep ((start / M) * M) (start % M))
      (Nat.le_of_lt hlt)
  have hafterTail : afterTail <= M := by
    have hlt : (start + len) % M < M := Nat.mod_lt (start + len) hM
    exact Nat.le_trans
      (countWindow_le_len keep (((start + len) / M) * M) ((start + len) % M))
      (Nat.le_of_lt hlt)
  constructor
  · change actual <= (afterBase - beforeBase) + 2 * M
    omega
  · change afterBase - beforeBase <= actual + 2 * M
    omega
