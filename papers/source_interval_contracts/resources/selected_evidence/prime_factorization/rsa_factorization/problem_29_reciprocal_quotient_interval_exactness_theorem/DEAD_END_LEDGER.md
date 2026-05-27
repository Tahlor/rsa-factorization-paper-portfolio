# Dead-End Ledger

Record failed pivots, negative results, blockers, and whether each item is a
useful paper result or only an execution obstacle.

## 2026-05-22T04:09:40Z

No W01 dead end. Lean checking and the P019 reciprocal-floor replay both
passed. The only remaining boundary is scope: quotient-template exactness is
not promoted and would require a separate work order.

## 2026-05-22T04:14:53Z

No new dead end. Manager decision: W01 is not exhausted because the P019
quotient family has a concrete square-endpoint theorem shape and 396 matching
rows. Exactly one quotient follow-up, W02, is queued. If W02 cannot produce a
checked reusable theorem or precise CPU replay boundary, the route should close
instead of expanding beyond explicit leakage interval exactness.

## 2026-05-22T04:16:09Z

W02 produced useful bounded progress and one precise formalization blocker.
Lean checks the quotient-square floor equivalence up to product endpoints
`p * p`, and CPU replay of all 396 matching P019 quotient rows reports zero
mismatches. The final square-root endpoint theorem is not Lean-checked because
local Lean 4.29.1 with `Std` does not expose `Nat.sqrt`. This is a narrow proof
engineering blocker, not evidence for a broader factoring line. The route
should either close as a bounded interval-exactness note after manager review
or receive only a targeted square-root-API formalization task.

## 2026-05-22T04:28:40Z

Manager decision: close P029 as a bounded interval-exactness note. The success
metric is met by W01: Lean checks the reciprocal endpoint theorem and the CPU
replay covers all 396 matching P019 rows with zero mismatches. W02 adds useful
bounded quotient evidence: Lean checks product endpoint bounds and CPU replay
covers all 396 matching quotient rows with zero mismatches. The final
square-root endpoint theorem remains blocked by the local Lean `Std` API
lacking `Nat.sqrt`; this is recorded as a closed formalization blocker rather
than a new active work order. No Coppersmith, lattice, ordinary-RSA leakage,
practical-break, GPU, remote-compute, paid-API, or private-credential follow-up
is supported.
