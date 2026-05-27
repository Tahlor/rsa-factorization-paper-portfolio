# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## W01 Evidence Note

`P102-C01-finite-provenance-classification` is supported by the W01 linter
report. The report covers 23 named retained rows from P090, P091, P011, and
P030 and records zero upstream expected-outcome drift, zero P102 provenance
mismatches, and zero factor-bearing rows labelled as public-search evidence.

Paper-use boundary: this is provenance accounting for finite retained fixtures.
It supports a fail-closed table separating supplied-factor verification,
independent endpoint certificates, and explicit side-information certificates
from public-search evidence. It does not support factor discovery, relation
generation, leakage detection, speed-up, or practical RSA breakage.

## W02 Paper Table Package

The paper-facing provenance table is generated at
`workstreams/P102-W02-paper-provenance-table-packaging/provenance_table.md`
from the W01 JSON report, with a compact guard-total summary at
`workstreams/P102-W02-paper-provenance-table-packaging/provenance_summary.json`.
The package preserves the finite W01 row set: 23 rows total, with label counts
`verification_only_supplied_factor=10`,
`independent_relation_endpoint=7`,
`explicit_side_information_certificate=6`, and
`public_search_evidence=0`.

The guard totals remain zero for upstream expected-outcome drift, P102
provenance mismatches, and factor-bearing rows labelled as public-search
evidence. This table may be used only as finite provenance accounting for the
named fixtures. It does not show a method for discovering factors from public
moduli, generating relations, detecting hidden leakage, improving asymptotic or
practical factorization, or breaking RSA.

## Manager Closure Note

Manager review on 2026-05-22 closed P102 after W02. The paper-ready result is
the finite provenance table plus guard-total summary. The appropriate use is a
bounded short-note section or appendix table explaining that supplied
divisors, supplied endpoints, and factor-derived controls are verification or
side-information evidence, not public-`N` factor-discovery evidence.
