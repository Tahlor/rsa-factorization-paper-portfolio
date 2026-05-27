# Dead-End Ledger

Record failed pivots, negative results, blockers, and whether each item is a
useful paper result or only an execution obstacle.

## 2026-05-23T21:56:25Z - P269 Digest Mismatch Preserved

Type: useful paper blocker, not an execution obstacle.

P294-W01 preserves the P269 P259-report manifest digest mismatch as a
fail-closed provenance blocker. Expected SHA256:
`e7e3b283d5a43c57d41c2ca486b08ebc3e804f6867684d2469d4cd4bc210c678`; actual
SHA256: `e00b2417129388767bc0221df9cf81db7f70d4b4a84a09991f6d47af8d09184b`.
The mismatch does not block the P294 matrix claim because the claim explicitly
carries it as a blocker class, but it prevents describing P259/P269 provenance
as cleanly manifest-backed.
