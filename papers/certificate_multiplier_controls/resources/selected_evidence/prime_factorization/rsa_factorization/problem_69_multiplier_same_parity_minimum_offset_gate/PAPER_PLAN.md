# Paper Plan

## Target Shape

A theorem-backed barrier explaining exactly what supplied multipliers can
certify about Fermat offsets and what remains hidden-factor-dependent.

## Core Claim

W01 supports the claim that for a positive supplied target `T = kN`, Fermat's
first square row from a ceil-square-root witness is controlled by the minimum
midpoint among same-parity factor pairs of `T`, not by public near-square
appearance alone. The checked theorem is
`first_success_from_minimum_same_parity_midpoint`; the retained fixture replay
reports zero mismatches against P034's stored first offsets.

## Baseline

P034 is the direct baseline: it proves explicit same-parity factor-pair offset
transfer and first success under a `NoEarlierFermatSquare` premise, with
zero-mismatch replay over 240 retained P017 rows. P017 is the public multiplier
negative benchmark. P025 supplies the adjacent balanced-gap Fermat lower-bound
theorem.

## Figure/Table/Theorem Plan

- Lean theorem table: cite `square_gap_row_same_parity_factor_pair`,
  `no_earlier_square_from_minimum_same_parity_midpoint`, and
  `first_success_from_minimum_same_parity_midpoint`.
- CPU table: retained P017/P034 rows classified as 51 square-found rows, 70
  `kN == 2 mod 4` no-square skips, and 119 scan-cap-exhausted rows. The
  square-found rows have zero mismatch between stored first offset and computed
  minimum same-parity-pair offset.
- The paper table should emphasize the hidden-factor-dependent nature of
  enumerating all same-parity factor pairs.

## Reviewer Risks

- A same-parity minimum theorem is a certificate/barrier, not a method for
  finding useful public multipliers.
- CPU replay may use generated or retained factor data to audit finite rows;
  that must remain fixture evidence and not a public-`N` factoring claim.
- If the theorem only restates P034's no-earlier-square premise, P069 should
  close as duplicate packaging rather than continue.

## Closure Packaging

P069 is closed as completed reusable barrier evidence. The next paper action,
outside solver scheduling, is to package P069 beside P034 as the minimum
same-parity midpoint theorem and retained-fixture audit. Do not open another
multiplier-search work order from this result.
