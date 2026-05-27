# Working Paper

## Evidence Snapshot

P132-W01 supports a finite certificate-permission boundary for retained local
rows. The CPU artifact joins 4 P011 certificate fixtures, 10 P091
payload-normal-form rows, 23 P102 provenance rows, and 176 P115
source-family rows. The replay records zero expected-outcome drift, zero
joined-row mismatches, and zero inherited unsupported public-discovery rows.

The checked Lean file states a small `PublicDiscoveryPermission` predicate:
an accepted row has public-discovery permission only when its payload shape is
a public candidate and its retained provenance/source label permits public
discovery. The checked fixture theorems reject factor-seeded
verification-only, verification-only accepted, malformed/rejected, explicit
side-information endpoint, and transfer-only labels. This is a permission
boundary for retained rows only, not a factor-discovery theorem.

## Manager Closure

P132 is closed as a goal-achieved section/appendix result. The useful claim is
fully bounded by the W01 CPU report, manifest, and checked Lean theorem names:
proof-carrying factor certificates can verify supplied factor material without
licensing public-discovery language unless retained provenance explicitly
permits it. No additional solver work order is opened because the remaining
work is paper packaging or an optional row-encoding bridge.
