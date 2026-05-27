# Paper Plan

Working title: Automated RSA Coppersmith Shift Synthesis

Target contribution:

- A catalogue of RSA-derived multivariate small-root systems with exact
  monomial, bound, and shift-set accounting.
- A reproducible comparison against current automated Coppersmith baselines.
- Either a new candidate system that improves a small-instance recovery region
  or a precise barrier explaining why the attempted system collapses to known
  partial-information attacks.

Claim boundary:

No practical RSA breakage may be claimed unless a named modulus is factored or
a general theorem proves recovery in a new parameter regime.

First artifact:

The first artifact is a CPU-only scorer and manifest for candidate polynomial
systems. It should be useful even if later lattice reduction fails.

Current proof status:

P001-W04 formalized the overlap barrier behind the retired hybrid
side-information system. The paper can use this as a compact Lean-checked
certificate that gap-residue moduli already implied by known factor residues
provide no pre-divisibility pruning.

P001-W06 consolidated the public-source ambiguity for odd gap residues. The
paper can state the compatible gap set
`{b-a mod m : a*b == N mod m}` and the uniqueness condition required before
public `N` plus `p mod 2^16` could source `(q-p) mod m`.

Latest source gate:

P001-W06 checked the P001-W05 modulus-257 source gate exactly. Public `N` and
the currently modeled low-bit information do not determine `(q-p) mod 257` on
the generated samples: each modulus-257 row leaves 129 compatible gap residues,
and the true gap is included but not unique. No lattice follow-up is promoted
from public `N` plus `p mod 2^16` alone.

No-leak rewrite barrier:

P001-W07 closes the remaining P001-W01 partial barrier for
`centered_fermat_gap_uv`, `residue_lifted_fermat_zv`, and
`sqrt_factor_offsets_rs`. The paper can state that these systems are
Fermat/product rewrites: their variables are the Fermat midpoint offset,
half-gap, factor offsets around `ceil_sqrt(N)`, or a lift by an explicitly
assumed residue `rho = u mod 105`. The checker verifies on deterministic 32-,
36-, and 40-bit balanced semiprime samples that candidate reduction comes only
from the explicit residue assumption, Fermat perfect-square testing, or
divisibility testing. This is a bounded barrier claim, not a Coppersmith
recovery theorem.

Next task boundary:

Do not create another odd-component lattice order unless a separate independent
source for `(q-p) mod m_odd` is named, or a different RSA-specific polynomial
system is defined with a CPU-local success metric.

Active work order:

None recorded for problem_1 after P001-W07. The 2026-05-21T17:39:10Z manager
review closed the problem instead of issuing P001-W08 because no current
artifact names a new RSA-specific polynomial system or a separate independent
side-information source. The paper line should remain a bounded
barrier/classification note unless one of those inputs exists.
