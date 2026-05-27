# Dead End Ledger

## P003-W01 Smoothness Bottleneck

Result: The first harness found dependencies and factors only on 32-bit toy
semiprimes. Under the same bounded settings, it found no dependencies at 40 or
48 bits.

Status: Partial barrier, not a full closure. The prime-product proxy does
increase relation counts over `U=1` on some samples, but the smoothness
bottleneck appears immediately as bit size rises.

## P003-W02 Parameter Sweep Bottleneck

Result: The bounded sweep covered 40 rows across 32, 40, 48, and 56 bit
semiprimes. Relation yield dropped from 9.670 per 100k candidates at 32 bits to
1.128 at 40 bits, 0.174 at 48 bits, and 0 at 56 bits. The largest dependency
and factor recovery were 40-bit toy semiprimes.

Status: Stronger partial barrier. More CPU alone is not justified until the
certificate and smoothness model are formalized or the proxy gains a new
relation-generation mechanism.

## P003-W04 Smoothness-Bottleneck Barrier Note

Result: The barrier note combined the P003-W02 relation sweep with the P003-W03
Lean certificate. It identifies relation scarcity as the first bottleneck:
48-bit samples produced only two total relations and no dependencies, and
56-bit samples produced no relations. The Lean certificate verifies only the
downstream condition that a strictly nontrivial gcd from a square-congruence
candidate is a genuine factor.

Status: Useful negative evidence for the bounded prime-product multiplier
proxy. The proxy should be paused unless a new mechanism predicts and produces
higher smooth-relation yield under falsifiable CPU-local criteria.

## 2026-05-21 Route Closure

Result: Manager rechecked P003-W01 through P003-W04 and closed the active
problem route. The current artifacts support a bounded barrier only: P003-W02
relations collapse by bit size, P003-W04 identifies relation scarcity as the
first bottleneck, and P003-W03 verifies only the downstream nontrivial-gcd
certificate boundary.

Status: Closed. Do not issue more work on the same multiplier proxy. Revival
requires a distinct RSA-specific CPU-local relation-generation mechanism with
predeclared comparison criteria against P003-W02.
