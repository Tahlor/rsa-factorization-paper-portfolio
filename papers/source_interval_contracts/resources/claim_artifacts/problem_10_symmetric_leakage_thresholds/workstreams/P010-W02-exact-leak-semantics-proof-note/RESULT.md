# P010-W02 Result: Exact Leak Semantics Proof Note

## Artifact

This workstream produced a compact hand-checkable proof note for fixed-`N`
exact symmetric leakage and the high-bit/low-bit candidate-space semantics used
by P010-W01.

Files:

- `exact_leak_semantics_note.md`: proposition-level statements for exact
  recovery from `p+q`, `phi(N)`, and `|p-q|`, plus definitions for high-bit
  interval leakage and low-bit congruence leakage.
- `RESULT.md`: this result note.

## Commands

```bash
python3 -m json.tool problem_10_symmetric_leakage_thresholds/workstreams/P010-W01-symmetric-leakage-threshold-catalogue/symmetric_leakage_threshold_results.json >/dev/null
python3 -m json.tool problem_10_symmetric_leakage_thresholds/artifacts/manifest.json >/dev/null
if rg --glob '!RESULT.md' -n "practical RSA break|ordinary RSA attack|Coppersmith attack|Lean-checked" problem_10_symmetric_leakage_thresholds/workstreams/P010-W02-exact-leak-semantics-proof-note problem_10_symmetric_leakage_thresholds/WORKING_PAPER.md; then exit 1; else test $? -eq 1; fi
```

## Checks

The proof note states separate exact-candidate checks for:

- `s = p + q`, using `s^2 - 4N` as a square discriminant with parity checks.
- `phi(N)`, using `s = N - phi(N) + 1` before the same discriminant check.
- `d = |p - q|`, using `s^2 = d^2 + 4N` before the same discriminant check.

It also states separate truncated-search definitions:

- high-bit leakage as a contiguous interval after fixing the known prefix,
  intersected with the P010-W01 `0 <= candidate < 2^total_leak_bits`
  feasibility window;
- low-bit leakage as a residue class modulo `2^k` over exact candidates,
  intersected with the same feasibility window.

The note maps P010-W01 JSON fields to these definitions and records that W01
collision witnesses are side-channel collisions across distinct generated
same-size samples, not fixed-`N` factorization ambiguity.

## Claim Boundary

The artifact supports only fixed-`N`, named symmetric leakage semantics for
`p+q`, `phi(N)`, and `|p-q|`, tied to the hand-checkable note and the P010-W01
benchmark fields. It does not claim an ordinary RSA break, practical
factorization result, GNFS tuning result, GPU result, remote-compute result, or
machine-checked Lean theorem.

## Paper Effect

This adds the theorem/proof-note slot from the paper plan and reduces the
reviewer risk that truncated leakage or collision witnesses could be
misstated as fixed-`N` ambiguity.

P010 should close as a direct-enumeration barrier catalogue unless a future
manager wants the sharper theorem target of machine-checking these exact
semantics in Lean or another proof assistant. The current artifacts explicitly
reject Coppersmith shift synthesis because P010-W01 names no row family and no
reproducible metric that beats direct exact-leak enumeration.
