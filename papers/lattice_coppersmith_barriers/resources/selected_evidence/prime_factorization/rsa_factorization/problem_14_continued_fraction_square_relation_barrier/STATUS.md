# Status

Current State: closed by manager review 2026-05-21T23:24:59Z. The bounded
continued-fraction/CFRAC route met its toy-grid relation-yield and certificate
appendix goal. No new solver work order is open.

Latest Assessment: W05 extracted the compact manuscript appendix from existing
W02/W03/W04 artifacts and validated the corrected W04 certificates. The
machine-readable summary reports `status=passed`, `mismatch_count=0`, and
`19772` validated corrected certificates. The appendix keeps W03-certified
relation-yield evidence separate from W04 corrected factor-recovery evidence
and lists one auditable certificate sample per bit size plus the four W02
compact recovery dispositions.

Supporting chain: W03 verified the W02 declared parameters, regenerated public
moduli, continued-fraction recurrence, smooth signed residual counts,
dependency counts, aggregate relation-yield rows, and adjacent-bit 3x gate.
W04 preserved those W02/W03-certified row fields with zero drift. The verified
aggregate relation yields remain 16325.500, 2756.000, 556.500, and 234.500
relations per 100k convergents at 32, 40, 48, and 56 bits, respectively. Using
the corrected no-denominator `y` construction, W04 emitted 19772
square-congruence-valid nontrivial-gcd certificates on the deterministic toy
grid. Two of the four W02 compact recovery samples are repairable by replacing
`y`; two are square congruences under the corrected formula but yield only
trivial gcds and remain excluded.

Baseline Gate: P003-W02 aggregate relation yields were 9.670, 1.128, 0.174,
and 0.000 relations per 100k candidates at 32, 40, 48, and 56 bits. P004-W01
aggregate yields were 6.922, 0.675, 0.169, and 0.000 rel/100k at the same bit
sizes. W03 confirms W02 clears the predeclared at-least-3x improvement gate over the
stricter local baseline at adjacent pairs 32-40, 40-48, and 48-56. Any factor
claim based on the compact W02 recovery samples is not certified.

Manager Closure 2026-05-21T23:24:59Z:

- Close Problem 14 as a bounded positive continuation and appendix route.
- The supported paper line is limited to the deterministic W02 32-56 bit
  toy grid with seed `20260521`, two samples per bit size, factor-base bound
  `97`, and `100000` convergents per sample.
- Do not issue another solver work order. Larger semiprime sweeps, GNFS,
  lattice/Coppersmith pivots, hidden-factor parameter selection, Lean work,
  asymptotic claims, and practical RSA-breaking claims remain unsupported.

Next Action: none inside problem_14. Let the scheduler/researcher backlog
refill the active slot.

Blocker: none. The route is closed, not blocked.
