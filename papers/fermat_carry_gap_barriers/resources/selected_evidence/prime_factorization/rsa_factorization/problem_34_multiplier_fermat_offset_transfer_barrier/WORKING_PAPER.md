# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Work-In-Progress Thesis

Public near-square multipliers should be judged by the first same-parity
factor pair of `kN` that Fermat can expose and by whether its gcd branches
recover a nontrivial factor of `N`, not by the score
`ceil(sqrt(kN))^2 - kN` alone. W01 checked this exact offset-transfer
statement for supplied factor pairs and replayed the retained P017 rows.

## W01 Checked Boundary

The W01 certificate checks the supplied factor-pair offset transfer in Lean.
For an explicit same-parity factor pair of a supplied target `T = kN`, encoded
as `T = u*v`, `v = u + 2*B`, and midpoint `A = u+B`, theorem
`factor_pair_midpoint_square_gap` proves `A*A = T + B*B`. Theorem
`supplied_pair_offset_square_gap` proves that, when the Fermat scan starts at
a ceil-square-root witness `s` with `s <= A`, the row appears at offset
`A - s`. Theorem `first_success_from_no_earlier_square` gives first success
under an explicit no-earlier-square premise.

The replay artifact covers the retained P017 rows without opening a new
multiplier search. It recomputes 240 rows with zero near-square score,
first-offset, gcd-branch, mod-4 disposition, or factor-pair explanation
mismatches. The compact table includes 51 square/gcd rows and 70 verified
`kN == 2 mod 4` no-square skips. These are finite fixture claims only.

## Manager Closure Note

P034 is closed as of 2026-05-22T06:09:52Z. The checked contribution is the
multiplier-specific offset boundary for supplied `kN` targets: a visually small
`ceil(sqrt(kN))^2 - kN` score is not itself an improvement certificate; the
relevant object is the first same-parity factor-pair midpoint that Fermat can
expose and whether its gcd branches recover a nontrivial factor of `N`. This is
adjacent to, but not a restatement of, P025 balanced-gap lower bounds or P028
supplied square-congruence transfer.
