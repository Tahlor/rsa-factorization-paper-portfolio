# P008-W03 Result: Parametric WECP-w Ambiguity Family Check

## Commands

- `python3 problem_8_carry_propagation_window_barrier/workstreams/P008-W03-parametric-ambiguity-family/local_window_family.py --self-test`
- `python3 problem_8_carry_propagation_window_barrier/workstreams/P008-W03-parametric-ambiguity-family/local_window_family.py --widths 2,3,4,5,6,7,8,9,10`
- `python3 problem_8_carry_propagation_window_barrier/workstreams/P008-W03-parametric-ambiguity-family/local_window_family.py --width 5 --product-bits 1,0,1,0,1 --a-p-bits 1,0,1,0,1 --a-q-bits 1,0,0,0,0 --a-carries 0,0,0,0,0,0 --b-p-bits 1,1,1,0,0 --b-q-bits 1,1,0,0,0 --b-carries 0,0,1,1,1,0`
- `python3 -m json.tool problem_8_carry_propagation_window_barrier/workstreams/P008-W03-parametric-ambiguity-family/family_table.json >/dev/null`
- `python3 -m json.tool problem_8_carry_propagation_window_barrier/artifacts/manifest.json >/dev/null`

## Assumptions

This artifact checks local schoolbook multiplication windows only. It uses
exact integer arithmetic on CPU, no network access, no external SAT/SMT solver,
no GPU, no paid API, no remote accelerator, no GNFS tuning, and no global
factor recovery.

## Artifact Produced

- `local_window_family.py` implements an exact local column checker. It accepts
  a width, public product-bit pattern, two local factor-bit assignments, and
  carry sequences through either manual CLI fields or a candidate JSON file.
  It also generates the P008-W03 family table.
- `family_table.json` records widths 2 through 10 with product bits, boundary
  carries, compatible completions, per-column equation checks, and differing
  factor bits.
- `NOTE.md` states the local ambiguity family and a hand-checkable proof
  sketch bounded to WECP-w local windows.

## Bounded Outcome

The W02 witness pattern extends to a compact exact local ambiguity family for
checked widths 2 through 10. For each width `w`, the public bits are the lower
`w` bits of 21. Completion A is the truncated local pattern
`p = 1 + 4 + 16`, `q = 1`; completion B is `p = 1 + 2 + 4`,
`q = 1 + 2`. The products are congruent modulo `2^w`, so the listed local
columns admit both completions. The completions differ at least on `p1` and
`q1` for every checked width.

The checker self-test verifies that widths 2, 3, and 4 reproduce the selected
P008-W02 witness local bits, carry sequences, and product bits.

## Claim Boundary

This result supports only a local-window ambiguity statement for exact
schoolbook columns in the named WECP-w setting. It does not claim practical RSA
factoring, global factor non-uniqueness, impossibility for arbitrary
propagation rules, SAT/SMT behavior, GNFS behavior, Coppersmith side
information, or a theorem for all semiprimes.

## Pass/Fail Criteria

Pass: the CPU-local checker exists, self-tests pass, widths 2 through 10 are
recorded in valid JSON with exact per-column checks, `NOTE.md` states the
bounded family, and the artifact manifest validates as JSON.

Status: pass.
