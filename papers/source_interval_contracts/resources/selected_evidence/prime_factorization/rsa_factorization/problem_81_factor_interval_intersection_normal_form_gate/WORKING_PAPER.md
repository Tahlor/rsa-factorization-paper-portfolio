# Working Paper

This draft is intentionally sparse. Promoted claims below are tied to
`CLAIMS.yaml` and W01 evidence.

## Normal-Form Gate

W01 checks the interval-intersection step independently of any leakage source:
if a candidate factor `p` lies in two closed Nat intervals, then it lies in the
closed intersection with endpoints `max lo1 lo2` and `min hi1 hi2`. The checked
Lean theorem names are `P081.closedInterval_intersection_contains` and
`P081.closedInterval_intersection_contains_with_product_context`.

## Finite Replay Table

The deterministic W01 replay normalizes retained supplied rows into a source
`p` interval, a declared or retained direct `p` interval, and their closed
intersection.

| Field | Value |
| --- | ---: |
| rows covered | 91 |
| P067 rows | 90 |
| P068 rows | 1 |
| P067 `ratio_band_q_over_p` rows | 45 |
| P067 `p_interval_band` rows | 45 |
| endpoint mismatches | 0 |
| candidate-count mismatches | 0 |
| direct-recovery mismatches | 0 |
| expected-factor containment mismatches | 0 |

The replay uses only retained P067 ratio/direct interval fields and the P068
selected row's retained `direct_p_interval`. This remains supplied
side-information accounting and direct enumeration evidence, not a public
modulus leakage or practical attack claim.
