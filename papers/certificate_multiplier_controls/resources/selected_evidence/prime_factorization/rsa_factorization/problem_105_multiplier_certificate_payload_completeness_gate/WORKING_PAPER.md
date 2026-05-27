# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Working Thesis

Problem 105 is a downstream certificate-completeness gate. The intended
appendix note is that supplied multiplier square-congruence certificates need
more than a source label and a modular square relation before they can support
an exact Fermat-offset claim. The W01 linter turns that thesis into a finite,
replayable field checklist over the P087/P091 source artifacts.

## W01 Evidence Snapshot

W01 produced a replayable payload-completeness linter. The checked claim is
finite: zero expected-outcome drift across the retained P087/P091 rows listed in
`CLAIMS.yaml`, and zero transfer-only rows labeled as exact Fermat-offset
evidence. The report keeps P091 as a schema-control source only and keeps the
P087 aggregate-only non-square P034/P069 rows separate from the 51 selected rows
retained in detail.

## Appendix Table Draft

Required exact-offset payload fields: source/gate status; `N`, `k`, and retained
`T = k*N` or equivalent; parity/same-parity status; ceil-square-root or
midpoint/offset data; exact square-gap witness fields; first-offset/minimum
offset agreement when applicable; and nontrivial endpoint or factor-branch
evidence. Transfer-only rows must retain their source and square-congruence
metadata while explicitly staying outside exact Fermat-offset evidence.

W01 row-count summary:

| Source class | Rows checked |
| --- | ---: |
| P033 fixture rows | 12 |
| P033 emitted precondition rows | 5 |
| P034/P069 joined rows through P087 aggregate counts | 240 |
| Selected square-found P034/P069 rows retained in detail | 51 |
| P091 schema-control fixtures | 10 |

Zero-drift summary:

| Check | Drift |
| --- | ---: |
| P087 replay mismatch fields | 0 |
| P105 per-row payload checks | 0 |
| P087 aggregate count checks | 0 |
| P091 control expected-outcome checks | 0 |
| Transfer-only rows labeled exact | 0 |

The 70 `kN == 2 mod 4` obstruction rows and 119 scan-cap-exhausted rows are
count-checked through P087 with retained examples; they are not promoted to
per-row payload-completeness evidence.
