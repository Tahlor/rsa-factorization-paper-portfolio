# Dead-End Ledger

Record failed pivots, negative results, blockers, and whether each item is a
useful paper result or only an execution obstacle.

## 2026-05-22T11:26:13Z - Unsupported Broader Retained-Row Replay

Decision: do not open a broader finite-row endpoint replay from the current
P073 source report.

Basis: `supplied_mask_minimality_report.json` retains two endpoint-relevant
certificate rows, P073/P036/P014 `32-0` and P073/P036/P018
`32:0:uniform_residue_blake2b`, plus one toy valid-but-nonminimal mask row
without a square-congruence endpoint certificate. W01 already replays both
endpoint-relevant rows with zero mismatches.

Classification: useful scope boundary for the paper. This is not a mathematical
blocker to endpoint classification; it prevents unsupported claims of broader
finite-row coverage.

## 2026-05-22T11:30:39Z - No Additional W02 Lean Bridge

Decision: do not open a W02 Lean bridge.

Basis: W01 already checks the theorem-shaped endpoint classifier and named
fixture theorem fragments promoted in `CLAIMS.yaml`. W02 is paper packaging;
its new checkable artifact is the replay-derived appendix table verified
against the W01 report.

Classification: useful scope boundary, not an external blocker. A new Lean file
would duplicate W01 or promote no distinct theorem.

## 2026-05-22T11:35:58Z - No Claim-Bounded W03 After W02

Decision: close P082 instead of opening another solver work order.

Basis: W01 satisfied the endpoint-classifier/replay success metric and W02
packaged it into a verified appendix table. Manager verification reran the
Lean check, replay, appendix verifier, JSON validations, placeholder scans, and
manifest SHA256 audit. The retained P073 source evidence supports exactly the
two endpoint-relevant certificate rows already covered; continuing would either
duplicate W01/W02 or require unsupported broader-row, relation-generation,
dependency-discovery, smoothness-yield, or practical RSA-break scope.

Classification: useful closure boundary, not an execution blocker.
