# Dead-End Ledger

Record failed pivots, negative results, blockers, and whether each item is a
useful paper result or only an execution obstacle.

## 2026-05-21T17:58:22Z - Initial manager review

No route is closed yet. The first worker order must test a named bounded
carry-window propagation rule against a width-1 column-propagation baseline
before any SAT, Coppersmith, or Lean follow-up is opened. If fixed windows do
not infer meaningful additional factor bits, preserve the traces as useful
negative evidence for a finite-window ambiguity barrier rather than widening
the scope.

## 2026-05-21T18:11:09Z - P008-W01 fixed-window benchmark

WECP-w widths 2, 3, and 4 were tested against width 1 on deterministic
generated balanced semiprimes with total `N` bit sizes 16, 17, and 18. The
larger fixed windows inferred no additional factor bits and the JSON artifact
preserved local ambiguity witnesses with two compatible completions. This is a
useful negative result for a finite-window ambiguity barrier, not an execution
blocker.

## 2026-05-21T18:18:58Z - Positive side-information route not opened

The P008-W01 evidence does not justify a Coppersmith side-information bridge or
any practical RSA break claim: every tested non-baseline width stayed at zero
additional inferred factor bits. The current route therefore remains the
finite-window ambiguity barrier, with `P008-W02` scoped to writing the note
around the recorded WECP-w witnesses.

## 2026-05-21T18:23:31Z - P008-W02 ambiguity note

P008-W02 converted the recorded W01 ambiguity witnesses into a checkable
barrier note and witness table for widths 2, 3, and 4. This strengthens the
negative paper evidence by explaining the local ambiguity behind the failed
positive side-information route. It is not an execution blocker and not a
general impossibility theorem.

## 2026-05-21T18:32:34Z - Positive route remains closed; theorem route narrowed

The manager review kept the positive side-information route closed because W01
and W02 still show zero additional inferred factor bits over the width-1
baseline for the tested WECP-w rows. The only open continuation is a narrow
attempt to generalize the W02 witnesses into a parameterized local ambiguity
family. If that pattern fails exact column checks beyond the recorded widths,
the branch should be preserved as a bounded empirical barrier rather than
widened into solver benchmarking or RSA-break claims.

## 2026-05-21T18:41:09Z - P008-W03 local ambiguity family

P008-W03 found a compact local extension of the W02 witnesses rather than a
failure of the pattern. The exact checker verifies widths 2 through 10 using
the lower-width product bits of 21 and two local completions that differ at
least on `p1` and `q1`. This is useful paper progress for the local WECP-w
barrier. It does not reopen the positive side-information route and does not
establish a global theorem for all semiprime multiplication constraints.

## 2026-05-21T18:47:25Z - Positive route closed; theorem route remains narrow

Manager review keeps the positive side-information route closed: W01 through
W03 still show no artifact-backed factor-bit leakage above the 25 percent
threshold and no Coppersmith-ready side information. The only active
continuation is the local theorem route opened as P008-W04, which must either
prove the W03 ambiguity family for all `w >= 2` inside exact WECP-w local
schoolbook windows or record the precise condition that blocks that theorem.

## 2026-05-21T18:51:43Z - P008-W04 all-width local theorem

P008-W04 proved the W03 local ambiguity family for every integer width
`w >= 2` inside exact WECP-w local schoolbook windows. This is useful paper
progress, not a dead end. The positive side-information route remains closed:
the theorem demonstrates a local ambiguity family and does not provide
factor-bit leakage, global factor non-uniqueness, Coppersmith side information,
SAT/SMT behavior, GNFS behavior, or practical RSA factoring.

## 2026-05-21T18:58:40Z - Route closed after local-window barrier

No P008-W05 solver order is opened. W01 through W04 now cover the benchmark,
finite witness extraction, finite family check, and all-width local theorem.
The remaining work is paper use of those artifacts or optional formalization
polish, not a new RSA-factorization mechanism. The positive
side-information/Coppersmith bridge route is closed until a new artifact shows
more than 25 percent additional inferred factor bits without factor-equivalent
leakage.
