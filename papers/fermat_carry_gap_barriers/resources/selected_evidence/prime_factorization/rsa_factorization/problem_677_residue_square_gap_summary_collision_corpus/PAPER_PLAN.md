# Paper Plan

## Target Shape

Section potential: a concrete counterexample-style construction showing that two plausible public summaries can agree while the retained CRT-lift and exact Fermat-style witnesses needed for certification remain different.

## Core Claim

Checked W01 evidence supports a finite toy-semiprime claim: 48 generated pairs
within 4773 odd toy semiprimes up to bound 25000 share both a public residue
summary token and a public square-gap summary token while retained CRT-lift
payloads and exact square-gap witnesses disagree. The claim is bounded to the
generated corpus and named predecessor controls.

## Baseline

P639 residue CRT-lift ambiguity corpus, P653 residue retained CRT-lift summary
pairing, P659 residue held-out summary falsifier, P650 square-gap retained
exact-witness pairing, P663 square-gap held-out residue/gap collision falsifier,
and P676 square-gap retained exact-witness boundary theorem.

## Figure/Table/Theorem Plan

1. Collision corpus CSV: generated semiprime pair rows keyed by residue summary
   token and square-gap summary token, with retained CRT and exact-witness
   disagreement fields. Status: complete in P677-W01.
2. Report counters: at least 3000 generated semiprimes, at least 24 cross-family
   summary collision pairs, zero summary-only acceptances, zero invented witness
   fields, zero predecessor-row promotion, and zero search/solver execution.
   Status: complete in P677-W01.
3. Std-only Lean skeleton: finite constants and guard theorems for summary
   rejection, retained-payload disagreement, no inferred witnesses, no duplicate
   predecessor promotion, and no unsupported factor claim. Status: complete in
   P677-W01.

## Reviewer Risks

The residue and square-gap families are duplicate-heavy. W01 must not replay
P639/P650/P663 rows, import P676 theorem packaging, infer retained CRT or
exact-witness payloads from summaries, or present generated toy collisions as a
public RSA break.

## Publication Decision

Manager review 2026-05-25T03:05:37Z closes P677 as goal achieved. The checked
artifact is enough for a bounded paper section or appendix. No solver follow-up
is open because the refreshed graph check shows no concrete nonduplicate delta
beyond predecessor replay, P676 theorem packaging, or paper assembly.
