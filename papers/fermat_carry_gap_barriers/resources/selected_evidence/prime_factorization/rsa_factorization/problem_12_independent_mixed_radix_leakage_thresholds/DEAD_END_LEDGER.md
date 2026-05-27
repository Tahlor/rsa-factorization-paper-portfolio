# Dead-End Ledger

Record failed pivots, negative results, blockers, and whether each item is a
useful paper result or only an execution obstacle.

## 2026-05-21 P012-W01 Mixed-Radix Follow-Up Gate

P012-W01 tested explicit `gap_mod_m` and `sum_mod_m` residues plus the
factor-equivalent `p_mod_m_control` baseline on 32-96 bit balanced semiprime
samples. The accounting-only Coppersmith proxy produced zero rows meeting the
predeclared at-least-10x advantage over exact direct enumeration.

This is useful negative evidence for the first P012 route. It is not an
execution blocker and not an asymptotic impossibility proof.

Manager decision on 2026-05-21T19:15:42Z: do not open Coppersmith or lattice
follow-up work from P012-W01. The only remaining useful route is a narrow
proof-semantics/barrier note for the tested residue sources; if that fails to
sharpen the claim, P012 should close as an empirical leakage catalogue.

## 2026-05-21 P012-W02 Mixed-Radix Semantics Barrier

P012-W02 derived the exact W01 residue semantics and reproduced all 1,125 W01
rows with zero mismatches. The checked semantics show that `gap_mod_m` and
`sum_mod_m` leaks define finite unit-residue sets modulo `m`, and that those
residues combine with `p mod 2^k` by CRT into direct candidate classes modulo
`2^k*m`. The `p_mod_m_control` rows are direct precision in `p mod m`.

This is useful negative evidence and a bounded paper result: W01/W02 support a
checked mixed-radix leakage barrier/catalogue for the tested grid. It is not an
execution blocker, not an asymptotic impossibility proof, and not a reason to
open speculative lattice work.

Manager decision on 2026-05-21T19:34:13Z: close P012. The route's stop
condition is met for the tested grid because every useful parameter either
remains direct candidate enumeration/search-cost accounting or direct precision
in `p`; W01/W02 identify no non-factor-equivalent threshold requiring a
Coppersmith, lattice, or Lean follow-up order.
