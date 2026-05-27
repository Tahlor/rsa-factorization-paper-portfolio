# P050-W02 Result: Supplied Phi Interval Certificate Note

## Artifact

- Note: `SUPPLIED_PHI_INTERVAL_CERTIFICATE_NOTE.md`
- Evidence source: `../P050-W01-approx-phi-interval-catalogue/approx_phi_interval_catalogue.json`

## Commands Run

```bash
python3 -m json.tool problem_50_approx_phi_interval_direct_baseline_gate/workstreams/P050-W01-approx-phi-interval-catalogue/approx_phi_interval_catalogue.json >/dev/null
jq '.summary' problem_50_approx_phi_interval_direct_baseline_gate/workstreams/P050-W01-approx-phi-interval-catalogue/approx_phi_interval_catalogue.json
jq '.ten_x_gate_rows | length' problem_50_approx_phi_interval_direct_baseline_gate/workstreams/P050-W01-approx-phi-interval-catalogue/approx_phi_interval_catalogue.json
jq -r '.ten_x_gate_rows[] | [.bit_size, .sample_id, .E, .direct_p_candidate_count, .s_candidate_count, ((((.direct_p_candidate_count / .s_candidate_count) * 1000) + 0.5 | floor) / 1000)] | @tsv' problem_50_approx_phi_interval_direct_baseline_gate/workstreams/P050-W01-approx-phi-interval-catalogue/approx_phi_interval_catalogue.json
```

## Pass/Fail Criteria

Passed:

- The note states and proves the supplied-interval implication
  `phi(N) in [L, U] => p + q in [N - U + 1, N - L + 1]`.
- The note states the exact discriminant-square certificate: nonnegative
  square discriminant, parity compatibility, and recovered factors multiplying
  back to `N`.
- The note records the W01 direct baseline semantics as the integer count of
  `2 <= p <= floor(sqrt(N))` satisfying
  `s_low * p <= p * p + N <= s_high * p`.
- The note extracts exactly 22 W01 `ten_x_gate_rows` and reports bit size,
  sample id, `E`, direct candidate count, `s` candidate count, and ratio.
- The note separates algebraic implications from finite generated catalogue
  observations and cites the W01 JSON path for empirical claims.

## Claim Boundary

The artifact supports only a finite supplied-side-information statement:
for the 22 named generated W01 rows, the induced `s` candidate set is at least
10x smaller than the direct `p` candidate interval for the same supplied record.
It does not claim any source for the supplied interval or any conclusion beyond
the W01 catalogue rows.

## Paper Effect

This strengthens the paper integration path by converting W01 from a catalogue
artifact into a self-contained proof/certificate note. Recommendation:
continue to paper integration.
