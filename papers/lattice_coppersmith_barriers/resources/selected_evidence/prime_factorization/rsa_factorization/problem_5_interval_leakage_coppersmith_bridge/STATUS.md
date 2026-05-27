# Status

Current State: Closed by manager review 2026-05-21T18:02:04Z. P005-W01 is
complete, the route has reached its recorded stop condition for the named
midpoint and gap interval leakage models, and no P005-W02 is issued.

Latest Artifact Assessment: `P005-W01-interval-leakage-catalogue` produced a
deterministic CPU-local catalogue with 15 balanced semiprime samples at bit
sizes 32, 48, 64, 80, and 96; two leakage models; three interval half-widths;
and 90 total rows. Direct interval enumeration recovered the factors in every
row. No named Coppersmith-style proxy row cleared the required comparison of
feasible accounting plus at least 10x improvement over direct Fermat interval
enumeration.

Supported Statement: for the tested midpoint interval around `a=(p+q)/2` and
gap interval around `g=q-p`, the finite catalogue supports a bounded
Fermat-dominance barrier under the harness's proxy metric. This is not a
claim about ordinary RSA moduli and not a completed Coppersmith attack.

Next Action: none for this closed problem. Let the scheduler refill the active
slot from the researcher backlog. Reopen only if a future candidate supplies a
materially different explicit interval source, a named RSA semiprime claim
boundary, and a CPU-local comparison that can beat direct Fermat enumeration
before any lattice synthesis work is proposed.

Blocker: no distinct solver-ready leakage model is recorded beyond the tested
midpoint and gap intervals. More CPU on the same proxy catalogue is closed.
