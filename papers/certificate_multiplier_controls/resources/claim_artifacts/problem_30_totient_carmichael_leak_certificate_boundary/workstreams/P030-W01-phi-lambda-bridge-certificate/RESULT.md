# P030-W01 Result: Phi and Certified-Lambda Bridge Certificate

## Artifact

This workstream adds a supplied-leak certificate bridge for fixed `N`.

- Lean certificate: `PhiLambdaBridge.lean`
- Fixture validator: `phi_lambda_bridge_validator.py`
- Fixture input: `fixtures.json`
- Fixture result: `results.json`

## Commands

```bash
lean problem_30_totient_carmichael_leak_certificate_boundary/workstreams/P030-W01-phi-lambda-bridge-certificate/PhiLambdaBridge.lean
rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" problem_30_totient_carmichael_leak_certificate_boundary/workstreams/P030-W01-phi-lambda-bridge-certificate
python3 problem_30_totient_carmichael_leak_certificate_boundary/workstreams/P030-W01-phi-lambda-bridge-certificate/phi_lambda_bridge_validator.py --self-test
python3 -m json.tool problem_30_totient_carmichael_leak_certificate_boundary/workstreams/P030-W01-phi-lambda-bridge-certificate/results.json >/dev/null
python3 -m json.tool problem_30_totient_carmichael_leak_certificate_boundary/artifacts/manifest.json >/dev/null
```

## Checked Theorems

The Lean file is standalone and imports only `Std`. It restates the P015
exact-D endpoint shape locally, then adds the P30 bridge layer:

- `P030.discriminant_sub_to_sum_square`: from `D = s*s - 4*N` and
  `4*N <= s*s`, derive `s*s = D + 4*N`.
- `P030.phi_bridge_exact_d_recovers_product`: for a fixed `N` with explicitly
  supplied `phi`, `s = N - phi + 1`, `D = s*s - 4*N`, nonnegative
  discriminant side condition, square witness, order, parity, and half
  definitions, derive `p*q = N`.
- `P030.lambda_cofactor_bridge_exact_d_recovers_product`: for explicitly
  supplied `lambda`, cofactor `c`, and `phi = lambda*c`, reuse the phi bridge
  under the same exact-D side conditions to derive `p*q = N`.

The theorem statements are certificate-shaped. They do not state that public
`N` reveals `phi`, `lambda`, `c`, `D`, or factors.

## Fixture Evidence

The CPU validator checks four compact odd-semiprime records:

| record | kind | outcome | reason |
| --- | --- | --- | --- |
| `valid_phi_33` | `phi` | accepted | `accepted` |
| `valid_lambda_cofactor_65` | `lambda_with_cofactor` | accepted | `accepted` |
| `invalid_non_square_discriminant_35` | `phi` | rejected | `discriminant_not_square` |
| `invalid_factor_side_condition_33` | `phi` | rejected | `factor_side_condition_mismatch` |

`results.json` records `records=4`, `accepted=2`, `rejected=2`, and
`mismatches=0`.

## Pass/Fail Criteria

Pass: Lean checks the theorem file, the workstream has no forbidden proof
placeholder markers under the requested regex, the validator has zero fixture
expectation mismatches, and both JSON outputs parse.

Fail/blocker: any promoted theorem requires a proof placeholder or any fixture
expectation differs from the validator output.

## Claim Boundary

This artifact supports only supplied-record recovery arithmetic for fixed `N`:
explicit `phi`, or explicit `lambda` plus explicit cofactor reconstructing
`phi`, followed by exact-D certificate side conditions. The fixture checks are
finite toy-record checks only. The artifact does not support ordinary RSA
leakage, bare-`lambda` factor recovery, side-channel collection, private-key
recovery, Coppersmith/lattice speed-up, GNFS relevance, GPU work, remote
accelerators, paid APIs, or private credentials.

## Lambda-Only Blocker

Bare `lambda` without a supplied cofactor is not promoted. The checked lambda
theorem requires the certificate field `phi = lambda*c`; without that field,
this W01 artifact has no certificate-shaped bridge to `s = N - phi + 1`.

## Paper Effect

This strengthens the P30 core claim by adding a Lean-checked bridge that was
not present in P010/P015/P011: P010 had hand-checked exact leak semantics,
P015 had the exact-D endpoint, and P011 had factor-certificate kernels, while
P30 now has a local supplied-phi and certified-lambda-to-exact-D bridge.

P30 should continue to a paper-integration or compact import/reuse pass rather
than close as redundant. Bare `lambda` without a supplied cofactor remains out
of scope for this artifact.
