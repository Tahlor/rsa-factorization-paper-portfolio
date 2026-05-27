# P011-W03 Result: JSON Fixture To Lean Emitter

## Summary

Created a deterministic Python emitter,
`emit_lean_fixtures.py`, that consumes the fixed W02 fixture-set shape and emits
Lean examples against the P011-W01 certificate kernel. The generated file is
`generated_w02_fixtures.lean`.

The emitter accepts only W02 cases whose `expected` value is `accept`, checks
that the certificate uses `p011-factor-certificate-v1`, restricts variants to
`square_congruence_gcd_minus`, `square_congruence_gcd_plus`, and
`direct_product`, and calls the W02 validator logic before writing output.

## Generated Lean Coverage

The generated Lean file prepends the W01 kernel text with provenance, then adds
examples for all three W02 valid fixtures:

- `w01_square_minus_N15`: `NontrivialFactor 15 3`
- `square_plus_N15`: `NontrivialFactor 15 5`
- `w01_direct_product_N21`: `NontrivialFactor 21 3`

Only the generated Lean fixture is proof-carrying evidence. The JSON validator
and emitter are CPU-local precheck and code-generation tools.

## Commands Run

Run from `rsa_factorization/`:

```bash
python3 problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W03-json-to-lean-fixture-emitter/emit_lean_fixtures.py \
  --valid problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W02-certificate-format-spec/valid_certificates.json \
  --output problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W03-json-to-lean-fixture-emitter/generated_w02_fixtures.lean
```

Result: pass; emitted three Lean examples.

```bash
lean problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W03-json-to-lean-fixture-emitter/generated_w02_fixtures.lean
```

Result: pass.

```bash
rm -f /tmp/p011_invalid_should_not_emit.lean && \
python3 problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W03-json-to-lean-fixture-emitter/emit_lean_fixtures.py \
  --valid problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W02-certificate-format-spec/invalid_certificates.json \
  --output /tmp/p011_invalid_should_not_emit.lean; \
status=$?; test ! -e /tmp/p011_invalid_should_not_emit.lean; missing=$?; \
printf 'emitter_status=%s\nno_output_file_status=%s\n' "$status" "$missing"; exit 0
```

Result: pass for the negative path. The emitter exited with status `1`, reported
that the invalid fixture is not emit-ready because its expected value is
`reject`, and no output file was created.

```bash
python3 problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W03-json-to-lean-fixture-emitter/emit_lean_fixtures.py \
  --valid problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W02-certificate-format-spec/valid_certificates.json \
  --output /tmp/p011_w03_regenerated.lean && \
sha256sum /tmp/p011_w03_regenerated.lean \
  problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W03-json-to-lean-fixture-emitter/generated_w02_fixtures.lean && \
cmp -s /tmp/p011_w03_regenerated.lean \
  problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W03-json-to-lean-fixture-emitter/generated_w02_fixtures.lean
```

Result: pass; both files had SHA-256
`fe178d418c574688fa4e3401a1e350ec5c3902d53cfb4f321091273cf9061d83`.

```bash
python3 problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W02-certificate-format-spec/validate_certificates.py \
  problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W02-certificate-format-spec/*.json
```

Result: pass; three valid fixtures accepted and one invalid fixture rejected for
the expected product-equality mismatch.

```bash
rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" \
  problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W03-json-to-lean-fixture-emitter || true
```

Result: pass; no matches.

```bash
python3 -m json.tool problem_11_proof_carrying_factor_certificate_kernel/artifacts/manifest.json >/dev/null
```

Result after manifest update: pass.

## Claim Boundary

This work bridges the completed W02 fixture set to W01 Lean examples. It does
not search for relations, generate factors, claim an asymptotic speed-up, use
remote compute, or support practical RSA breakage. The supported claim is only
that the three named valid toy fixtures emit to a Lean file that checks, while
the named invalid fixture is rejected before output.

## Paper Effect

This reduces reviewer risk around proof-carrying artifact boundaries: a JSON
fixture can be prechecked and emitted, but the paper claim remains tied to the
Lean-checked generated fixture rather than to the Python tooling.
