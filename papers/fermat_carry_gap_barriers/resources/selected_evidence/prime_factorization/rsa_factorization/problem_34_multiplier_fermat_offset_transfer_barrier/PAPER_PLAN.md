# Paper Plan

## Target Shape

A concise theorem-backed barrier explaining why public near-square multipliers require an exact factor-pair improvement, not just a visually smaller square gap.

## Core Claim

Checked W01 claim: for a supplied public multiplier `k`, Fermat on `kN` is
controlled by same-parity factor pairs of `kN`. Given an explicit pair encoded
by `kN = u*v`, `v = u + 2*B`, and midpoint `A = u+B`, the Lean certificate
checks `A*A = kN + B*B` and the scan offset `A - ceil_sqrt(kN)` under the
ceil-square-root witness. First success is checked in the explicit
no-earlier-square premise form.

## Baseline

P017 public multiplier no-improvement benchmark is the empirical baseline.
P025 balanced-gap Fermat lower-bound theorem and P028 supplied certificate
transfer theorem are adjacent closed routes; P034 should add only the
multiplier-specific offset boundary they do not spell out.

## Figure/Table/Theorem Plan

- Theorem: exact Fermat offset from a supplied same-parity factor pair of
  `kN`, checked with the first-success condition stated as an explicit
  no-earlier-square premise.
- CPU table: replay P017 retained multiplier rows. W01 records 240 rows,
  51 square/gcd rows, 70 verified `kN == 2 mod 4` skips, and zero
  near-square score, first-offset, gcd-branch, mod-4 disposition, or
  pair-explanation mismatches.
- Barrier statement: near-square scoring alone is a visual filter, not an
  offset-transfer guarantee.

## Reviewer Risks

- A theorem that only renames P025 or P028 should close the problem as
  redundant.
- CPU replay is finite P017 evidence; it is not an asymptotic RSA claim.
- Avoid hidden use of `p` or `q` for public multiplier selection. Factors may
  be used only to audit deterministic fixtures and gcd recovery.

## Next Thread To Tug

Closed by manager review 2026-05-22T06:09:52Z as ready to cite as a bounded
reusable barrier. Any follow-up is paper integration that cites W01 directly,
not a new public multiplier search or solver work order.
