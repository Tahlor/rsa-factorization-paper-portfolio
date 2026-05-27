# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Manager Scope Note 2026-05-22

The intended contribution is a finite gate: relation-yield artifacts should not
be treated as certificate evidence until their parity rows cross a dependency
rank threshold and the resulting square congruence/gcd branch is checked. The
first artifact is empirical and CPU-local. It should produce a compact table for
one P014 source row and one P018 source row, then stop or recommend a paper-note
packaging step.

## W01 Empirical Table

The first replay artifact supports a bounded appendix table, not a general
theorem. P014 `32-0` crosses a dependency threshold at relation index 8 and its
first dependency gives a nontrivial certificate for
`2386591561 = 47609 * 50129`. P018 `32:0:uniform_residue_blake2b` crosses a
dependency threshold at relation index 32, but the checked gcd branches are
trivial. P018 `56:0:fermat_midpoint_offsets` scans 11 smooth relations and
keeps rank 11, so it does not reach a dependency threshold under the source
budget.

The paper claim should therefore emphasize the gate separation: relation rows
can show rank-threshold behavior, but a threshold crossing is not the same as a
nontrivial factor certificate.

## Appendix Packaging TODO

Package the W01 table into a short finite-gate appendix note. The appendix
should cite the W01 report as evidence, preserve the exact row identifiers and
parameters, and state that P023 supplies only the compact dependency-certificate
endpoint rather than a rank-threshold table. No new claim should be added until
the packaging artifact exists.
