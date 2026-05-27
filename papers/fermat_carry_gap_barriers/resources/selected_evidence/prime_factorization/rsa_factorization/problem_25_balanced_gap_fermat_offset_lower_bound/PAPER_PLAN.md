# Paper Plan

## Target Shape

A small formal barrier note against overclaiming from bit-length balance or vague near-square intuition.

## Core Claim

Checked in W01: for RSA-style semiprime factors written `q = p + 2*g`, Fermat
midpoint `A = (p+q)/2`, and ceil-square-root start `s`, an explicit upper bound
`A <= B` plus `2*B*m <= g*g` implies `m <= A-s`. A checked upper-factor
corollary instantiates `A <= B` from `p <= q <= B`.

## Baseline

P009 supplies the checked explicit-gap identity and CPU scan witnesses. P013
supplies the checked positive-odd first-success/minimal-pair closure. P005 is
the finite direct-interval-enumeration baseline and guards against treating the
bound as a Coppersmith or practical factoring improvement.

## Figure/Table/Theorem Plan

- Theorem: standalone Lean statement `offset_lower_bound_from_half_gap` checked
  with no `sorry`, `admit`, `axiom`, or `unsafe` matches.
- Corollary: `offset_lower_bound_from_upper_factor_bound`, where `A <= B`
  follows from explicit factor bounds.
- Table: compact CPU fixtures over generated 32, 48, 64, and 80 total-bit odd
  semiprimes recording `p`, `q`, gap, `A`, `ceil_sqrt(N)`, actual offset,
  certified lower bound `m`, and exact first-success verification.

## Reviewer Risks

- The theorem may be too close to P013 unless it exposes a reusable
  gap/balance-to-offset inequality.
- Nat subtraction and ceil-square-root minimality need explicit side
  conditions rather than hidden arithmetic assumptions.
- CPU fixtures are examples only; they must not be presented as average-case
  RSA evidence or prime-gap evidence.

## Next Thread To Tug

None inside this closed P025 route. W01 produced the distinct gap/balance
lower-bound corollary, so the stop condition did not trigger. The route is
closed as a completed bounded formal barrier; downstream paper work should cite
the checked theorem names and fixture JSON rather than request another solver
turn here.

## Closure Note

Manager review 2026-05-22T03:52:58Z closed P025 because the theorem/table
success metric is met and no stronger RSA-specific solver task remains inside
the explicit finite claim boundary. Do not reopen this problem for
prime-distribution modeling, average-case RSA claims, practical factoring,
Coppersmith/lattice work, GNFS tuning, GPU/remote compute, paid APIs, or private
credentials.
