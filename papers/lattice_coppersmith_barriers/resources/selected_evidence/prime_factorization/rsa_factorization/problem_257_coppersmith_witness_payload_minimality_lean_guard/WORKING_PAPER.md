# Working Paper

This draft now has one checked W01 claim in `CLAIMS.yaml`; the problem is
closed as goal achieved and recommended as section material.

## Working Thesis

The intended contribution is a small formal guard for Coppersmith-readiness
intake: public rewrites, template/source declarations, monomial budgets, witness
source declarations, and deleted witness or endpoint payload rows should fail
closed as public factorization evidence. A row may be treated as endpoint or
root-recovery evidence only when an explicit endpoint certificate and
root-recovery-ready witness payload are retained, or when the worker records an
equivalent explicit witness payload condition.

## Evidence Status

W01 ties its promoted claim to a replay report, compact mapped-label table,
Std-only Lean file, manifest entry, and named P168/P176/P192/P243 predecessor
artifacts.

The checked result is finite: the replay verifies exact predecessor counters,
maps 4098 P243 mutation/control rows into the closed P257 vocabulary with zero
unmapped labels, and observes zero endpoint-ready/root-recovery-ready rows
after mapping. The Lean guard proves denied standalone labels are not
endpoint/root-recovery evidence and that allowed endpoint/root-recovery
evidence requires both explicit endpoint-certificate and root-recovery-ready
witness evidence.

This remains a guard/negative-boundary artifact. It does not claim hidden
leakage, public-N factor recovery, Coppersmith execution or theorem progress,
lattice reduction success, GNFS relevance, asymptotic speed-up, or practical
RSA breakage.
