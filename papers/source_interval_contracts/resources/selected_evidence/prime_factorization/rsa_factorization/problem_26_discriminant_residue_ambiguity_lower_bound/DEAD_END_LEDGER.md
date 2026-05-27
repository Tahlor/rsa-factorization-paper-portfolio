# Dead-End Ledger

Record failed pivots, negative results, blockers, and whether each item is a
useful paper result or only an execution obstacle.

## Closed or Deferred Directions

- Practical RSA breakage, ordinary-RSA leakage of `D`, Coppersmith speed-up
  claims, GNFS tuning, GPU/remote compute, paid APIs, and private credentials
  are out of scope by problem definition and manager review.
- Factor-pair ambiguity is not claimed from P015 candidate examples alone.
  Candidate `D` examples in residue rows are enough for a residue ambiguity
  lower-bound target, but they do not automatically certify multiple valid
  factorizations of the same `N`.
- W02 did not include the optional cardinality theorem over interval finsets.
  The checked witness-form theorem is sufficient for the current W01 theorem
  target, and the finite P015-family count evidence remains in the W01 CPU
  artifact.
- No P026-W03 is opened after manager review 2026-05-22T04:00:27Z. The route's
  success metric is met, and successor ideas would either duplicate paper
  packaging or broaden into factor-pair ambiguity, ordinary-RSA leakage,
  Coppersmith/GNFS accounting, or practical-break claims not supported by the
  artifacts.
