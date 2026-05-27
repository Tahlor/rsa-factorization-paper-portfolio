# Handoff

P050 is closed by manager review 2026-05-22T07:20:59Z. Read `PROBLEM.yaml`,
`STATUS.md`, `CLAIMS.yaml`, W01 `RESULT.md`, W02 `RESULT.md`, and the closure
review first.

`workstreams/P050-W01-approx-phi-interval-catalogue/` now contains the first
deterministic JSON catalogue for supplied intervals `phi_hat +/- E`, recording
induced `s=p+q` intervals, discriminant-square candidates, direct
p-enumeration counts, and P030 exact-phi sanity rows.

`workstreams/P050-W02-supplied-phi-interval-certificate-note/` now contains a
self-contained supplied-phi interval certificate note and RESULT. The note
proves the interval mapping, states the discriminant-square certificate,
preserves the W01 direct `p` baseline semantics, and extracts exactly the 22 W01
generated rows clearing the predeclared 10x direct-baseline gate.

Manager closure decision: do not create P050-W03. W01 meets the declared
catalogue metric and W02 supplies the paper-facing certificate boundary. Any
later paper work should cite these artifacts directly; do not reopen P050 for
ordinary public-modulus leakage, side-channel acquisition, Coppersmith/lattice
work, GNFS, GPU/remote-compute, or practical-break claims.
