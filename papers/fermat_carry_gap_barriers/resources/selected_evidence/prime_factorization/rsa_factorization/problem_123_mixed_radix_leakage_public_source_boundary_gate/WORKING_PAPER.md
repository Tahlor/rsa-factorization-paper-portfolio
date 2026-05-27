# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Draft Shape

The likely publishable unit is a short source-boundary section. It should say
that exact reconstruction or candidate-set reduction is meaningful only after
an explicit source supplies residues, prime bits, or phi intervals; it should
not be framed as public-N leakage or as a Coppersmith recovery result.

## W01 Evidence Summary

The W01 classifier joins 1,253 rows from P012, P020, P043, P071, and P096. It
classifies 4 rows as `independent_public_hint`, 18 as
`supplied_bit_interval`, 1,129 as `supplied_mixed_radix_residue`, 92 as
`phi_intersection_side_information`, and 10 as
`unsupported_coppersmith_handoff`. The four independent-public-hint rows are
exactly the P020 rows labeled `independent_small_root_input`; no supplied
mixed-radix, supplied-bit, or mixed p-bit/phi row is classified as an
independent public hint.

## Manager Close Summary

The section claim is finite and source-boundary only. W01 supports saying that
the retained supplied-source rows do not become public-N Coppersmith hints, and
that the public-product rewrite controls are unsupported handoffs. It does not
support ordinary public-modulus leakage, side-channel discovery, Coppersmith or
lattice speed-up, root recovery, GNFS relevance, private-key recovery, or a
practical RSA break.
