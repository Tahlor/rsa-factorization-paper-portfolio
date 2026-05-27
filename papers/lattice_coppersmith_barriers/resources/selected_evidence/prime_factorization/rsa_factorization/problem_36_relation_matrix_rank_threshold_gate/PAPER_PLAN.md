# Paper Plan

## Target Shape

A finite relation-matrix appendix that reports when square-congruence relation rows actually cross the dependency threshold required for checked factor certificates.

## Core Claim

A finite dependency gate must distinguish "relation count observed" from "rank
threshold crossed." For the named P014/P018 toy sources, W01 should report the
first row index where the parity-matrix rank stops increasing and a dependency
exists, plus whether that dependency yields a checked nontrivial gcd
certificate.

## Baseline

- P014-W04 corrected CFRAC y-construction replay for deterministic 32-56 bit
  toy rows.
- P018-W02 finite public relation-yield gate over P018-W01 public-candidate
  rows.
- P023-W01 two-relation dependency certificate kernel as the proof-carrying
  endpoint boundary, not as a rank-threshold table.

## Figure/Table/Theorem Plan

- Table: source, row id, bit size, factor-base dimension, relations scanned,
  final rank, first dependency index, dependency size, and certificate status.
- Artifact appendix: deterministic command lines and JSON schema for the replay.
- Boundary note: P023 proves only a compact two-row dependency endpoint; P036-W01
  is an empirical finite rank gate, not a general finite-list Lean theorem.

## Reviewer Risks

- P014-W04 emits corrected certificates and row summaries, but W01 must still
  reconstruct or replay parity vectors rather than treating `dependency_count`
  as a rank-threshold proof.
- P018-W02 verifies capped public certificates only when public fields are
  present; W01 must not claim coverage for absent capped certificates.
- A dependency may be trivial for gcd purposes. Record this as a threshold
  crossing without presenting it as a factor certificate.

## Next Thread To Tug

Run P036-W01, starting with one P014 corrected relation fixture and one P018
public-gate fixture, then normalize their factor-base exponent parity vectors.

## W01 Table Outcome

W01 produced the planned table-sized artifact. It includes a positive P014
certificate row, a P018 threshold crossing with only trivial gcd branches, and a
P018 limit row with no dependency threshold. The next paper step is to turn this
into a short finite-gate appendix and decide whether the reviewer-risk matrix
needs a broader all-recorded-P018-row replay before packaging.

## W02 Packaging Scope

W02 should not add new mathematical claims. It should convert the W01 JSON into
a stable appendix table and prose note with three explicit distinctions:

- relation count observed;
- GF(2) rank-threshold/dependency crossed;
- nontrivial gcd certificate checked.

The coverage decision should compare W01 against P018-W02's aggregate rows and
P023-W01's two-relation endpoint. If all-recorded-P018 replay is not necessary
for the bounded appendix, W02 should recommend closure after packaging. If it is
necessary, the recommendation must be a CPU-local replay over already recorded
P018 rows only, with no new generator or larger sweep.
