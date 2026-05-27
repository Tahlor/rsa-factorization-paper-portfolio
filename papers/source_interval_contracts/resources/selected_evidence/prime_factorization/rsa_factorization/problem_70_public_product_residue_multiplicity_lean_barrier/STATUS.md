# Status

Current State: closed by manager review 2026-05-22T09:45:24Z as a bounded
Lean-backed public product-residue source-gate artifact. The problem has the
W01 finite Lean theorem plus CPU replay evidence and the W02 checked
conditional projection-bijection theorem:
`publicProductUnit_firstProjection_bijective_of_unique_second`.

Latest Manager Assessment: no P070 worker artifact existed before W01. The
cited P022 proof note already gives the mathematical source-gate statement
that public unit product compatibility has `phi(M)` ordered pairs, and P056
gives finite CPU replay showing zero product-only `phi(M)` mismatches on 48
sample/modulus rows. W01 adds a reusable checked finite Lean predicate/theorem
fixture beyond P022 prose. W02 adds the reusable projection-bijection layer
under an explicit unique-compatible-second source-gate assumption, but the
unconditional `phi(M)` theorem remains unproved in Lean.

Completed Work Orders:

- `P070-W01-public-product-residue-multiplicity-lean-barrier`
- `P070-W02-unit-projection-bijection-lean-theorem`

Latest Worker Result: `UnitProjectionBijection.lean` imports only `Std` and
Lean-checks theorem
`publicProductUnit_firstProjection_bijective_of_unique_second`. The theorem is
general in natural `M` and public product residue `n`, and proves that first
projection from public product-compatible ordered unit pairs to unit residues
is bijective when `Nat.gcd n M = 1` and the explicit
`HasUniqueCompatibleSecond M n` unique-partner source-gate assumption is
available.

Manager Closure 2026-05-22T09:45:24Z: rechecked W01 Lean, W02 Lean, W01 CPU
replay, replay JSON syntax, manifest JSON syntax, and placeholder/unsafe-token
scan over both workstreams. The original P070 success metric is met: Lean
checks a non-singleton public product-residue theorem and CPU replay reports
zero mismatches on more than eight P056 product-only rows. W02 adds a
claim-bounded conditional projection-bijection theorem. No P070-W03 is opened:
deriving `HasUniqueCompatibleSecond M n` from gcd/unit assumptions would be a
broader modular-inverse library formalization, while P070's active
RSA-factorization route is complete as a bounded source-boundary artifact.

Next Action: none inside problem_70. Reopen only if a future manager records a
new claim-bounded Lean theorem or CPU-local replay gap that is more than
source-gate packaging.

Claim Boundary: P070-C01 is limited to the W01 finite theorem and selected P056
fixture rows. P070-C02 is limited to a conditional projection-bijection theorem
under `HasUniqueCompatibleSecond M n`. P070 does not prove an unconditional
`phi(M)` theorem and does not claim practical RSA breakage, ordinary-RSA
leakage, Coppersmith/lattice success, root recovery, GNFS improvement, or
public-product-only factor residue recovery.

Blocker: none. The route is closed because the success metric is met and no
additional narrow RSA-factorization-specific solver work order is justified.
