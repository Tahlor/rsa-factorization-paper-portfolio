# Status

Current State: closed by manager synthesis 2026-05-22T13:07:39Z after P087-W01
met the original Lean/CPU success metric. The reusable normal-form gate
artifact is available under
`workstreams/P087-W01-certificate-offset-normal-form-gate/`. No new solver work
order is opened.

Latest Evidence Reviewed: P033 supplies a finite source/precondition gate for
supplied public `k*N` square-congruence certificates and emits 5 accepted
Lean-ready rows, but those rows are square-congruence transfer metadata rather
than exact Fermat offset rows. P034 proves the supplied factor-pair Fermat
offset identity and replays 240 retained P017 multiplier rows with zero
mismatches. P069 proves the same-parity minimum-midpoint first-success theorem
and replays the same retained rows with zero minimum-offset mismatches.

Latest P087 Evidence: `certificate_offset_normal_form_gate.lean` checks locally
and proves exact-row-to-offset and minimum-midpoint first-success theorem names
without placeholder tokens. The CPU report covers 12 P033 fixture rows, 5 P033
emitted precondition rows, and 240 joined P034/P069 retained rows. It reports
zero P033 source/gate/emitted-row mismatches, zero selected square-found
P034/P069 first-offset/minimum-offset mismatches across all 51 square-found
rows, and no first mismatch.

Manager Verification 2026-05-22T13:07:39Z: reran the W01 Lean check, scanned the
W01 workstream for `sorry`/`admit`/`axiom`/`unsafe` placeholders, reran the
classifier with `--self-test --write-json`, validated the report JSON, and
verified the four manifest SHA256 digests for the Lean file, classifier, report,
and result note. The replay again reported P033 rows=12, P033 emitted=5,
P034/P069 joined=240, selected square rows=51, and mismatches=0. The placeholder
scan returned no matches.

Decision: close P087 as a completed reusable normal-form gate. The useful gap
was not a new multiplier search; it was a joined classifier/theorem boundary
that says exactly when a supplied multiplier certificate is an exact Fermat
difference-of-squares row and when it is only square-congruence transfer
evidence. A packaging follow-up would duplicate the already recorded
`PAPER_PLAN.md`, `WORKING_PAPER.md`, `CLAIMS.yaml`, W01 result note, and report
rather than add a new checkable RSA-factorization claim.

Next Action: none for this closed problem. Let the scheduler/researcher backlog
refill the active slot. Reopen only for a distinct RSA-specific supplied
certificate normal-form gap with a named source row, theorem statement, and
CPU-local or Lean-checkable success metric.

Blocker: none recorded. The route is closed because the success metric is met
and no non-duplicative follow-up remains inside the claim boundary. No public
multiplier discovery, Coppersmith/lattice work, GNFS tuning, remote compute,
GPU, paid API, private credentials, or practical RSA-break claim is in scope.
