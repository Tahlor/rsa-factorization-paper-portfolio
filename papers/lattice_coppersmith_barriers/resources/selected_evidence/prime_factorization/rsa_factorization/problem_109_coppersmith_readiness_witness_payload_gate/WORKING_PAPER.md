# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## W01 Witness-Payload Gate

The W01 artifact joins the retained P085 readiness rows, P097 positive-control
fixture rows, and P079 support/sumset replay rows into one finite row schema.
The generated report classifies 26 rows: 12 from P085, 7 from P097 fixtures,
and 7 from P079 replay.

The checked result is negative and bounded. All 26 rows lack an explicit
root-witness source and endpoint certificate, so the payload gate returns
`reject_missing_witness_payload` for every row and returns zero
`root_recovery_ready` rows. The report also checks that zero declared-source-only
rows and zero direct-baseline-dominated rows are labelled
`root_recovery_ready`.

This supports an appendix-style barrier statement: source/support/formal
coverage and direct-baseline fields are not enough to promote a
Coppersmith-readiness row to root-recovery-ready status without an explicit
witness payload. The artifact does not claim lattice reduction success,
Coppersmith root recovery, endpoint factorization, ordinary-RSA leakage,
practical RSA factorization, or an RSA break.
