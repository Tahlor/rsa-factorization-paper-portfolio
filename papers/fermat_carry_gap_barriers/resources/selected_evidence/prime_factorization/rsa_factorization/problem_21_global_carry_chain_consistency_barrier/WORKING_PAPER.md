# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## W01 Empirical Carry-Prefix Barrier

The P021-W01 artifact implements a labeled schoolbook carry-prefix branch
counter that uses only public `N`, equal balanced factor bit-length bounds,
odd-factor constraints, and top-bit constraints during traversal. On two
deterministic generated samples each at 24 and 32 total bits, the traversal
completed exactly and left the two expected labeled factor leaves, with no
incorrect singleton inferences. On two deterministic generated samples each at
40 and 48 total bits, traversal reached the 250,000 live-state cutoff after 19
processed columns with 262,144 live states and zero nonpublic forced-bit
fraction.

This meets the W01 positive continuation metric only at the adjacent 24-bit and
32-bit sizes. The 40-bit and 48-bit cutoff rows are branch-growth evidence and
block any larger-size positive claim from this artifact alone. The result
should not be cited as an RSA break, a complete theorem for all global carry
mechanisms, or an extension of the P008 local-window theorem.

## W02 Public Recurrence Barrier

The P021-W02 note explains the early W01 live-state growth using only public
schoolbook recurrence data. With balanced `m`-bit odd factors, columns
`1 <= k <= m-2` introduce `p_k` and `q_k` only through the parity term
`p_k + q_k`, because `p_0 = q_0 = 1`; all other terms in the column equation
are fixed by the current live prefix and carry. Thus each live prefix has
exactly two parity-compatible successors until the balanced top-bit constraint
at column `m-1` or a later carry equation filters it.

This matches the W01 rows. The 24-bit rows double through column 10 and first
stop at top-bit column 11. The 32-bit rows double through column 14 and first
stop at top-bit column 15. The 40-bit and 48-bit rows double through column 18
to 262,144 live states, hit the W01 live-state cutoff, and record zero
nonpublic forced-bit fraction at that cutoff. The supported paper conclusion is
a branch-growth barrier for this carry-successor route, not a proof-skeleton
continuation or scaling factor-bit recovery claim.
