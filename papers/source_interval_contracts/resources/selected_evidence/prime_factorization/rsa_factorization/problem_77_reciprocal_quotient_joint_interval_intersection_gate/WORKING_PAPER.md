# Working Paper

This draft remains claim-sparse until `CLAIMS.yaml` contains checked P077-local
evidence.

## Setup

P077 studies explicitly supplied side information for balanced toy RSA-style
semiprimes. The two sources are the P019 reciprocal leak rows
`floor(2^T / p)` and quotient leak rows `floor(2^U * q / p)`, each already
given a single-source interval composition check in P063.

## W01 Evidence

`P077-W01-joint-interval-intersection-gate` pairs all 396 matching P019
reciprocal/quotient rows under the full work-order key. The replay recomputes
both P063 single-source intervals from the P019 leak bands and finds zero
endpoint, width, or expected-factor-containment mismatches before intersecting
the intervals.

All 396 joint intervals are nonempty and contain the true p. The joint width
minimum, median, and maximum are 1, 498554.0, and 72499612621435. The ratio of
joint width to the best P019 single-source/direct baseline has minimum,
median, and maximum 0.1408847078610585, 1.0, and 1.0. The result is therefore
best described as direct interval intersection over supplied side information.

Lean checks `P077.joint_interval_membership_iff_sources`, which states that
membership in `[max lo1 lo2, min hi1 hi2]` is equivalent to membership in both
source intervals.

No RSA break, public leakage, or asymptotic speed-up claim is promoted.

## Manager Closure

Manager synthesis on 2026-05-22 closes P077 after W01. The checked contribution
is a finite supplied-leakage barrier: matching reciprocal and quotient hints
compose by direct interval intersection, and the exact intersection theorem is
the only promoted formal surface. Packaging-only work is not kept as an active
solver route.
