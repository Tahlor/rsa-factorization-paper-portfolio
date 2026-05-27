# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Pending Bridge

P410 is scoped to a digest-backed agreement bridge between P377 and P360. The
intended appendix value is provenance: show that P377's pre-P360 reconstruction
and current P360 theorem/source-union labels agree under recorded digests, while
public factor evidence remains limited to `mut_006`, `mut_017`, and `mut_028`.
No RSA break, certificate discovery, public-N search, or asymptotic speed-up is
claimed.

## W01 Digest Bridge

The P410 W01 artifact verifies that P377's pre-P360 snapshot and CSV form the
42-row row spine before P360 labels are parsed. The current P360 report and
table SHA-256 digests match the digests stored in the P377 report. The bridge
then attaches P360 row classes and theorem labels to the same 42 mutation ids,
with public payload permission limited to `mut_006`, `mut_017`, and `mut_028`,
P314 counts `allowed=3` and `denied=39`, complete theorem-label coverage, and
zero row-id drift, row-class drift, silent drops, invented ids, missing theorem
labels, unsupported public-search promotions, forbidden public promotions, or
predecessor digest drift. The accompanying Std-only Lean file proves the finite
bridge public-payload permission, denied/fail-closed non-public, and 42-id
coverage statements.
