# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## P010-W01 Empirical Catalogue

Evidence: `workstreams/P010-W01-symmetric-leakage-threshold-catalogue/symmetric_leakage_threshold_results.json`.

The first catalogue uses seed `20260521181313` to generate three balanced
RSA-style semiprime samples for each N bit size `32, 48, 64, 80, 96`. For each
sample, it records high-bit and low-bit truncation rows for `p+q`, `phi(N)`,
and `|p-q|` over the configured known-bit grid `0, 1/4, 1/2, 3/4, full`.

The generated JSON contains 450 rows. Each row records the leak type,
truncation side, known bits, total leak bits, candidate-space size or cap lower
bound, candidates tested, runtime, recovery status, direct exact-discriminant
baseline, Coppersmith-style accounting proxy, and collision-witness status.
All exact-discriminant baseline checks recover in the generated table.

The collision catalogue contains 26 bounded witnesses across distinct
same-size generated samples. These witnesses are side-channel ambiguity only:
they are not ambiguity for a fixed `N`, where an exact tested value of `p+q`,
`phi(N)`, or `|p-q|` determines the factor pair through the discriminant
identity.

No row in the generated table marks the Coppersmith-style accounting proxy as
justifying follow-up shift synthesis. This supports using the result as a
direct-enumeration barrier catalogue or as input to a narrow proof skeleton,
not as a claim of practical factorization.

## P010-W02 Exact Symmetric Leak Semantics

Evidence: `workstreams/P010-W02-exact-leak-semantics-proof-note/exact_leak_semantics_note.md`.

For a fixed RSA-style semiprime `N = pq`, exact symmetric leak candidates are
factor-equivalent only after the corresponding integer checks accept. An exact
sum candidate `s0` is tested by requiring `s0^2 - 4N` to be a nonnegative
square and requiring the parity conditions that make
`(s0 - r) / 2` and `(s0 + r) / 2` integer factors of `N`. An exact `phi(N)`
candidate is first converted to the sum candidate `s0 = N - phi0 + 1`. An
exact absolute-difference candidate `d0` is first tested by requiring
`d0^2 + 4N` to be a square sum candidate before the same discriminant and
parity checks.

High-bit truncation is therefore an interval search over exact leak candidates
after fixing the known prefix, intersected with the P010-W01 feasibility
window `0 <= candidate < 2^total_leak_bits`. Low-bit truncation is a residue
class modulo `2^k` over exact leak candidates, intersected with the same
window. The benchmark's collision witnesses are collisions of truncated
side-channel descriptions across distinct generated same-size samples; they
are not multiple factorizations for one fixed `N`.

Together, P010-W01 and P010-W02 support treating P010 as a
direct-enumeration barrier catalogue. A Coppersmith shift-synthesis follow-up
would need to name a specific row family and a reproducible metric that beats
direct exact-leak enumeration; the current P010-W01 table contains no such
justified row.
