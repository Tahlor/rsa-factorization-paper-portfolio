# P011-W02 Result: Certificate Format Spec

## Summary

Defined `p011-factor-certificate-v1`, a minimal JSON format for supplied P011
factor certificates, and added a CPU-local validator for schema and arithmetic
prechecks. The accepted certificate variants are exactly:

- `square_congruence_gcd_minus`
- `square_congruence_gcd_plus`
- `direct_product`

## Artifacts

- `CERTIFICATE_FORMAT.md`: field-level certificate specification.
- `valid_certificates.json`: three accepted toy fixtures:
  - `w01_square_minus_N15`, matching the W01 square-congruence example
    `N = 15, x = 4, y = 1, d = 3`;
  - `square_plus_N15`, exercising the plus branch on the same congruence with
    `d = 5`;
  - `w01_direct_product_N21`, matching the W01 direct-product example
    `N = 21, d = 3, e = 7`.
- `invalid_certificates.json`: one rejected fixture,
  `bad_direct_product_mismatched_product`, whose supplied
  `product_equality.d_times_e` conflicts with `d * e`.
- `validate_certificates.py`: deterministic CPU-local fixture validator.

## Validator Command

Run from `rsa_factorization/`:

```bash
python3 problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W02-certificate-format-spec/validate_certificates.py \
  problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W02-certificate-format-spec/*.json
```

Expected result: the three valid fixtures are accepted, the invalid fixture is
rejected for a product-equality reason, and the command exits successfully only
when fixture expectations match validator outcomes.

## Claim Boundary

This artifact is a JSON format and CPU arithmetic/schema precheck for supplied
certificates. It is not a factor generator, not a relation search procedure,
and not a substitute for the P011-W01 Lean proof-carrying kernel. No Lean
fixture or Lean theorem was added in W02, so no new Lean-checked claim is made.

## Paper Effect

The work adds the planned format appendix and reduces reviewer risk around
claim discipline: downstream relation generators can emit a small certificate
object whose arithmetic is prechecked before any proof-carrying Lean step.

