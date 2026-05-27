# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## P184-W01 Checked Appendix Claim

The P184-W01 replay is a finite certificate-hygiene result over retained local
artifacts, not a factoring result. It composes P073/P098/P110/P122/P144/P165
and P166 rows into a fail-closed endpoint-payload kernel. The checked artifact
contains 345 P184 rows: 3 allowed endpoint-permission rows and 342 denied rows,
with zero inherited drift, zero invented provenance rows, and zero denied
constructors promoted as allowed.

The accompanying Std-only Lean bridge proves denial lemmas for
supplied-mask-only, public-discovery-only, unsupported, endpoint-payload-missing,
relation-join-without-strict-replay, and source-drift/unknown constructors, and
proves that any allowed P184 row carries retained dependency/relation evidence,
accepted endpoint payload, accepted nontriviality, exact join/provenance
evidence, predecessor endpoint permission, and zero inherited drift.
