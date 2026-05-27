# Status

Current State: closed by manager review 2026-05-22T10:02:47Z as a completed
bounded supplied-prime-bit interval appendix gate. Worker artifacts P071-W01
and P071-W02 are complete, locally verified, and sufficient for the original
success metric.

Scope: formalize the interval-baseline gate for explicitly supplied prime-bit
rows before any Coppersmith interpretation is allowed. This problem reuses
closed supplied-bit audit evidence from P038/P042/P043 and does not reopen
lattice work.

Latest Artifact Assessment: P071-W02 produced a checked standalone Lean bridge
and appendix table under
`workstreams/P071-W02-row-instantiated-appendix-bridge/`. Lean checks theorem
names `P071.W02.P038_supplied_p_high_256_bits_fixture`,
`P071.W02.P043_supplied_low_bits_p_univariate_fixture`,
`P071.W02.P043_supplied_low_bits_p_univariate_direct_count`, and
`P071.W02.P038_supplied_p_high_256_low_256_mixed_bits_fixture`. The fixtures
instantiate the retained row widths while keeping supplied high/low values
symbolic where source reports do not contain concrete values. The appendix
table records symbolic `2^768` and `2^512` P038 baselines and the exact P043
`65536 = 2^16` count, with no public-`N`-only leakage or recovery claim.

Prior Artifact Assessment: P071-W01 produced a checked Lean gate and
three-row CPU replay under
`workstreams/P071-W01-supplied-bit-interval-formal-gate/`. Lean checks theorem
names `P071.highBits_from_suffix`, `P071.lowBits_from_quotient`, and
`P071.mixedBits_intro`. The replay selected P038
`supplied_p_high_256_bits`, P043 `supplied_low_bits_p_univariate`, and P038
`supplied_p_high_256_low_256_mixed_bits`; it reports zero direct-baseline
mismatches and zero missing-field blockers. P043 mixed rows were across-prime,
so the same-prime mixed row was selected from P038.

Active Work Order: none. `P071-W02-row-instantiated-appendix-bridge` is
complete.

Manager Decision: close P071. The success metric is met: Lean checks multiple
supplied-bit interval/residue lemmas and row-width fixtures, and the CPU replay
produces a reproducible three-row table with zero direct-baseline mismatches.
No P071-W03 is issued because the remaining possible work would be editorial
packaging or a broadened Coppersmith/lattice recovery route rather than a
narrow RSA-factorization solver task.

Blocker: none recorded for W01 or W02. The route is closed because the recorded
success metric is met, not because of an execution blocker.
