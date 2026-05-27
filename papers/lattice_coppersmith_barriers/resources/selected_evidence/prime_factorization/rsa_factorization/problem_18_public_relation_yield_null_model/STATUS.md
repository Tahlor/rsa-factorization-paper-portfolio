# Status

Current State: closed by manager review 2026-05-21T23:27:35Z as a completed
reusable finite public relation-yield gate. W01 and W02 are both complete, and
no new solver work order is open.

Completed Work Order: `P018-W01-public-relation-yield-null-model`.
Completed Work Order: `P018-W02-finite-gate-spec-and-verifier`.

Strongest supported claim: for the named finite W01 parameters, P018 defines a
reproducible public-N-only relation-yield null model. The default run covers
32, 40, 48, and 56 bit deterministic semiprime samples, two samples per bit
size, three public candidate distributions, candidate budget 20,000 per row,
and factor-base bound 257. Aggregate relation yields are 1324.166667, 125.833333,
125.000000, and 21.666667 relations per 100k candidates at 32, 40, 48, and
56 bits respectively; nontrivial gcd certificates are recorded only through
48 bits in the default run.

W02 added `FINITE_GATE_SPEC.json`, `finite_gate_checker.py`, and `RESULT.md`
under `workstreams/P018-W02-finite-gate-spec-and-verifier/`. The checker passed
against the current W01 JSON and manifest when rerun by manager review on
2026-05-21T23:27:35Z, recomputing the aggregate yields listed above, checking
four W01 manifest SHA256 digests, checking every recorded public gcd
certificate present in the JSON, and demonstrating both passing and failing
future-row gate fixtures.

Manager Closure 2026-05-21T23:27:35Z:

- Close P018 as a completed reusable finite gate for public-N-only
  square-congruence relation-yield claims.
- Do not spend another turn merely enlarging candidate budgets for the same
  null distributions.
- Reopen only if a future candidate supplies a distinct public relation
  generator to compare against the W02 finite gate under matching parameters.
- Let the scheduler/researcher backlog refill the active slot.

Next Action: none inside problem_18.

Blocker: none recorded. The route is closed, not blocked. Claim boundary
remains finite and parameter-bound; W01/W02 do not support a practical RSA
break, asymptotic smoothness theorem, GNFS claim, or hidden-leakage relation
generator.
