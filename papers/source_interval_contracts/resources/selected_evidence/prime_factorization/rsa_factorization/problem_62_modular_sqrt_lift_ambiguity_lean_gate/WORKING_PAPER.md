# Working Paper

This draft is claim-bounded by P062-W01's checked finite evidence.

## Current Framing

P016 closed the positive modular square-root lift branch-collapse route for its
bounded grid: no generated final row beat the fixed-predicate density baseline
by the required gate. Its W02 certificate nevertheless gives a finite formal
target: every final row has a true midpoint residue and a distinct allowed
witness residue for the public predicate `r^2 - N is a square modulo M`.

P062 should turn that target into a reusable source gate. The desired theorem
shape is not "we know the factors"; it is "this public residue predicate is
non-singleton on named RSA-style rows." Midpoint/factor context belongs in the
CPU replay note and citation to P016, not in an overbroad factoring claim.

## Checked W01 Evidence

`P062-W01-final-row-ambiguity-lean-gate` produced a checked Lean file and CPU
fixture replay. The public Lean predicate is stated over `N`, `M`, and residues:
`PublicPredicate N M r` means `r^2 - N` is a square modulo `M`, encoded by a
bounded natural square witness.

The smallest-row checked theorem is
`P062W01.row_00_pow2_to_2_pow_8_bits32_sample0_public_predicate_nonunique`,
showing both `57` and `31` satisfy `PublicPredicate 3803090353 256` and are
distinct modulo `256`. The generated Lean file also checks theorem-shaped
examples for all 30 named P016-W02 rows. The CPU replay records 30 rows, five
modulus families, the six-entry bit-size/sample grid, all verification flags
true, and zero fixture mismatches.

This remains a finite source gate only. It does not claim factor recovery,
practical RSA breakage, asymptotic speedup, hidden leakage, Coppersmith
applicability, or validity beyond the named P016-W02 certificate rows.

## Manager Disposition

Manager review on 2026-05-22T08:23:01Z closed P062 as a completed finite Lean
source gate. The active route should not spawn new modulus search or a broader
lift proposal. A bounded paper note can cite the checked W01 theorem shape and
CPU replay as formalization evidence for the named rows.
