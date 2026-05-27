# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## P005-W01 Interval Catalogue Evidence

The first checked catalogue tests explicit interval side information rather
than ordinary RSA moduli. It uses deterministic balanced semiprime samples at
32, 48, 64, 80, and 96 bits, with three samples per bit size. For each sample
it tests intervals centered at `a=(p+q)/2` and at `g=q-p`, with half-widths
`2^4`, `2^8`, and `2^12`.

The direct Fermat interval baseline recovered the factors in all 90 rows. The
catalogue records Coppersmith-style accounting proxies for the same rows, but
no proxy row satisfies the problem metric requiring feasibility plus at least
10x improvement over the direct Fermat interval count. This supports only a
bounded finite barrier for the named interval models; it is not a practical RSA
break and not a completed Coppersmith attack.

Manager closure 2026-05-21T18:02:04Z: this section is the durable paper-useful
output for P005. The active problem is closed because the finite catalogue
triggered the stop condition for the tested midpoint and gap interval models,
and no materially different interval-leakage source is recorded in the backlog.
