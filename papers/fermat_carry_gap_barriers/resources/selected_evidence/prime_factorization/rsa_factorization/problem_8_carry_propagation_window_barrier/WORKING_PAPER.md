# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Empirical Starting Point: WECP-w Carry-Window Benchmark

Artifact `P008-W01-carry-window-propagation-benchmark` defines WECP-w, a
Windowed Exact Carry Projection rule for schoolbook semiprime multiplication.
For generated balanced semiprimes with total `N` bit sizes 16, 17, and 18, the
widths 2, 3, and 4 rows inferred zero additional factor bits over the width-1
baseline. The JSON result records ambiguity witnesses with at least two
compatible local completions. This supports developing the paper as a
finite-window ambiguity barrier note, within the small-instance scope of the
artifact.

## Barrier Note Target

The next draft step is not to claim a positive side-information source. It is
to isolate what the P008-W01 witnesses show: under the named WECP-w projection
rule, fixed local carry windows can retain multiple compatible local bit/carry
assignments while the public product bits, odd-factor constraints, and balanced
top-bit constraints are all enforced. Any theorem-strength statement must
separate this local ambiguity from a global all-window uniqueness claim.

## Finite-Window Ambiguity Barrier from P008-W02

Artifact `P008-W02-finite-window-ambiguity-note` converts the W01 ambiguity
audit into a compact barrier note. For the recorded generated samples, WECP-w
widths 2, 3, and 4 inferred zero additional factor bits over the width-1
baseline and therefore stayed below the 25 percent additional inferred-bit
threshold. The extracted witnesses show two compatible local completions for
representative width 2, 3, and 4 windows of the 16-bit sample `N = 36581`.

The hand-checkable witness lemma in the note is artifact-specific: each listed
completion satisfies the local schoolbook column equations with its listed
carry sequence, while the two completions differ on factor bits `p1` and `q1`.
This supports a finite-window ambiguity barrier for the recorded WECP-w rows.
It does not prove impossibility for arbitrary propagation rules, larger or
adaptive windows, all semiprimes, SAT encodings, Coppersmith side-information,
GNFS behavior, or practical RSA factoring.

## Parametric Local Family from P008-W03

Artifact `P008-W03-parametric-ambiguity-family` verifies a compact local
extension of the P008-W02 witness pattern for widths 2 through 10. For each
checked width `w`, the public local product bits are the lower `w` bits of 21.
Two listed local completions satisfy every schoolbook column equation
`carry_in + sum_i p_i q_{k-i} = N_k + 2 * carry_out` and differ at least on
the local factor bits `p1` and `q1`.

The generated widths 2, 3, and 4 rows reproduce the selected P008-W02 witness
bits, product bits, and carry sequences; widths 5 through 10 are new exact
local extensions. This strengthens the paper's local finite-window ambiguity
thread for the named WECP-w setting, but it remains a local-window statement.
It does not prove global factor non-uniqueness for full RSA semiprime
multiplication constraints, impossibility for arbitrary propagation rules, or
any practical RSA factoring result.

## All-Width Local Theorem from P008-W04

Artifact `P008-W04-all-width-local-ambiguity-proof` proves the local W03
pattern for every integer width `w >= 2`. For exact WECP-w schoolbook windows
on the lower `w` product bits of 21, Completion A uses local `p_i = 1` for
`i in {0,2,4}` within the window and `q_0 = 1`; Completion B uses local
`p_i = 1` for `i in {0,1,2}` within the window and `q_i = 1` for `i in {0,1}`.
The note proves, via congruences modulo `2^w` and the base-2 carry recurrence,
that both completions satisfy every listed local column equation and differ on
`p1` and `q1`.

The theorem requires an explicit split only for the integer products before
reduction: `w = 2`, `w in {3,4}`, and `w >= 5`. It remains a local theorem
about exact schoolbook windows. It does not imply global factor non-uniqueness,
practical RSA factoring, arbitrary propagation-rule impossibility, SAT/SMT
behavior, GNFS behavior, or Coppersmith side information.

## Reviewer-Risk Matrix

| Risk | Evidence-backed response |
| --- | --- |
| Tiny generated benchmark rows may not predict full RSA behavior. | State W01 only as small-instance evidence for the named WECP-w rule; the stronger W04 claim is local-window ambiguity, not global factoring behavior. |
| A local ambiguity theorem might be mistaken for global factor non-uniqueness. | Keep the theorem anchored to lower-width product bits of 21 and exact local schoolbook windows. Do not claim two full semiprime factorizations of the same `N`. |
| Fixed-window WECP-w may not cover arbitrary propagation rules or SAT/SMT encodings. | Say explicitly that the result rules out this local-window mechanism as a side-information source; it does not prove an impossibility theorem for all encodings. |
| The negative benchmark could hide useful side information at larger windows or with factor-equivalent leakage. | The problem metric required more than 25 percent additional inferred bits without factor-equivalent inputs. W01 did not meet that gate, and W04 supplies a local ambiguity family rather than a leakage source. |

## Closure State

The active route is closed after W04. The publishable contribution is a bounded
barrier note for exact WECP-w local carry windows in semiprime schoolbook
multiplication: the tested fixed windows do not expose extra factor bits over
the width-1 baseline, and the local ambiguity family persists for every
integer width `w >= 2`. No RSA break, Coppersmith bridge, SAT/SMT result, GNFS
result, or general propagation-rule impossibility is claimed.
