# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Supplied Prime-Bit Boundary Audit

P043-W01 provides a checked 12-row source/accounting table for supplied
prime-bit Coppersmith templates and public-N rewrite controls. The supported
claim is limited to the finite audit: explicitly supplied high-bit, low-bit, and
mixed-bit prime templates are separated from public-N rewrites, and every
supplied-bit/nonpublic row has a direct enumeration baseline over declared
unknown bit widths.

The table does not support lattice feasibility, Coppersmith root recovery, RSA
factorization, public-N-only leakage, or a practical RSA break. The observed
classes are already expressible in the P027 taxonomy, so the paper question is
whether this narrower supplied-bit table is useful as a methods note or should
be closed as taxonomy-subsumed.

Manager review on 2026-05-22T06:48:40Z closes P043 as a completed finite audit:
the table is retained as bounded methods-note evidence, but no follow-up solver
or lattice work is opened because P027 already supplies the taxonomy vocabulary
for every observed class.
