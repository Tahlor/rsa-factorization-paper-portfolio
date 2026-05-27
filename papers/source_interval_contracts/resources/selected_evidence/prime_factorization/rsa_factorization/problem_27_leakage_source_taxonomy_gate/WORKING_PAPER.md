# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Draft Scope

P027 is a methods-appendix candidate, not a factoring algorithm. The intended
artifact is a checked taxonomy that routes RSA leakage-source proposals to the
proper baseline before solver work is launched. The taxonomy should distinguish
public rewrites, exact certificates, direct intervals, CRT/direct enumeration,
redundant overlaps, and declared independent sources.

## W01 Taxonomy Result

The W01 checker classifies 40 named templates from P001, P010, P012, P019, and
P020 with zero expected/observed mismatches. The checked taxonomy routes public
`N` rewrites to public-product rejection baselines, exact symmetric leaks to
certificate checks, truncated symmetric and reciprocal/quotient leaks to direct
interval enumeration, mixed-radix residues to CRT/direct enumeration, redundant
low-bit/gap overlaps to source-gate rejection, and explicitly declared
independent sources to provenance-gated controls.

This paragraph is bounded by `CLAIMS.yaml` entry `P027-C01` and the W01 JSON
report. It is not a factoring algorithm or an ordinary-RSA leakage claim.

## Methods Appendix Table Shape

The reusable table source is
`workstreams/P027-W01-leakage-source-taxonomy-json/leakage_source_taxonomy_report.json`.
Each row records the source model, declared public symbols, declared external
sources, RSA semiprime relevance, taxonomy class, recommended baseline, stop
rule, evidence path, expected/observed class check, and claim boundary. The
manager closure audit confirmed 40 rows, zero mismatches, zero rows missing
evidence/baseline/stop-rule/boundary fields, all seven required taxonomy
classes, and preserved P020 rewrite witnesses for all 23 inherited P020 rows.

The methods appendix claim should be stated narrowly: before launching solver
work, a proposed RSA leakage-source model can be routed to one of the recorded
baselines when it matches these artifact-backed templates. The table does not
classify arbitrary future sources by judgment, and it does not assert that
ordinary RSA moduli leak any declared side information.

## Closure

P027 closes as a reusable taxonomy gate after W01. Further work inside this
folder would either duplicate paper packaging or broaden into source collection
without a new RSA-factorization claim boundary.
