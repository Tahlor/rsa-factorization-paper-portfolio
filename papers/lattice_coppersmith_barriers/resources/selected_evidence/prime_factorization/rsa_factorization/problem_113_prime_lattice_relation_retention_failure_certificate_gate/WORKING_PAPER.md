# Working Paper

## Draft Claim Boundary

The W01 artifact supports a finite retained-field classification for named
toy RSA-semiprime relation artifacts. It does not claim a new relation
generator, smoothness-yield improvement, dependency-discovery method,
lattice/CVP/GNFS speedup, asymptotic factoring theorem, or practical RSA break.

## W01 Evidence Summary

The deterministic linter in
`workstreams/P113-W01-retention-failure-certificate/retention_failure_certificate.py`
reads the local P003/P035/P036/P094 artifacts and emits a JSON report plus a
compact certificate table. The checked report covers all 40 P035 adapted P003
rows, all 3 P036 rank-threshold rows, and all 5 P094 source classifications with
zero mismatches.

The P035 rows support only aggregate relation-yield/count statements: all 40 are
classified `aggregate_only_relation_yield`, and the retained P035 `p018_gate`
flags give 0 P018-comparable rows and 0 P018 finite-gate rows. The P036 rows
retain enough named fields for `named_row_rank_threshold_replay` on all 3 rows,
but the W01 absent-field lists record 0 rows supporting strict recorded-row rank
replay or strict square-congruence/gcd endpoint certificate replay.

P094 is reused as source evidence with zero expected-vs-observed label drift.
It does not fully subsume W01 because it does not emit the 40 adapted P003/P035
rows as row-level P113 certificate records.

## Closure Note

Manager verification on 2026-05-22T22:09:34Z re-ran the W01 self-test, parsed
the report and manifest as JSON, and checked the aggregate counts against the
success metric. P113 is closed as a finite retained-field barrier result. The
recommended placement is a short section in a broader relation-artifact replay
paper, not a standalone factoring claim.
