# Dead End Ledger

## P001 Route Closure

Result: Manager review 2026-05-21T17:39:10Z closed problem_1 after P001-W01
through P001-W07 completed. The retained odd-component side-information route
has no recorded independent source: P001-W06 confirms that public `N` plus
`p mod 2^16` leaves 129 compatible residues modulo 257 on all recorded rows.
The no-leak Fermat/product route is also closed by P001-W07: candidate
reduction comes only from explicit residue side information, Fermat
perfect-square testing, or divisibility testing.

Status: Closed active track. Do not create another solver work order for this
problem unless it introduces a different RSA-specific polynomial system with a
CPU-local success metric or records an independent odd-gap source.

## P001-W01 No-Leak Fermat/Product Rewrites

Result: The first scorer classified `centered_fermat_gap_uv`,
`residue_lifted_fermat_zv`, and `sqrt_factor_offsets_rs` as barriers or
rewrites without new information. Their footprints do not by themselves create
a small-root route for arbitrary RSA semiprimes.

Status: Closed for the three recorded P001-W01 no-leak rewrite systems by
P001-W07. These systems should not be promoted as promising RSA breaks or
Coppersmith lattice targets without new information.

## P001-W07 No-Leak Rewrite Barrier Note

Result: The proof note and checker formalized the P001-W01 no-leak rewrite
barrier for `centered_fermat_gap_uv`, `residue_lifted_fermat_zv`, and
`sqrt_factor_offsets_rs`. The note states the exact rewrites: Fermat midpoint
offset and half-gap, factor offsets around `ceil_sqrt(N)`, and the
residue-lifted Fermat equation with explicit side assumption `rho = u mod 105`.
The checker reads the P001-W01 manifest entries and verifies on deterministic
32-, 36-, and 40-bit balanced semiprime samples that candidate reduction comes
only from explicit residue side information, Fermat perfect-square testing, or
divisibility testing.

Status: Barrier/writeup closure for these recorded no-leak rewrites. This is
not a general RSA impossibility theorem, not a Coppersmith recovery theorem,
and not a factoring result.

## P001-W02 Power-of-Two Hybrid Side Information

Result: The `low_p_bits_plus_gap_lift_xd` candidate was a false positive for
lattice follow-up in the tested power-of-two model. With candidate factors
`P = p0 + B*x`, the hybrid filter checks
`P*(P+gap0) == N mod M`. If `M | B`, then `P == p0 mod M` for every `x`, so
the true side information keeps every candidate and gives no pre-divisibility
pruning.

Status: Barrier for this hybrid. Side-information Coppersmith searches should
require moduli independent of the already-known factor residue before being
promoted.

## P001-W03 Fully Overlapped Gap Moduli

Result: The independent-moduli classifier recorded the side-information schema
for known factor residues, gap residues, moduli, and independence checks. It
classified `retired_power_two_overlap` as rejected because `M | B`, giving
independent component `M/gcd(B,M)=1` and survivor ratio 1.0 on the 64-bit
sample.

Status: Dead end for lattice follow-up when the new gap modulus is fully
implied by the known factor-residue modulus. Odd or mixed moduli remain only
conditional side-information candidates when an explicit independent odd
component is supplied.

## P001-W04 Lean-Certified Overlap Barrier

Result: The P001-W04 Lean certificate proves the modular-invariance rule used
to retire the fully overlapped side-information route. If candidates are
`P = p0 + B*x` and `M | B`, then `P` and
`P*(P+gap0)` are invariant modulo `M` across every candidate index `x`.

Status: Certified barrier for the recorded `M | B` side-information filter.
This closes the proof obligation for the retired overlap model but does not
rule out conditional odd-component side information with a separately named
source.

## P001-W05 Public-N Odd Gap Source Gate

Result: The source gate enumerated all residue pairs `(a,b) mod m` satisfying
`a*b == N mod m` for odd moduli `[3, 5, 17, 257]` under the current known-low-p
setting `B = 2^16`. For `m = 257`, all four deterministic balanced semiprime
samples left 129 compatible residues for `(q-p) mod 257`.

Status: Barrier for sourcing the P001-W03 odd-component schema from public `N`
plus `p mod 2^16` alone. The odd-component schemas remain conditional and must
not be promoted to lattice work unless a separate independent source for the
odd gap residue is recorded.

## P001-W06 Odd Source Ambiguity Proof Note

Result: The proof note states the exact source-gate condition for odd `m`.
Because `gcd(2^16,m)=1`, the family `p0 + 2^16*x` reaches every residue modulo
`m`, so public `N` and the low-p-bit model determine `(q-p) mod m` only if
`{b-a mod m : a*b == N mod m}` has size one. The checker replays the P001-W05
modulus-257 rows and confirms 129 compatible gaps in every row with
`true_gap_unique` false.

Status: Consolidated barrier for sourcing the retained odd gap residue from
public `N` plus `p mod 2^16` alone. This closes the current public-source route
to a lattice follow-up; any new lattice work must name a separate independent
odd gap source or use a different RSA-specific polynomial system.
