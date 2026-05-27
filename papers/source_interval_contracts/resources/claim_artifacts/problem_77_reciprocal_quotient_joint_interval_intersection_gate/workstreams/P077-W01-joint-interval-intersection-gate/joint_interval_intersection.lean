import Std

namespace P077

def inClosedInterval (lo hi x : Nat) : Prop :=
  lo <= x ∧ x <= hi

theorem joint_interval_membership_implies_sources
    (lo1 hi1 lo2 hi2 x : Nat)
    (h : inClosedInterval (max lo1 lo2) (min hi1 hi2) x) :
    inClosedInterval lo1 hi1 x ∧ inClosedInterval lo2 hi2 x := by
  unfold inClosedInterval at *
  omega

theorem source_memberships_imply_joint_interval_membership
    (lo1 hi1 lo2 hi2 x : Nat)
    (h1 : inClosedInterval lo1 hi1 x)
    (h2 : inClosedInterval lo2 hi2 x) :
    inClosedInterval (max lo1 lo2) (min hi1 hi2) x := by
  unfold inClosedInterval at *
  omega

theorem joint_interval_membership_iff_sources
    (lo1 hi1 lo2 hi2 x : Nat) :
    inClosedInterval (max lo1 lo2) (min hi1 hi2) x ↔
      inClosedInterval lo1 hi1 x ∧ inClosedInterval lo2 hi2 x := by
  constructor
  · exact joint_interval_membership_implies_sources lo1 hi1 lo2 hi2 x
  · intro h
    exact source_memberships_imply_joint_interval_membership lo1 hi1 lo2 hi2 x h.1 h.2

end P077
