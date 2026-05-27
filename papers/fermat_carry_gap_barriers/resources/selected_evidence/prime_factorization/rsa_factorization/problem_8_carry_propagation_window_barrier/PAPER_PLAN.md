# Paper Plan

## Target Shape

A precise barrier note for bounded-window carry propagation in semiprime multiplication, with reproducible traces and optional Lean lemmas.

## Core Claim

Current artifact-backed claim: in the P008-W01 WECP-w benchmark on generated
balanced semiprimes with total `N` bit sizes 16, 17, and 18, fixed windows 2,
3, and 4 do not expose additional factor-bit side information beyond the
width-1 baseline, representative local windows retain multiple compatible
completions, P008-W03 verifies a local ambiguity family for exact schoolbook
windows of widths 2 through 10, and P008-W04 proves that same local family for
all widths `w >= 2`. This supports a bounded local-window ambiguity barrier for
the named WECP-w setting, not a theorem for all propagation rules or full RSA
factorization constraints.

## Baseline

Primary baseline: direct width-1 schoolbook column propagation using public
`N`, odd-factor constraints, and balanced bit-length constraints, with no SAT
search or factor-equivalent leakage.

Secondary context: carry-SAT and multiplication encodings may solve toy
instances, but this track measures whether a fixed local propagation rule alone
creates usable factor-bit side information.

## Figure/Table/Theorem Plan

- Table: bit size, sample id, window width, inferred `p`/`q` bits over baseline,
  contradictions, unresolved entropy proxy, runtime, and whether the true
  factors remain compatible.
- Table: representative P008-W01 ambiguity witnesses for widths 2, 3, and 4,
  including product columns, boundary carries, and differing factor-bit
  assignments; drafted in `P008-W02-finite-window-ambiguity-note`.
- Figure: inferred factor-bit fraction versus window width for balanced
  semiprime samples.
- Theorem: P008-W04 proves an all-width local ambiguity theorem for exact
  WECP-w schoolbook windows on the lower `w` bits of 21. The theorem is local
  only and does not prove a global theorem for all semiprime multiplication
  constraints.

## Reviewer Risks

- Propagation improvements on tiny instances may be artifacts of bit-length or
  endpoint constraints rather than a general side-information source.
- A local ambiguity benchmark is not a proof for all fixed-window propagation
  rules unless the worker isolates a clean finite statement.
- Any positive row must be separated from ordinary RSA impact; no practical
  break follows without a named modulus factorization or a proved general
  theorem.

## Next Thread To Tug

The active solver route is closed. Use the W01 benchmark table, W02/W03 finite
witnesses, and W04 all-width local theorem as the coherent barrier-note core.
The positive side-information route remains closed unless a new artifact
exceeds the 25 percent inferred-bit threshold without factor-equivalent leakage.
