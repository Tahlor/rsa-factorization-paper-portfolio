# Status

Current State: closed by manager review 2026-05-22T09:52:16Z as a completed
bounded supplied-mask minimality appendix gate. W01 completed as of
2026-05-22T09:36Z and W02 completed as of 2026-05-22T09:48Z. The route now has
a narrow supplied-mask minimality gate and a checked appendix boundary bridge
between P036's finite rank-threshold rows, P061's supplied finite-list
dependency kernel, and P011's gcd endpoint.

Latest Evidence: W01 produced
`workstreams/P073-W01-supplied-mask-minimality-gate/`. The CPU replay reports
zero expected-vs-observed mismatches for the P036/P014 `32-0` supplied mask
`[6, 8]` and the P036/P018 `32:0:uniform_residue_blake2b` supplied mask
`[0, 14, 23, 32]`. Both pass the stated finite validity and prefix-minimality
gate. The P014 row also verifies the nontrivial certificate
`2386591561 = 47609 * 50129`; the P018 row remains square-congruent but
gcd-trivial. A deterministic toy fixture is valid but rejected by minimality
because proper submask `[0, 1]` is already zero-parity. Lean checks the finite
predicate/example names recorded in `CLAIMS.yaml`.

Latest W02 Evidence: `workstreams/P073-W02-appendix-boundary-bridge/` packages
the W01 rows as a paper-facing table and boundary note. Lean checks
`minimality_boundary_bridge.lean`, including
`sideConditionPreservesMinusGcdEndpoint` and
`sideConditionPreservesPlusGcdEndpoint`, which state only that a supplied-mask
side condition can travel beside a supplied aggregate square-congruence
certificate and nontrivial gcd bounds without changing the P011-shaped endpoint.

Manager Decision: close P073. The success metric is met: Lean checks the finite
prefix-minimality predicate/fixtures, CPU replay reports zero mismatch on the
selected P036 masks, and W02 packages the result as a bounded appendix bridge.
No P073-W03 is issued because the remaining possible work would be editorial
polish or a broadened relation-generation/dependency-discovery route rather than
a narrow RSA-factorization solver task.

Blocker: none. The route is closed because the recorded success metric is met,
not because of an execution blocker.
