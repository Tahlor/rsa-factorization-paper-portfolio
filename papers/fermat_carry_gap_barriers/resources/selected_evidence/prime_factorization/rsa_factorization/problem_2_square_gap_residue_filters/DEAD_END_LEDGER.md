# Dead End Ledger

## P002-W01 Fixed Quadratic-Residue Filters

Result: The basic filter `a^2 - N is a square modulo M` is sound but did not
show excess pruning beyond the exact period-density baseline for `M` in
`{105, 1155, 15015}` on deterministic samples.

Status: Partial barrier, not a full dead end. P002-W03 formalized the
full-period density baseline in Lean, and P002-W04 formalized the
arbitrary-interval endpoint error bound in Lean. A later empirical branch should
use information beyond a fixed residue predicate; another fixed-predicate sweep
would duplicate the current barrier unless it introduces a new theorem target.

## P002-W05 Fixed-Predicate Barrier Write-up

Result: P002-W05 packaged the P002-W01 empirical confirmation, P002-W02
soundness certificate, P002-W03 complete-period density theorem, and P002-W04
arbitrary-window endpoint bound into a bounded-barrier note.

Status: Useful negative result, not a closure of the whole problem. The fixed
predicate route is exhausted at the current claim boundary: predicates
determined only by `a mod M` provide their exact allowed-residue density up to
endpoint error. Future work should use information outside that fixed-predicate
scope or focus on polishing the short note.

## P002-W06 Short-Note Manuscript Polish

Result: P002-W06 converted the bounded-barrier material into a compact
short-note section in `WORKING_PAPER.md` and audited the theorem/proposition
dependencies against P002-W01 through P002-W05 artifacts and verification
commands.

Status: Manuscript polish, not a new mathematical claim. The limitation remains
unchanged: the fixed-predicate route is exhausted only for predicates determined
by `a mod M`; adaptive, Coppersmith-side, interval-aware, and non-residue
methods remain outside the result.

## 2026-05-21 Manager Closure

Result: The active P002 route is closed after P002-W01 through P002-W06. The
artifacts establish a bounded fixed-predicate barrier: true Fermat candidates
pass the tested quadratic-residue predicate, full periods have exact
allowed-residue density, arbitrary windows have endpoint error at most
`2 * M`, and benchmarks show no excess pruning beyond that baseline.

Status: Closed route, not a refutation of every square-gap idea. Do not assign
more fixed-predicate sweeps. Future work must supply a mechanism using
information beyond a fixed predicate of `a mod M`, with an RSA/Fermat claim
boundary and CPU-local success metric, before reopening or creating a new
problem.
