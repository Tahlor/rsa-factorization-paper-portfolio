# P084-W02 Denominator-Endpoint Bridge Appendix

## Scope

This appendix packages the checked P084-W01 bridge from supplied
denominator-free CFRAC aggregate rows to endpoint classification. The bridge
starts from supplied denominator-free CFRAC aggregate rows and checks endpoint
classification; it does not generate relations, discover dependencies, improve
smoothness yield, tune GNFS, or claim practical RSA breakage.

## Source Evidence

The source report is
`problem_84_cfrac_denominator_endpoint_bridge_gate/workstreams/P084-W01-denominator-endpoint-bridge-gate/p084_denominator_endpoint_bridge_report.json`.
It contains exactly two rows and zero expected-vs-observed mismatches.

The accepted row is
`w04_compact_repair_32-0_factor_recovery_sample_0` over `N=2386591561` with
`x=2162071595`, `y=1811955009`, and
`x^2 mod N = y^2 mod N = 489482672`. Endpoint classification records minus gcd
`47609`, plus gcd `50129`, selected branch `minus`, and reason
`selected_branch_nontrivial_factor`.

The rejected row is
`w03_original_malformed_32-0_factor_recovery_sample_0` over the same `N` and
`x`, with `y=2097791289`. It has `x^2 mod N = 489482672` and
`y^2 mod N = 2375084726`, so the bridge rejects it before endpoint
classification with reason `SQUARE_CONGRUENCE_MISMATCH`.

## Appendix Table

The machine-readable table is
`p084_w02_appendix_table.json`. It is derived directly from the W01 report and
is verified by `verify_p084_w02_appendix_table.py`. The verifier fails closed if
the W01 report is missing, invalid JSON, does not contain exactly two rows, does
not have zero mismatches, or if any table field disagrees with the W01-derived
value.

## Theorem Boundary

W01 already checks the finite supplied-fixture theorem names
`p084_w01_denominator_free_square_congruence`,
`p084_w01_denominator_free_minus_nontrivial_endpoint`, and
`p084_w01_denominator_free_minus_nontrivial_factor`. W02 adds no new Lean theorem
name because cross-problem import composition would only duplicate the W01
standalone finite theorem for this appendix package.
