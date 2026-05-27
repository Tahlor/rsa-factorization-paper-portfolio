# Handoff

Read `PROBLEM.yaml` first. P025 is closed by manager review
2026-05-22T03:52:58Z. W01 is complete.

The checked workstream is
`workstreams/P025-W01-balanced-gap-offset-lower-bound/`. It contains a
standalone Lean certificate, deterministic fixture generator, JSON fixture
table, and `RESULT.md`.

The supported theorem is finite and conditional: explicit `q = p + 2*g`,
`N = p*q`, midpoint `A`, ceil-square-root witness `s`, `m <= A`, `A <= B`, and
`2*B*m <= g*g` imply `m <= A - s`. The corollary instantiates `A <= B` from
`p <= q <= B`.

Manager decision: no new P025 solver work order is open. The checked theorem and
fixture table are sufficient for the problem's finite barrier success metric;
remaining polish belongs to downstream manuscript packaging or to a separately
scoped Fermat-barrier problem if a stronger theorem is proposed.

Put run logs in `.agent_runs/`, not here.
