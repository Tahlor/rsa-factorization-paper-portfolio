# P059-W01 Result: CFRAC Certificate Linter Fixtures

## Summary

This workstream adds a deterministic CPU-local Python linter and compact
fixture table for supplied CFRAC square-congruence gcd certificates. The fixture
contains 16 rows:

- 4 original P014-W03 compact records rejected as
  `SQUARE_CONGRUENCE_MISMATCH`.
- 2 P014-W04 repairable compact records accepted after replacing `y` and using
  the P011 natural-subtraction branch semantics.
- 2 P014-W04 corrected-but-trivial compact records rejected as
  `STRICT_NONTRIVIAL_BOUNDS`.
- 4 additional P014-W04 corrected certificates accepted from bit sizes 32, 40,
  48, and 56.
- 4 deliberate malformed dependency rows rejected with distinct reason codes:
  `MISSING_FIELD`, `BAD_BRANCH`, `DECLARED_GCD_MISMATCH`, and
  `STRICT_NONTRIVIAL_BOUNDS`.

The replay reports `mismatch_count=0`.

## Commands

```bash
python3 problem_59_cfrac_certificate_linter_formal_gate/workstreams/P059-W01-cfrac-certificate-linter-fixtures/cfrac_certificate_linter.py --refresh-fixtures --self-test
python3 problem_59_cfrac_certificate_linter_formal_gate/workstreams/P059-W01-cfrac-certificate-linter-fixtures/cfrac_certificate_linter.py --self-test
python3 problem_59_cfrac_certificate_linter_formal_gate/workstreams/P059-W01-cfrac-certificate-linter-fixtures/cfrac_certificate_linter.py --update-manifest
python3 -m json.tool problem_59_cfrac_certificate_linter_formal_gate/workstreams/P059-W01-cfrac-certificate-linter-fixtures/cfrac_certificate_linter_fixtures.json >/dev/null
python3 -m json.tool problem_59_cfrac_certificate_linter_formal_gate/workstreams/P059-W01-cfrac-certificate-linter-fixtures/cfrac_certificate_linter_result.json >/dev/null
python3 -m json.tool problem_59_cfrac_certificate_linter_formal_gate/artifacts/manifest.json >/dev/null
```

## Pass/Fail Criteria

The linter checks exact integer arithmetic over the supplied certificate fields:
required fields, branch vocabulary and variant consistency, `x^2 == y^2 mod N`,
P011 branch gcd recomputation, declared `d` equality, and strict `1 < d < N`
nontriviality.

The artifact passes only when every fixture row's observed outcome and stable
reason code match its expected outcome and reason code.

## Result

Observed reason-code counts equal expected counts:

| reason code | count |
| --- | ---: |
| `ACCEPT` | 6 |
| `BAD_BRANCH` | 1 |
| `DECLARED_GCD_MISMATCH` | 1 |
| `MISSING_FIELD` | 1 |
| `SQUARE_CONGRUENCE_MISMATCH` | 4 |
| `STRICT_NONTRIVIAL_BOUNDS` | 3 |

The result JSON records source SHA256 digests for the P014-W03 result JSON and
note, P014-W04 result JSON and note, and P011-W02 certificate-format spec.

## Claim Boundary

This artifact verifies only the finite named P014/P011 supplied
square-congruence fixture rows in `cfrac_certificate_linter_fixtures.json`. It
does not certify relation generation, CFRAC speed, asymptotic behavior, GNFS
behavior, practical RSA breakage, Lean proof checking, or any row outside this
fixture set.

## Paper Impact

The result adds the planned finite accept/reject fixture table and linter replay
summary for a reproducibility appendix. It reduces overclaim risk by separating
valid corrected supplied certificates from malformed or trivial compact rows
before any future Lean predicate work.
