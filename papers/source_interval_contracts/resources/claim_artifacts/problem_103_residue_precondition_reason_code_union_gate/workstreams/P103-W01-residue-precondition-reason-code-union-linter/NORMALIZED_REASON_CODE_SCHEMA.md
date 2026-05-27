# Normalized Reason-Code Schema

This note describes the compact P103 table emitted by `residue_reason_code_union_linter.py`.
Rows are finite retained rows from the named local P076, P083, and P086 JSON reports.

## Reason Codes

- `unit_public_product_ambiguity`: P076 gcd(N,M)=1 unit-product rows inherited from the P022/P070 phi(M) ambiguity baseline.
- `nonunit_direct_gcd`: Rows whose retained source evidence has gcd(N,M)>1 or equivalent nonunit public-modulus evidence; treated only as direct gcd/precondition baselines.
- `coprime_crt_sqrt_branch_ambiguity`: P086 gcd(N,M)=1 modular-square-root rows with retained CRT branch ambiguity evidence.
- `lcm_overlap_no_double_counting`: P083 counted rows whose retained lcm fields check direct-lcm and overlap-aware composed counts without mismatch.
- `skipped_nonunit_baseline`: Reserved for retained skipped nonunit baseline rows; expected count is zero in the named P083 W01 input.
- `unsupported_source`: Fail-closed label for rows missing required retained fields or exposing an unrecognized classification contract.

## Row Identity

Each row uses a synthesized `normalized_row_id` of the form `<source>:rows:<zero-padded-index>`, plus `source_path` and `source_row_index` so the retained source row can be inspected without regenerated data.

## Required Retained Fields

- P076 rows require `sample_id`, `classification`, `baseline_label`, `gcd_N_M`, `mismatch_flags`, `N`, and `M`.
- P083 W01 counted rows require lcm/gcd/mismatch fields: `sample_id`, `configuration`, `family`, `gcd_N_lcm`, `gcd_checks`, `lcm`, `component_moduli`, direct/composed counts, `mismatch`, `mismatch_count`, `naive_overcount_ratio`, `source_labels`, and `verification`.
- P083 W02 is used only for aggregate and manuscript-packaging cross-checks against W01.
- P086 rows require `sample_id`, `classification`, `reason_code`, `gcd_N_M`, `mismatch_flags`, `mismatch_flag`, `N`, and `modulus_data`.

## Claim Boundary

Finite retained toy RSA-style semiprime rows from named P076/P083/P086 local JSON reports only; no practical RSA break or new leakage method is claimed.
