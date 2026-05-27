import Std

/-!
P006-W02 periodic-transcript barrier for bounded adaptive Fermat filters.

The theorem is abstract over the observation alphabet.  If the observation
stream has period `M`, then the transcript made from the previous `t`
observations also has period `M` once the scan index is past warmup.  A decision
rule depending only on the current observation and that transcript is therefore
a fixed periodic predicate on the shifted scan beginning at `t`.

The last two theorems instantiate the P002-style complete-period count and
arbitrary-interval endpoint bound for that shifted induced predicate.
-/

def lastTranscript (obs : Nat -> α) (t a : Nat) : Fin t -> α :=
  fun i => obs (a - (i.val + 1))

def adaptiveDecision
    (obs : Nat -> α) (t : Nat) (rule : α -> (Fin t -> α) -> Bool) (a : Nat) :
    Bool :=
  rule (obs a) (lastTranscript obs t a)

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

theorem lastTranscript_periodic
    {obs : Nat -> α} {M t a : Nat}
    (hobs : forall n, obs (n + M) = obs n) (hwarm : t <= a) :
    lastTranscript obs t (a + M) = lastTranscript obs t a := by
  funext i
  unfold lastTranscript
  have hi : i.val + 1 <= a := by
    exact Nat.succ_le_of_lt (Nat.lt_of_lt_of_le i.isLt hwarm)
  have hshift : a + M - (i.val + 1) = (a - (i.val + 1)) + M := by
    omega
  rw [hshift, hobs]

theorem adaptiveDecision_periodic_after_warmup
    {obs : Nat -> α} {M t a : Nat} {rule : α -> (Fin t -> α) -> Bool}
    (hobs : forall n, obs (n + M) = obs n) (hwarm : t <= a) :
    adaptiveDecision obs t rule (a + M) = adaptiveDecision obs t rule a := by
  unfold adaptiveDecision
  rw [hobs]
  rw [lastTranscript_periodic (obs := obs) (M := M) (t := t) (a := a) hobs hwarm]

theorem periodic_add_mul
    {f : Nat -> β} {M : Nat} (h : forall n, f (n + M) = f n) :
    forall k r, f (k * M + r) = f r := by
  intro k
  induction k with
  | zero =>
      intro r
      simp
  | succ k ih =>
      intro r
      have hshift : (Nat.succ k) * M + r = (k * M + r) + M := by
        rw [Nat.succ_mul]
        ac_rfl
      rw [hshift, h, ih]

theorem adaptiveDecision_shifted_periodic
    {obs : Nat -> α} {M t : Nat} {rule : α -> (Fin t -> α) -> Bool}
    (hobs : forall n, obs (n + M) = obs n) :
    forall n,
      adaptiveDecision obs t rule (t + (n + M)) =
        adaptiveDecision obs t rule (t + n) := by
  intro n
  have hleft : t + (n + M) = (t + n) + M := by
    omega
  rw [hleft]
  exact adaptiveDecision_periodic_after_warmup
    (obs := obs) (rule := rule) (M := M) (t := t) (a := t + n) hobs
    (Nat.le_add_right t n)

theorem adaptiveDecision_shifted_fixedPredicate
    {obs : Nat -> α} {M t : Nat} {rule : α -> (Fin t -> α) -> Bool}
    (hobs : forall n, obs (n + M) = obs n) :
    let keep := fun n => adaptiveDecision obs t rule (t + n)
    let allowed := fun r => keep r
    forall k r, r < M -> keep (k * M + r) = allowed r := by
  intro keep allowed k r _hr
  exact periodic_add_mul
    (f := keep) (M := M)
    (adaptiveDecision_shifted_periodic
      (obs := obs) (rule := rule) (M := M) (t := t) hobs) k r

theorem fixedPredicate_eq_residue
    {keep allowed : Nat -> Bool} {M : Nat}
    (h : forall k r, r < M -> keep (k * M + r) = allowed r) (hM : 0 < M) :
    forall n, keep n = allowed (n % M) := by
  intro n
  have hdecomp : (n / M) * M + n % M = n := by
    simpa [Nat.mul_comm] using (Nat.div_add_mod n M)
  calc
    keep n = keep ((n / M) * M + n % M) := by rw [hdecomp]
    _ = allowed (n % M) := h (n / M) (n % M) (Nat.mod_lt n hM)

theorem fixedPredicate_interval_boundary_bound
    {keep allowed : Nat -> Bool} {M start len : Nat}
    (h : forall k r, r < M -> keep (k * M + r) = allowed r) (hM : 0 < M) :
    let completeContribution :=
      ((start + len) / M) * countResidues allowed M -
        (start / M) * countResidues allowed M
    let actual := countWindow keep start len
    actual <= completeContribution + 2 * M ∧
      completeContribution <= actual + 2 * M := by
  intro completeContribution actual
  have hres : forall n, keep n = allowed (n % M) :=
    fixedPredicate_eq_residue (keep := keep) (allowed := allowed) h hM
  have hcount :
      countWindow keep start len =
        countWindow (fun a => allowed (a % M)) start len := by
    apply countWindow_congr
    intro i _hi
    exact hres (start + i)
  have hbound :=
    residuePredicate_interval_boundary_bound
      (allowed := allowed) (M := M) (start := start) (len := len) hM
  change countWindow keep start len <= completeContribution + 2 * M ∧
    completeContribution <= countWindow keep start len + 2 * M
  rw [hcount]
  simpa [completeContribution, actual] using hbound

theorem adaptiveDecision_shifted_fullPeriods_count
    {obs : Nat -> α} {M t periods : Nat} {rule : α -> (Fin t -> α) -> Bool}
    (hobs : forall n, obs (n + M) = obs n) :
    let keep := fun n => adaptiveDecision obs t rule (t + n)
    let allowed := fun r => keep r
    countFullPeriods keep M periods = periods * countResidues allowed M := by
  intro keep allowed
  exact fixedPredicate_fullPeriods_count
    (keep := keep) (allowed := allowed) (M := M) (periods := periods)
    (adaptiveDecision_shifted_fixedPredicate
      (obs := obs) (rule := rule) (M := M) (t := t) hobs)

theorem adaptiveDecision_shifted_interval_boundary_bound
    {obs : Nat -> α} {M t start len : Nat}
    {rule : α -> (Fin t -> α) -> Bool} (hM : 0 < M)
    (hobs : forall n, obs (n + M) = obs n) :
    let keep := fun n => adaptiveDecision obs t rule (t + n)
    let allowed := fun r => keep r
    let completeContribution :=
      ((start + len) / M) * countResidues allowed M -
        (start / M) * countResidues allowed M
    let actual := countWindow keep start len
    actual <= completeContribution + 2 * M ∧
      completeContribution <= actual + 2 * M := by
  intro keep allowed completeContribution actual
  exact fixedPredicate_interval_boundary_bound
    (keep := keep) (allowed := allowed) (M := M) (start := start) (len := len)
    (adaptiveDecision_shifted_fixedPredicate
      (obs := obs) (rule := rule) (M := M) (t := t) hobs)
    hM
