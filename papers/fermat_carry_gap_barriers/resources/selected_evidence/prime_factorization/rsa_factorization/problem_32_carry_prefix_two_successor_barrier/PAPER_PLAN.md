# Paper Plan

## Target Shape

A short formal barrier note for public carry-chain factoring encodings, explaining why early columns do not force private bits under balanced hypotheses.

## Core Claim

Supported bounded claim: W01 checks the finite Boolean parity-successor core in
Lean and replays the P021 W01 carry-prefix rows with zero mismatches. The
broader balanced schoolbook theorem remains a theorem target: in a balanced
semiprime multiplication prefix state where the low bits are fixed odd and the
top bits have not yet been introduced, the public column parity equation
admits exactly two assignments for the newly introduced factor-bit pair at each
live prefix. This is a branch-growth barrier, not a factor-recovery claim.

## Baseline

Baseline is P021-W01/P021-W02: public `N` carry-prefix traversal completes
24-bit and 32-bit generated balanced rows, but 40-bit and 48-bit rows hit the
250,000 live-state cutoff after early doubling with zero nonpublic forced-bit
fraction. P027 is the source-taxonomy gate for avoiding unsupported leakage
claims.

## Figure/Table/Theorem Plan

- Checked Lean skeleton for the early two-successor parity core under reduced
  public parity side conditions.
- CPU replay table comparing P032 output to P021 W01 `live_states_by_column`,
  exact completion fields for 24/32 bits, and cutoff/doubling fields for 40/48
  bits. W01 provides this in `p021_replay_summary.json`.
- Short theorem-boundary paragraph explaining why the result is only a public
  carry-prefix branch-growth barrier.

## Reviewer Risks

- P021 already contains the prose argument; P32 now adds a checkable finite
  theorem skeleton, but not the full balanced-index schoolbook theorem.
- A theorem that bakes in the P021 implementation too tightly may be a verifier
  of one script rather than a solver-independent RSA barrier.
- Exact 24/32-bit completion rows should not be promoted into a scaling
  factor-bit recovery claim because 40/48-bit rows hit the live-state cutoff.

## Next Thread To Tug

Closed as a narrow formal barrier note using W01. A full Lean theorem over the
complete schoolbook summation and balanced index side conditions remains a
possible future proof-engineering target, but it is not queued as active P32
solver work.
