# Status

Current State: closed by manager review 2026-05-21T19:23:43Z. The success
metric is met: the route has checked Lean certificates for both the
minimal-midpoint odd factor-pair reduction and the positive-odd closure that
removes the explicit P013-W01 side-condition hypothesis, plus the CPU-local
toy-semiprime fixture required by `PROBLEM.yaml`.

Prior Artifact Assessment: `workstreams/P013-W01-minimal-pair-fermat-certificate/`
contains a placeholder-free Lean file and deterministic CPU fixture. The checked Lean
theorem `first_success_from_minimal_odd_factor_pair` derives the P009
`FermatFirstSuccessTarget` from a minimal eligible odd factor-pair midpoint plus
explicit finite side conditions for induced pairs `(a - b, a + b)`. The fixture
validates the divisor-pair midpoint identity for generated known odd semiprimes
at 32, 48, 64, and 80 bits.

Latest Artifact Assessment: `workstreams/P013-W02-odd-positive-side-condition-closure/`
contains a standalone Lean file that checks
`square_gap_side_conditions_of_odd_positive_N` and
`first_success_from_minimal_odd_factor_pair_of_odd_positive_N`. These theorems
prove that `0 < N` and `N % 2 = 1` close the finite side conditions for any
square-gap witness `a * a = N + b * b`, then derive the strengthened
first-success target from the P013-W01 reduction.

Manager Decision: close P013 as a completed finite Fermat-barrier certificate.
No P013-W03 is opened because the remaining useful work is downstream use of
the checked appendix theorem, not another solver-local theorem or experiment.
Do not widen this into a practical RSA-break, prime-distribution, asymptotic
factoring, remote-compute, or GNFS-tuning claim.

Blocker: none. The route is closed because the recorded success metric is met
and no evidence-backed successor mechanism remains inside the P013 claim
boundary.
