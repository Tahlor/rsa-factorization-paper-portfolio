# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Working Scope

P054 is a supplied side-information boundary for intervals
`phi_hat - E <= phi(N) <= phi_hat + E`. The planned first artifact checks, on a
finite deterministic row set, whether the induced `s = N - phi + 1` interval
and discriminant-square candidates provide anything beyond direct
factor-interval enumeration.

## W01 Finite Catalogue Result

The W01 artifact checks 135 deterministic supplied approximate-`phi(N)`
interval rows over balanced RSA-style semiprime samples at bit sizes 32, 48,
64, 80, and 96. The script records zero interval-arithmetic mismatches between
the induced `s = N - phi + 1` / discriminant-square path and
divisibility-checked direct `p`-interval enumeration. Every generated row
contains the true `phi` and true factor in the induced intervals, and no direct
enumeration row is capped.

Under the W01 count metric
`direct_p_candidate_space_size >= 10 * discriminant_candidate_count`, four
finite generated rows clear the gate: the 96-bit sample_id 1 rows at radii 16,
32, 64, and 128. This is count-accounting evidence for supplied intervals on
finite rows, not a claim that ordinary RSA moduli leak `phi(N)` or that the
artifact is a practical factorization method.

Exact P030 supplied-`phi` controls are included as labeled controls only and
are not used as approximate-interval speed-up rows.

## Supplied-Interval Accounting Note

W02 states and audits the exact supplied-interval accounting relationship used
by W01. For a supplied closed integer interval
`[phi_min, phi_max]`, the identity `phi=(p-1)(q-1)=N-(p+q)+1` maps the interval
to the closed `s=p+q` interval
`[N - phi_max + 1, N - phi_min + 1]`. For integer `s` in that interval,
accepted discriminant-square candidates require `D=s^2-4N` to be a square with
the right parity, and require the recovered positive integers
`(s-sqrt(D))/2` and `(s+sqrt(D))/2` to multiply to `N`.

Under the W01 non-capped direct enumeration condition, W02 checks that the
accepted discriminant-square candidates are the same unordered factor pairs as
the fully enumerated, divisibility-checked direct `p` candidates whose computed
`phi` lies in the supplied interval. The W02 audit reports zero violating rows
across 135 generated approximate-`phi` rows and four exact P030 supplied-`phi`
controls. The exact P030 rows remain controls only and are excluded from
approximate-interval speed-up evidence.

This note sharpens the certificate boundary. It remains a supplied
side-information accounting result, not a solver, public-leakage, practical
RSA-break, Coppersmith/lattice, side-channel, GNFS, GPU, or remote-compute
claim.
