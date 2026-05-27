# P008-W02 Finite-Window Ambiguity Barrier Note

## Evidence Used

This note uses only the P008-W01 WECP-w artifacts:

- `problem_8_carry_propagation_window_barrier/workstreams/P008-W01-carry-window-propagation-benchmark/carry_window_results.json`
- `problem_8_carry_propagation_window_barrier/workstreams/P008-W01-carry-window-propagation-benchmark/carry_window_summary.csv`
- `problem_8_carry_propagation_window_barrier/workstreams/P008-W01-carry-window-propagation-benchmark/RESULT.md`

The derived compact witness table is
`problem_8_carry_propagation_window_barrier/workstreams/P008-W02-finite-window-ambiguity-note/witness_table.json`.

## Empirical Barrier Statement

For the P008-W01 deterministic generated balanced semiprime samples with total
`N` bit sizes 16, 17, and 18, the named WECP-w propagation rule inferred zero
additional factor bits at fixed widths 2, 3, and 4 over the width-1 baseline.
The maximum non-baseline additional inferred-bit fraction recorded in
`carry_window_results.json` is 0.0, below the 0.25 threshold from the work
order. The same JSON also records local ambiguity witnesses, including the
widths 2, 3, and 4 witnesses summarized below.

This is an empirical finite-window ambiguity barrier for the recorded WECP-w
rows. It is not a proof for arbitrary carry propagation rules, larger windows,
all semiprimes, SAT encodings, Coppersmith side-information, GNFS behavior, or
practical RSA factoring.

## Representative Witnesses

All three rows below come from the 16-bit generated sample `N = 36581`,
`sample_id = 0`, with 8-bit balanced factors used only for validation in W01.
The witnesses are local completions accepted by WECP-w. For each column `k`,
the check is `carry_in + sum_i p_i q_{k-i} = N_k + 2 * carry_out`.

| width | columns and public bits | compatible completions | boundary carries | differing factor bits |
| --- | --- | --- | --- | --- |
| 2 | `k=0:N_k=1:p0*q0`; `k=1:N_k=0:p0*q1+p1*q0` | A bits `{p0=1,p1=0,q0=1,q1=0}`, carries `[0,0,0]`; B bits `{p0=1,p1=1,q0=1,q1=1}`, carries `[0,0,1]` | A left/right `0/0`; B left/right `0/1` | `p1:0->1`, `q1:0->1` |
| 3 | `k=0:N_k=1:p0*q0`; `k=1:N_k=0:p0*q1+p1*q0`; `k=2:N_k=1:p0*q2+p1*q1+p2*q0` | A bits `{p0=1,p1=0,p2=1,q0=1,q1=0,q2=0}`, carries `[0,0,0,0]`; B bits `{p0=1,p1=1,p2=1,q0=1,q1=1,q2=0}`, carries `[0,0,1,1]` | A left/right `0/0`; B left/right `0/1` | `p1:0->1`, `q1:0->1` |
| 4 | `k=0:N_k=1:p0*q0`; `k=1:N_k=0:p0*q1+p1*q0`; `k=2:N_k=1:p0*q2+p1*q1+p2*q0`; `k=3:N_k=0:p0*q3+p1*q2+p2*q1+p3*q0` | A bits `{p0=1,p1=0,p2=1,p3=0,q0=1,q1=0,q2=0,q3=0}`, carries `[0,0,0,0,0]`; B bits `{p0=1,p1=1,p2=1,p3=0,q0=1,q1=1,q2=0,q3=0}`, carries `[0,0,1,1,1]` | A left/right `0/0`; B left/right `0/1` | `p1:0->1`, `q1:0->1` |

The compact JSON table gives the per-column totals. For example, in the width
4 B completion, column 1 has total `0 + 2 = 2`, so it matches public bit
`N_1 = 0` and emits carry `1`; column 2 has total `1 + 2 = 3`, so it matches
`N_2 = 1` and emits carry `1`; column 3 has total `1 + 1 = 2`, so it matches
`N_3 = 0` and emits carry `1`.

## Artifact-Specific Lemma

Lemma. For each listed width 2, 3, and 4 witness in `witness_table.json`, both
listed completions satisfy the exact schoolbook multiplication equations on
the listed local window, while assigning different values to at least one
factor bit.

Proof sketch. The witness table enumerates the public product bit for each
local column, the local convolution sum under each completion, and the incoming
and outgoing carry. Each column row satisfies
`carry_in + convolution_sum = N_k + 2 * carry_out`. The differing-bit column
lists `p1` and `q1` with different values in the two completions. Thus both
completions are locally compatible with the same public product columns and
carry-domain boundaries for that recorded WECP-w window, but the local factor
assignment is not unique.

This lemma is a hand-checkable statement about the extracted P008-W01 witness
rows. It is not a general theorem about every fixed window.

## Interpretation

The positive side-information route is closed for the current evidence because
the P008-W01 non-baseline rows never exceed the 25 percent additional inferred
factor-bit threshold and in fact infer zero additional bits over width 1. The
recorded witnesses explain why the result should be read as a barrier: even
when exact local schoolbook column constraints and carry values are enforced,
WECP-w can preserve multiple compatible local factor-bit assignments.

The result does not establish impossibility for arbitrary propagation rules. A
different rule could combine windows differently, use larger or adaptive
windows, add global consistency constraints, or reason over all columns at
once. P008-W02 therefore supports only the bounded empirical claim tied to
WECP-w on the recorded generated samples.
