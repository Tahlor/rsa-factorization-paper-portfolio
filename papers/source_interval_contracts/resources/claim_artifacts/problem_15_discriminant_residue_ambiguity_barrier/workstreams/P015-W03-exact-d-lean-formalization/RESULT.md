# P015-W03 Result: Exact-D Lean Formalization

## Artifact

- Lean certificate: `ExactDRecovery.lean`
- Work order: `P015-W03-exact-d-lean-formalization`

## Commands

```bash
lean problem_15_discriminant_residue_ambiguity_barrier/workstreams/P015-W03-exact-d-lean-formalization/ExactDRecovery.lean
rg -n <forbidden-placeholder-pattern> problem_15_discriminant_residue_ambiguity_barrier/workstreams/P015-W03-exact-d-lean-formalization
python3 -m json.tool problem_15_discriminant_residue_ambiguity_barrier/artifacts/manifest.json >/dev/null
```

## Setup

The Lean file is standalone and imports only `Std`. It does not parse JSON,
copy catalogue tables, generate semiprimes, run Coppersmith/GNFS accounting,
use GPU or remote compute, or claim ordinary RSA leakage.

## Checked Theorems

The local Lean check succeeds without proof placeholders or prohibited Lean
declarations.

- `P015.double_div_of_mod_eq_zero`: if `x % 2 = 0` and `p = x / 2`, then
  `x = 2 * p`.
- `P015.nat_square_difference_factor`: over `Nat`, `(s + g) * (s - g) =
  s * s - g * g`.
- `P015.exact_d_factor_identity`: under explicit fixed-`N` certificate
  hypotheses `g <= s`, `g*g = D`, and `s*s = D + 4*N`, Lean derives
  `4 * N = (s + g) * (s - g)`.
- `P015.product_from_factor_identity_and_halves`: under the factor identity,
  parity checks, and definitions `p = (s - g) / 2` and
  `q = (s + g) / 2`, Lean derives `p * q = N`.
- `P015.exact_d_recovers_product`: packages the exact-D recovery hypotheses in
  `ExactDRecoveryRow` and proves that the recovered `p` and `q` multiply to the
  fixed `N`.

## Pass/Fail Criteria

Pass: every claimed theorem in `ExactDRecovery.lean` checks locally with Lean
4.29.1, and the workstream contains no forbidden proof placeholders.

Fail/blocker: any theorem requires a proof placeholder, a hidden Nat
subtraction side condition, JSON parsing, or a broader empirical sweep.

## Claim Boundary

This artifact supports only the exact arithmetic certificate for fixed `N`
with explicit discriminant-side hypotheses. It formalizes that the recovered
halves multiply to `N` when the certificate supplies square, order, parity, and
division hypotheses. It does not support a practical RSA break, ordinary-RSA
discriminant leakage, an asymptotic speed-up, Coppersmith applicability, GNFS
relevance, GPU/remote-compute results, paid APIs, or private credentials.

## Paper Impact

This strengthens the paper line by replacing the W02 Lean-ready exact-D target
with a local no-placeholder Lean certificate for the recovery arithmetic. It
does not strengthen the finite ambiguity catalogue beyond W02; that part
remains a Python-verified finite certificate rather than a Lean theorem.

## Route Status

No proof blocker remains for the exact-D recovery arithmetic targeted by W03.
Problem 15 can close after manager review as a finite direct
candidate-enumeration barrier with a checked exact-D recovery lemma, unless the
manager wants a separate paper-polishing pass.
