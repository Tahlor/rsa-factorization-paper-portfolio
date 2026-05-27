# P011 Certificate Format V1

This format is a compact JSON boundary for supplied RSA-style factor
certificates. It is a CPU-local arithmetic and schema precheck only. The P011-W01
Lean kernel remains the proof-carrying verifier.

## Common Rules

Every certificate object must contain:

- `format`: exactly `p011-factor-certificate-v1`.
- `variant`: exactly one of:
  - `square_congruence_gcd_minus`
  - `square_congruence_gcd_plus`
  - `direct_product`
- Integer fields use natural-number values represented as JSON integers.
- The claimed factor field is `d`.
- Strict nontriviality is recorded in `strict_bounds` and checked by recomputing
  `1 < d < N`.

The format verifies supplied relations only. It does not specify or certify how
the relation was found.

## `square_congruence_gcd_minus`

Required fields:

```json
{
  "format": "p011-factor-certificate-v1",
  "variant": "square_congruence_gcd_minus",
  "N": 15,
  "x": 4,
  "y": 1,
  "branch": "minus",
  "d": 3,
  "congruence_mod_N": {
    "x_squared_mod_N": 1,
    "y_squared_mod_N": 1
  },
  "gcd_equality": {
    "branch": "minus",
    "value": 3
  },
  "strict_bounds": {
    "one_lt_d": true,
    "d_lt_N": true
  }
}
```

The validator recomputes:

- `x_squared_mod_N = (x * x) mod N`
- `y_squared_mod_N = (y * y) mod N`
- `x_squared_mod_N = y_squared_mod_N`
- `gcd_equality.value = gcd(max(x - y, 0), N)`
- `d = gcd_equality.value`
- `strict_bounds.one_lt_d = true` and `1 < d`
- `strict_bounds.d_lt_N = true` and `d < N`

The subtraction is natural-number subtraction, matching Lean `Nat`
subtraction: `x - y` is treated as `max(x - y, 0)`.

## `square_congruence_gcd_plus`

Required fields are the same as the minus variant, except:

- `variant` is `square_congruence_gcd_plus`.
- `branch` is `plus`.
- `gcd_equality.branch` is `plus`.
- `gcd_equality.value = gcd(x + y, N)`.

Example:

```json
{
  "format": "p011-factor-certificate-v1",
  "variant": "square_congruence_gcd_plus",
  "N": 15,
  "x": 4,
  "y": 1,
  "branch": "plus",
  "d": 5,
  "congruence_mod_N": {
    "x_squared_mod_N": 1,
    "y_squared_mod_N": 1
  },
  "gcd_equality": {
    "branch": "plus",
    "value": 5
  },
  "strict_bounds": {
    "one_lt_d": true,
    "d_lt_N": true
  }
}
```

## `direct_product`

Required fields:

```json
{
  "format": "p011-factor-certificate-v1",
  "variant": "direct_product",
  "N": 21,
  "d": 3,
  "e": 7,
  "product_equality": {
    "d_times_e": 21,
    "N": 21
  },
  "strict_bounds": {
    "one_lt_d": true,
    "d_lt_N": true
  }
}
```

The validator recomputes:

- `product_equality.d_times_e = d * e`
- `product_equality.N = N`
- `d * e = N`
- `strict_bounds.one_lt_d = true` and `1 < d`
- `strict_bounds.d_lt_N = true` and `d < N`

## Fixture Wrapper

The validator accepts either a raw certificate object or a fixture-set object:

```json
{
  "fixture_set": "valid_certificates",
  "cases": [
    {
      "name": "w01_square_minus_N15",
      "expected": "accept",
      "certificate": {
        "...": "certificate fields"
      }
    }
  ]
}
```

Fixture `expected` values are `accept` or `reject`. Rejections may include
`expected_error_contains` to make negative tests precise.

