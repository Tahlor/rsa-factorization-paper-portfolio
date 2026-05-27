# Status

Current State: closed by manager synthesis 2026-05-22T12:53:24Z after W01 met
the recorded success metric. `CLAIMS.yaml` records two supported, bounded
claims and `artifacts/manifest.json` records the replay script, JSON report,
Lean file, and result note.

Latest Manager Decision: close P086 as a predicate-specific precondition gate.
W01 supplies the square-root-predicate nonunit table that was not already
recorded by P075 or P076. No new solver work order is opened because a
follow-up would either repackage the same CPU/Lean gate or widen beyond the
claim boundary into unsupported square-root leakage, factor recovery beyond
direct gcd, hidden leakage, asymptotic speedup, Coppersmith/lattice/GNFS
relevance, GPU or remote compute, paid APIs, private credentials, or practical
RSA-break scope.

Work Order Completed:
`work_orders/P086-W01-sqrt-nonunit-crt-precondition-replay.yaml`.

Latest Worker Result:
`workstreams/P086-W01-sqrt-nonunit-crt-precondition-replay/` contains a
deterministic pure-Python replay, compact JSON report, standalone Lean file,
and `RESULT.md`. The replay generated 44 small toy RSA-style semiprime rows:
24 `coprime_crt_sqrt_branch_ambiguity` rows and 20
`nonunit_direct_gcd_baseline` rows, with zero classification mismatches and
passing internal self-tests. Coprime rows verify public-predicate CRT branch
witnesses under `gcd(N, M1*M2) = 1`; nonunit rows verify `d = gcd(N, M)`,
`1 < d`, `d | N`, and `d | M`.

Checked Lean Theorems:
`P086W01.sqrt_nonunit_precondition_common_divisor_of_one_lt` and
`P086W01.sqrt_nonunit_precondition_nontrivial_divisor_of_one_lt_of_lt` in
`SqrtNonunitCrtPreconditionGate.lean`, importing only `Std`.

Next Action: none for P086. Let the scheduler/researcher backlog refill the
active slot.

Blocker: none recorded.

Manager Verification, 2026-05-22T12:53:24Z: the manager re-ran the W01 CPU
replay, Lean check, placeholder-token scan, JSON validation for the replay and
manifest, and manifest SHA256 verification. The replay reported 44 rows, 24
coprime CRT square-root ambiguity rows, 20 nonunit direct-gcd rows, zero
classification mismatches, and passing self-tests. Lean exited successfully.
The placeholder scan returned no matches, and all four manifest artifact
digests matched.
