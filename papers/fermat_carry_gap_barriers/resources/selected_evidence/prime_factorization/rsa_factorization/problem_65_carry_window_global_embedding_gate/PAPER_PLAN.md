# Paper Plan

## Target Shape

A finite bridge table showing when local carry-window ambiguity persists under adjacent global prefix constraints.

## Core Claim

W01 evidence supports a bounded negative claim: in the named CPU-local
benchmark, selected P008 local carry-window completions did not survive a real
adjacent P021-style public prefix check on generated 24/32/40-bit semiprime
rows. The only survivor rows are start-0 lower-bit P008 duplicates. No factor
recovery claim is available.

## Baseline

- P008-W04: all-width local WECP-w ambiguity theorem for lower product bits of
  21, local windows only.
- P021-W02: carry-prefix branch-growth barrier for generated balanced
  semiprimes, including early two-successor behavior and cutoff rows.
- P060-W03: checked local recurrence wrapper for the early-column two-successor
  shape.

## Figure/Table/Theorem Plan

- W01 bridge table: bit size, sample id, window start, width, number of
  public-prefix live states entering the window, local witness tested,
  witness-survival count, failure reason, branch count, and arithmetic
  consistency mismatch count.
- Optional follow-up only if W01 is clean: a small theorem or proof note stating
  the exact public conditions under which a local witness can be attached to a
  prefix state without hidden factor labels.

## Reviewer Risks

- A positive row may be only the original P008 lower-bit local witness in
  disguise; W01 must label such duplicate rows and avoid promotion.
- A successful embedding may use generated factor labels to choose a prefix
  state; W01 must separate sample generation/checking from public-state
  pruning.
- A null result is still useful only if failure reasons distinguish public
  window-bit mismatch, carry-boundary mismatch, and top-bit/global-prefix
  filtering.

## Closure

Manager review 2026-05-22T08:57:22Z closed P065. W01 did not produce a
positive finite bridge table beyond P008/P021/P060, and a successor order would
be duplicate theorem-table packaging or scope widening. The useful paper unit is
the bounded negative bridge table and its failure-reason taxonomy.
