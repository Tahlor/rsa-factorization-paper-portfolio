# P008-W04 Result: All-Width Local WECP-w Ambiguity Proof

## Commands

- `python3 problem_8_carry_propagation_window_barrier/workstreams/P008-W03-parametric-ambiguity-family/local_window_family.py --self-test`
- `python3 problem_8_carry_propagation_window_barrier/workstreams/P008-W03-parametric-ambiguity-family/local_window_family.py --widths 2,3,4,5,6,7,8,9,10 --output /tmp/p008_w04_family_table_check.json`
- `python3 -m json.tool problem_8_carry_propagation_window_barrier/workstreams/P008-W03-parametric-ambiguity-family/family_table.json >/dev/null`
- `python3 -m json.tool problem_8_carry_propagation_window_barrier/artifacts/manifest.json >/dev/null`
- `python3 - <<'PY' ... PY` direct assertion that P008-W03 widths 2 through 10 match the theorem's product bits, completions, carry sequences, and `p1`/`q1` differences.
- `cmp -s problem_8_carry_propagation_window_barrier/workstreams/P008-W03-parametric-ambiguity-family/family_table.json /tmp/p008_w04_family_table_check.json`
- `python3 - <<'PY' ... PY` YAML parse check for `CLAIMS.yaml` and the P008-W04 work order.

## Assumptions

This result is local to exact WECP-w schoolbook windows and uses only CPU-local
integer arithmetic and paper proof. It does not run SAT/SMT solvers, GPU
training, paid APIs, remote accelerators, GNFS, or any global factor-recovery
workflow.

## Artifact Produced

- `NOTE.md` states and proves an all-width local ambiguity theorem for every
  `w >= 2`, including the public lower-width product bits of 21, both local
  factor-bit completions, the carry recurrence, explicit boundary carry
  behavior, and the necessary split for `w = 2`, `w in {3,4}`, and `w >= 5`.

## Bounded Outcome

The W03 finite checked family has a hand-checkable all-width local proof. For
every `w >= 2`, the lower `w` bits of 21 admit two exact WECP-w local
schoolbook completions: Completion A is the truncated `{0,2,4}` pattern for
`p` with `q_0 = 1`, and Completion B is the truncated `{0,1,2}` pattern for
`p` with `{0,1}` for `q`. The completions satisfy the same local column
equations and differ on `p1` and `q1`.

## Claim Boundary

The theorem is bounded to exact local schoolbook windows in the named WECP-w
setting. It does not claim practical RSA factoring, global factor
non-uniqueness, arbitrary propagation-rule impossibility, SAT/SMT behavior,
GNFS behavior, or Coppersmith side information.

## Pass/Fail Criteria

Pass: `NOTE.md` and this `RESULT.md` exist under the P008-W04 workstream, the
note cites P008-W03 checker/table evidence, the theorem gives a hand-checkable
all-width proof with explicit small-width cases, and the claim boundary remains
local to exact WECP-w schoolbook windows.

Status: pass.
