# Status

Current State: closed by manager review 2026-05-22T06:09:52Z as a bounded
reusable supplied-multiplier Fermat offset barrier. P034 met its success metric
with a checked Lean certificate and a zero-mismatch replay of all retained P017
public multiplier rows.

Evidence Reviewed: P017 closed as a bounded public near-square multiplier
negative benchmark. Its W01 artifact tested `dense_range`, `b_smooth`, and
`square_neighborhood` public multipliers with `k <= 4096` on deterministic
32, 40, 48, 56, and 64 bit RSA-style semiprime samples. Some retained
multipliers made `kN` visually closer to a square, but no row cleared the
10x fewer-offsets plus gcd-recovered-factor gate. P025 already supplies a
balanced-gap Fermat lower-bound theorem, and P028 already supplies a
certificate-transfer theorem for supplied `kN` square congruences.

Manager Decision 2026-05-22T05:53:30Z: keep P034 active for exactly the
missing multiplier-specific offset boundary. The route is not exhausted
because P017 did not explain, theorem-first, which factor pair of `kN` Fermat
actually sees after a public multiplier is supplied. Do not reopen public
multiplier search or claim an improvement mechanism.

Completed Work Order: `P034-W01-factor-pair-offset-transfer`.

W01 Result 2026-05-22T06:18:00Z: `factor_pair_offset_transfer.lean`
checks locally and proves the supplied factor-pair midpoint identity, the
offset row `A - s`, and a first-success theorem with an explicit
no-earlier-square premise. `replay_p017_multiplier_offsets.py --write-json`
replayed all 240 retained P017 rows with zero near-square score, first-offset,
gcd-branch, mod-4 disposition, or factor-pair explanation mismatches. Counts:
51 square-found/gcd-recovery rows, 70 `kN == 2 mod 4` no-square skips, and no
first mismatch.

Open Work Order: none. `P034-W01-factor-pair-offset-transfer` is complete, and
no P034-W02 is opened.

Manager Closure 2026-05-22T06:09:52Z: close P034 as the intended reusable
multiplier-offset barrier. W01 is not merely a P025/P028 restatement: P025
supplies balanced-gap lower bounds and P028 supplies square-congruence transfer,
while P034 ties a supplied public multiplier target `kN` to the exact
same-parity factor-pair midpoint, scan offset, first-success premise, and P017
row replay. Let the scheduler/researcher backlog refill the active slot.

Blocker: none recorded. The quantified minimum-over-all-same-parity-pairs
variant was not needed for W01 because the checked first-success theorem uses
the explicit no-earlier-square premise allowed by the work order.
