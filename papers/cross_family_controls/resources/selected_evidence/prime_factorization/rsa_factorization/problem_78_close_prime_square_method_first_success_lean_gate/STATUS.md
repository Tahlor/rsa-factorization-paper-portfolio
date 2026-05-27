# Status

Current State: closed by manager synthesis 2026-05-22T11:13:42Z after W01 met
the recorded success metric. The checked worker artifact exists under
`workstreams/P078-W01-close-prime-first-success-lean-replay/`. P078 is a
completed formalization/finite-replay gate for the P055 close-prime
square-method recurrence, not a new close-prime factoring method.

Completed Work Order: `P078-W01-close-prime-first-success-lean-replay`.

Latest Evidence Assessment: P078-W01 checked the standalone Lean theorem
`p078_recurrence_first_success_from_fermat_first_success` with `import Std`
only and no placeholder/unsafe-token matches. Under explicit ceil-square-root,
square-gap, and finite no-earlier-square-gap hypotheses, it proves that
`D_k = (ceil_sqrt(N) + k)^2 - N` first succeeds at the Fermat offset. The file
also checks `p078_recurrence_first_success_from_p013_shape`, which packages
the same recurrence-specific statement from a P013-style hypothesis shape.

CPU Replay: the P078-local replay covered all five P055 deterministic
close-prime toy-family rows and reported zero mismatches against the source
P055 recurrence fields: `ceil_sqrt_N`, `fermat_offset`,
`recurrence_candidates`, `certificate_ok`, `recurrence_decision`, and
`strict_reduction_over_fermat`.

Manager Closure 2026-05-22T11:13:42Z: no P078-W02 is opened. A follow-up would
only repackage the same recurrence bridge/replay result or widen into
unsupported practical RSA breakage, average-case RSA behavior, public
close-prime detection, prime-distribution claims, Coppersmith/lattice/GNFS
work, GPU, remote compute, paid APIs, private credentials, or benchmark scope.

Next Action: none inside problem_78. Let the scheduler/researcher backlog
refill the active slot.

Blocker: none. The route is closed because the first artifact succeeded and no
additional claim-bounded solver work remains.
