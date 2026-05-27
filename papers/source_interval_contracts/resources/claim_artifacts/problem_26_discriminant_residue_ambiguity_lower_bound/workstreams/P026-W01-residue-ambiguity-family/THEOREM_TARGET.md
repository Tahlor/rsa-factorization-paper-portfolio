# Lean-Ready Theorem Target: Residue Candidate Ambiguity

## Verified Family

The W01 verifier selects the modulus family `M = 16` from the P015 residue
catalogue. It verifies 15 rows across bit sizes `32`, `48`, `64`, `80`, and
`96`. For each selected row, the verifier recomputes

`#{d in [L,H] : d % M = r}`

from the recorded `candidate_d_bounds`, modulus, and residue, checks that the
count equals the source `candidate_space_size`, and records at least two
candidate `D` values satisfying the same interval and residue predicate.

This target is deliberately about candidate discriminants only. It does not
claim that residue side information is available from ordinary RSA moduli, that
`D mod M` factors RSA moduli, or that the recorded candidate values are multiple
valid factor-pair discriminants.

## Natural-Number Statement

Let

`ResidueCandidates(L,H,M,r) = {d : Nat | L <= d and d <= H and d % M = r}`.

Reusable target:

```lean
def residueCandidates (L H M r : Nat) : Finset Nat :=
  (Finset.Icc L H).filter (fun d => d % M = r)

theorem residueCandidates_nonSingleton_of_card_ge_two
    {L H M r : Nat}
    (hM : 0 < M)
    (hr : r < M)
    (hcard : 2 <= (residueCandidates L H M r).card) :
    ∃ d1 ∈ residueCandidates L H M r,
      ∃ d2 ∈ residueCandidates L H M r,
        d1 ≠ d2 := by
  -- Finset cardinality witness extraction.
  sorry
```

Equivalent witness-form target, often simpler for a first formalization:

```lean
theorem residueCandidates_nonSingleton_of_two_witnesses
    {L H M r d1 d2 : Nat}
    (hM : 0 < M)
    (hr : r < M)
    (hd1L : L <= d1) (hd1H : d1 <= H) (hd1r : d1 % M = r)
    (hd2L : L <= d2) (hd2H : d2 <= H) (hd2r : d2 % M = r)
    (hne : d1 ≠ d2) :
    ∃ a b : Nat,
      L <= a ∧ a <= H ∧ a % M = r ∧
      L <= b ∧ b <= H ∧ b % M = r ∧
      a ≠ b := by
  exact ⟨d1, d2, hd1L, hd1H, hd1r, hd2L, hd2H, hd2r, hne⟩
```

## Tie To Balanced Semiprime Search Intervals

For every selected P015 row, `[L,H]` is the recorded
`candidate_d_bounds` interval for a balanced semiprime sample. The W01 witness
artifact records `N`, the exact source `D`, `[L,H]`, `M = 16`, residue `r`,
the recomputed congruence count, and two candidate `D` values. These rows
instantiate the theorem hypotheses by direct CPU verification:

- `L <= H` is true for all selected source intervals.
- `M > 0` and `r < M` are true for all selected residue predicates.
- The selected interval contains at least two values congruent to `r` modulo
  `M`; the minimum recomputed count is `67,104,768`.

The paper-level conclusion supported by this target is only that explicit
residue side information `D mod 16 = r`, together with the named candidate
interval, leaves a non-singleton candidate-discriminant set.
