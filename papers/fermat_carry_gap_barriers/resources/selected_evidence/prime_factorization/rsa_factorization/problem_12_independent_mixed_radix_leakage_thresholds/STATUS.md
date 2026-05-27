# Status

Current State: closed by manager review 2026-05-21T19:34:13Z. The route is a
checked, bounded mixed-radix leakage barrier/catalogue for explicit independent
side information on RSA-style semiprimes. It does not apply to ordinary RSA
without an external leakage channel.

Latest Review: 2026-05-21T18:43:50Z. Keep the problem active and queue exactly
one first artifact order, `P012-W01-independent-mixed-radix-threshold-catalogue`.
The route is admissible because P001/P007 identify independent odd-modulus
information as the missing source for gap-style systems, while P010 shows that
many symmetric leaks are only exact-leak candidate searches. P012 must therefore
measure whether the named independent sources give a threshold that beats direct
enumeration, or close as a leakage-source barrier.

Latest Worker Result: 2026-05-21T19:02:22Z. P012-W01 produced a deterministic
CPU-local threshold catalogue with 1,125 rows over 32, 48, 64, 80, and 96-bit
balanced semiprimes, three samples per bit size, odd moduli `3, 5, 17, 257,
65537`, and source types `gap_mod_m`, `sum_mod_m`, and `p_mod_m_control`. The
artifact records 836 exhaustive rows, 289 capped rows, and zero rows whose
accounting-only Coppersmith proxy justified a follow-up by the predeclared
at-least-10x gate.

Latest Manager Review: 2026-05-21T19:15:42Z. Keep P012 active for exactly one
follow-up proof-semantics order, `P012-W02-mixed-radix-residue-semantics-barrier`
(assigned to `problem_12_worker_1` at 2026-05-21T19:18:52Z). The order must
formalize the tested residue sources as CRT candidate classes and decide whether
W01 supports a bounded barrier statement. No Coppersmith/lattice work is
supported by W01 because the predeclared at-least-10x gate has zero qualifying
rows.

Latest Worker Result: 2026-05-21T19:30:00Z. P012-W02 derived the W01 residue
semantics and checked them against the W01 JSON. For unit residues `r mod m`,
`gap_mod_m` satisfies `r^2 + leak*r - N = 0 mod m`, `sum_mod_m` satisfies
`r^2 - leak*r + N = 0 mod m`, and `p_mod_m_control` is direct precision in
`p mod m`. The verifier recomputed source leaks, allowed residues, CRT classes
modulo `2^k*m`, and candidate-space counts for all 1,125 W01 rows with zero
mismatches.

Manager Decision: close P012. P012-W01 found zero rows meeting the predeclared
at-least-10x Coppersmith follow-up gate, and P012-W02 showed that every tested
source in W01 reduces to finite CRT candidate classes for `p`. No P012-W03 is
opened because a successor would need a distinct, non-speculative
RSA-factorization mechanism outside W01/W02; speculative Coppersmith, lattice,
ordinary-RSA leakage, GPU, remote-compute, or GNFS work is not justified.

Blocker: none recorded.
