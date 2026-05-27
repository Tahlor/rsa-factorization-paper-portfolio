# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Candidate Formal Barrier Shape

Target theorem shape: for balanced `m`-bit odd factors and columns
`1 <= k <= m-2`, the public schoolbook carry-prefix equation has the new bits
`p_k` and `q_k` only through `p_k + q_k`. Once all older prefix bits and the
incoming carry are fixed, exactly two of the four possible pairs satisfy the
public parity equation for column `k`. The resulting carry is then determined
by the same recurrence.

This would formalize the P021-W02 explanation of early live-state doubling. It
does not assert that the factors are recovered, that later columns remain
unfiltered, or that all possible carry/SAT encodings have the same behavior.

## W01 Evidence

W01 provides a checked finite skeleton for the parity-successor core:
`two_successors_for_public_parity` proves that any fixed old-prefix parity and
public column parity induce exactly two compatible Boolean assignments for the
new bit pair, and `next_carry_is_recurrence_value` ties a chosen pair to the
defined carry recurrence value. This is not yet the full balanced `m`-bit
schoolbook summation theorem.

The P021 replay covers all eight W01 rows with zero mismatches. The 24-bit and
32-bit rows complete and first deviate from exact doubling at the top-bit
column; the 40-bit and 48-bit rows cut off at column 18 with 262144 live states
and zero nonpublic forced-bit fraction. These facts support a branch-growth
barrier note, not a factor-recovery or solver-performance claim.
