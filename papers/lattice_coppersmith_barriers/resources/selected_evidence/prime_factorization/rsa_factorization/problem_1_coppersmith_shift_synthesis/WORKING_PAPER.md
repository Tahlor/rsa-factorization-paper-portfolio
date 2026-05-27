# Working Paper

## Motivation

Multivariate Coppersmith attacks are one of the few classical routes where a
single-machine project can still make meaningful RSA-relevant progress. The
recent automation literature changes the search problem: instead of manually
choosing shifts for one known attack, we can enumerate semiprime-derived
systems and measure whether their monomial footprint plausibly improves a
bound.

## First Question

Can an RSA-semiprime equation, combined with balanced-prime bounds and one or
more cheap congruence facts, produce a small-root system whose required shift
set is smaller or whose predicted bound is wider than the known baseline?

## Evidence Standard

Every candidate system must record:

- variables and bounds;
- equations and moduli;
- monomial footprint;
- generated shifts;
- determinant or proxy bound;
- whether a small synthetic instance recovers the factor.

## Barrier Lemma Certificate

For the hybrid side-information schema, candidate factors have
`P = p0 + B*x` and the extra filter checks
`P*(P+gap0) == N mod M`. If `M | B`, then all candidates have the same residue
as `p0` modulo `M`. Therefore, for true side information, the filter is
constant across the scan and cannot prune candidates before testing
divisibility by `P`. P001-W04 turned this statement into the Lean-checkable
certificate
`workstreams/P001-W04-overlap-barrier-lean-certificate/overlap_barrier_certificate.lean`.

## Odd-Component Source Gate

P001-W03 preserved odd or mixed gap-residue moduli only as conditional
side-information schemas. Before any lattice experiment, the paper needs a
source gate: public `N` and the currently modeled known low bits must either
determine an independent odd component of `(q-p) mod m`, or the conditional
schema should remain blocked.

P001-W05 ran this source gate for odd moduli `[3, 5, 17, 257]` with
`B = 2^16`. For modulus 257, every generated balanced semiprime sample left 129
compatible gap residues, including the true one. Thus public `N` and
`p mod 2^16` do not by themselves source the retained P001-W03 odd gap residue
on these samples, and no lattice follow-up is promoted from that information
alone.

P001-W06 records the algebraic condition behind this gate. For odd `m`,
`gcd(2^16,m)=1`, so `p0 + 2^16*x` ranges over every residue class modulo `m`;
the low-bit information does not fix `p mod m`. The compatible public-source
set is therefore `{b-a mod m : a*b == N mod m}`. The odd gap residue is sourced
only if this set is unique. The exact checker for the recorded modulus-257
rows confirms that the set has size 129 in every row and that the true gap is
not unique.

## Remaining Rewrite Barrier

The first scorer also classified `centered_fermat_gap_uv`,
`residue_lifted_fermat_zv`, and `sqrt_factor_offsets_rs` as no-leak rewrites
or barriers. P001-W07 consolidates this into a proof note and exact checker.

For `centered_fermat_gap_uv`, the equation
`(ceil_sqrt(N) + u)^2 - v^2 = N` uses
`u = (p + q)/2 - ceil_sqrt(N)` and `v = (q - p)/2`. These are the Fermat
midpoint offset and half-gap. A candidate reduction happens only when the
standard Fermat perfect-square test is applied.

For `sqrt_factor_offsets_rs`, the equation
`(ceil_sqrt(N) + r)*(ceil_sqrt(N) + s) = N` uses
`r = p - ceil_sqrt(N)` and `s = q - ceil_sqrt(N)`. These are factor offsets,
and accepting a candidate requires divisibility testing by the candidate
factor.

For `residue_lifted_fermat_zv`, the equation
`(ceil_sqrt(N) + rho + 105*z)^2 - v^2 = N` shrinks the `u` coordinate only if
`rho = u mod 105` is externally supplied. Without that side information,
public `N` leaves all 105 residue classes available; the union of the lifted
classes is the original Fermat candidate interval.

The P001-W07 checker verifies these statements on deterministic balanced
semiprime samples at 32, 36, and 40 bits. This closes the recorded no-leak
rewrite partial barrier: these three systems do not by themselves create a
public-`N` Coppersmith target or beat known partial-information baselines.
