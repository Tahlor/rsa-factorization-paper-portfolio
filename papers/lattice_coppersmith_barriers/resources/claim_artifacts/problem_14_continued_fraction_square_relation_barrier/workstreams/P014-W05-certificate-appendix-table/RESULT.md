# P014-W05 Certificate Appendix Table Result

## Scope

This work order extracts a compact manuscript table and certificate appendix
from the existing W02/W03/W04 CFRAC artifacts. It does not generate new
semiprimes, increase the convergent cap, change the factor base, introduce a
new algorithm, or widen the claim boundary.

## Commands

```bash
python3 problem_14_continued_fraction_square_relation_barrier/workstreams/P014-W05-certificate-appendix-table/extract_certificate_appendix.py --self-test
python3 problem_14_continued_fraction_square_relation_barrier/workstreams/P014-W05-certificate-appendix-table/extract_certificate_appendix.py --w04 problem_14_continued_fraction_square_relation_barrier/workstreams/P014-W04-cfrac-y-construction-correction/cfrac_y_correction_result.json --w03 problem_14_continued_fraction_square_relation_barrier/workstreams/P014-W03-cfrac-certificate-check/cfrac_certificate_result.json --w02 problem_14_continued_fraction_square_relation_barrier/workstreams/P014-W02-optimized-cfrac-benchmark/optimized_cfrac_results.json --update-manifest
python3 -m json.tool problem_14_continued_fraction_square_relation_barrier/workstreams/P014-W05-certificate-appendix-table/cfrac_certificate_appendix_summary.json >/dev/null
python3 -m json.tool problem_14_continued_fraction_square_relation_barrier/artifacts/manifest.json >/dev/null
```

## Pass/Fail Criteria

- The script self-test must cover certificate validation and deterministic
  per-bit certificate selection.
- W04 corrected certificates must join to W04 row summaries by `row_id`.
- Every W04 corrected certificate must satisfy the recorded and recomputed
  square-congruence checks, `factor * cofactor == N`, nontrivial factor and
  cofactor bounds, and the recorded gcd side.
- Corrected certificate counts must agree with W04 total, row-level, and
  bit-size aggregate fields.
- The generated appendix must keep W03-certified relation-yield evidence
  separate from W04 corrected factor-recovery evidence.

## Result

The W05 extraction passed. The summary JSON reports `status=passed`,
`mismatch_count=0`, and validates all `19772` W04 corrected certificates.

| bits | samples | convergents | relations | rel/100k | P003 rel/100k | P004 rel/100k | dependencies | corrected nontrivial-gcd certificates | 3x gate |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
| 32 | 2 | 200000 | 32651 | 16325.500 | 9.670 | 6.922 | 32629 | 16334 | pass |
| 40 | 2 | 200000 | 5512 | 2756.000 | 1.128 | 0.675 | 5491 | 2717 | pass |
| 48 | 2 | 200000 | 1113 | 556.500 | 0.174 | 0.169 | 1090 | 519 | pass |
| 56 | 2 | 200000 | 469 | 234.500 | 0.000 | 0.000 | 446 | 202 | pass |

The paper-ready appendix is
`workstreams/P014-W05-certificate-appendix-table/cfrac_certificate_appendix.md`.
The machine-readable summary is
`workstreams/P014-W05-certificate-appendix-table/cfrac_certificate_appendix_summary.json`.

## Claim Boundary

W05 is an appendix extraction and validation artifact only for the
deterministic W02 32-56 bit toy grid with seed `20260521`, two samples per bit
size, factor-base bound `97`, and `100000` convergents per sample. It supports
no practical RSA break, asymptotic improvement, GNFS success, larger sweep,
hidden factor-derived parameter-selection claim, lattice/Coppersmith pivot, or
Lean proof claim.

## Paper Impact

This adds a compact appendix table and auditable certificate samples while
preserving the W04 claim boundary. Relation-yield evidence and corrected
factor-recovery evidence are explicitly separated.
