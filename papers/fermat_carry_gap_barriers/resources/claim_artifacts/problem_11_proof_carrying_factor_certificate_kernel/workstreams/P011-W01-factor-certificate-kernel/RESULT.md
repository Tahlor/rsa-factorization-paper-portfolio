# P011-W01 Result: Factor Certificate Kernel

## Summary

Created a standalone Lean certificate kernel at
`factor_certificate_kernel.lean`.  The checked portion defines
`NontrivialFactor N d` with fields `d ∣ N`, `1 < d`, and `d < N`, and verifies
two supplied-certificate formats:

- square-congruence gcd certificates using `Nat.gcd (x - y) N` and
  `Nat.gcd (x + y) N` when strict gcd bounds are supplied;
- direct divisor-product certificates from an explicit witness `d * e = N`
  plus nontriviality bounds.

## Checked Predicates And Validators

- `NontrivialFactor`
- `squareCongruence`
- `squareCongruenceGcdMinusFactor`
- `squareCongruenceGcdPlusFactor`
- `squareCongruenceGcdMinusExists`
- `squareCongruenceGcdPlusExists`
- `directProductFactor`
- `directProductFactorExists`

## Checked Toy Examples

- Square-congruence gcd certificate for `N = 15`, `x = 4`, `y = 1`, producing
  `NontrivialFactor 15 (Nat.gcd (4 - 1) 15)`.
- Direct divisor-product certificate for `N = 21`, `d = 3`, `e = 7`,
  producing `NontrivialFactor 21 3`.

## Verification

Commands run from `rsa_factorization/`:

```bash
lean problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W01-factor-certificate-kernel/factor_certificate_kernel.lean
```

Result: pass.

```bash
rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W01-factor-certificate-kernel
```

Result: pass; no matches.

```bash
python3 -m json.tool problem_11_proof_carrying_factor_certificate_kernel/artifacts/manifest.json >/dev/null
```

Result: pass.

## Claim Boundary

The artifact verifies supplied relation certificates only. It does not search
for relations, generate factors, estimate RSA difficulty, improve asymptotic
factoring complexity, or support any practical RSA break claim.

No target theorem remains blocked in this first-pass work order.
