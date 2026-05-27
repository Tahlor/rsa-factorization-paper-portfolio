# Dead-End Ledger

Record failed pivots, negative results, blockers, and whether each item is a
useful paper result or only an execution obstacle.

## 2026-05-21 manager review

- Not a dead end yet. No Problem 15 artifact has been run.
- Precluded duplication: do not spend this track on generic fixed residue
  predicates already covered by P002, or on truncated `p+q`, `phi(N)`, and
  `|p-q|` leakage already covered by P010.
- Stop condition to apply after P015-W01: if all discriminant residue and
  bit-window rows reduce to direct candidate enumeration with no sharper
  threshold and no proof-worthy ambiguity witness family, close the route
  rather than opening speculative work.

## 2026-05-21 P015-W01 worker result

- Not a route closure yet. P015-W01 produced exact-D recovery baselines and
  both fixed-sample and cross-sample ambiguity witnesses.
- The current rows do not justify a Coppersmith follow-up by themselves:
  reported 10x reductions are direct candidate-space restrictions under
  explicit `D` side information, not a separate small-root profile.
- Useful next pivot, if the manager keeps the route active: a narrow proof
  skeleton for exact discriminant recovery and residue/bit-window
  candidate-count ambiguity.

## 2026-05-21 manager proof-skeleton decision

- Route remains active for one bounded certificate step:
  `P015-W02-exact-d-proof-and-ambiguity-certificate`.
- Deprecated route: Coppersmith accounting from P015-W01 alone. Decision basis:
  no row records a small-root profile beyond direct exact-discriminant
  candidate enumeration under explicit `D` side information.
- Stop after W02 unless the certificate yields a claim-bounded finite theorem
  target worth formalizing; do not open broader residue sweeps.

## 2026-05-21 P015-W02 worker result

- Not an execution blocker. W02 completed a CPU-local certificate and
  Lean-ready theorem target.
- Useful negative boundary retained: W02 verifies direct exact-discriminant
  candidate-count semantics and finite ambiguity witnesses, not a Coppersmith
  profile, GNFS improvement, practical RSA break, or ordinary-RSA leakage
  mechanism.
- Manager stop decision remains: either open a narrow Lean formalization from
  the W02 theorem target, or close the route as a finite direct
  candidate-enumeration barrier.

## 2026-05-21 manager final-formalization decision

- Route remains active for exactly one final narrow Lean order:
  `P015-W03-exact-d-lean-formalization`.
- Decision basis: W02 produced a compact certificate and an explicit theorem
  target, so a local Lean check may usefully harden the exact-`D` recovery
  arithmetic without broadening the empirical route.
- Deprecated directions remain closed: Coppersmith accounting, GNFS tuning, new
  semiprime generation, larger residue/bit-window sweeps, and ordinary-RSA leak
  claims. The current evidence is direct exact-discriminant candidate
  enumeration under explicit side information.
- Stop condition after W03: close Problem 15 unless the worker produces a
  checked theorem or precise proof blocker that identifies a genuinely narrow
  formal follow-up.

## 2026-05-21 P015-W03 worker result

- Not an execution blocker. W03 produced a standalone Lean certificate for the
  exact-D recovery arithmetic and checked it locally with Lean 4.29.1.
- Useful boundary retained: the Lean theorem is certificate-side arithmetic for
  fixed `N` with explicit `D`, square, order, parity, and division hypotheses.
  It is not a source of ordinary-RSA leakage and does not strengthen the finite
  ambiguity catalogue beyond W02.
- Route closure basis: no proof blocker remains for the W03 exact-D recovery
  target, and the closed directions remain closed: Coppersmith accounting, GNFS
  tuning, new semiprime generation, broader residue/bit-window sweeps, and
  practical RSA-break claims.

## 2026-05-21 manager closure

- Route closed at 2026-05-21T23:13:30Z. The success metric is satisfied on the
  barrier side: W01 records the finite discriminant side-information catalogue,
  W02 independently verifies exact-D baselines, candidate counts, and compact
  ambiguity witnesses, and W03 Lean-checks exact-D recovery arithmetic.
- No narrow successor remains. Further work would either polish the manuscript
  without adding a solver step or widen into already closed directions:
  Coppersmith accounting, GNFS tuning, new semiprime generation, broader
  residue/bit-window sweeps, ordinary-RSA leakage claims, and practical
  RSA-break claims.
