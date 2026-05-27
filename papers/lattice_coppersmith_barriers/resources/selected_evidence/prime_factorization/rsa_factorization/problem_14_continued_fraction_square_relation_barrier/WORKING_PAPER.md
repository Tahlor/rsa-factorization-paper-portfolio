# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## W02 Evidence Note

The W02 optimized CFRAC benchmark provides the first supported positive
continuation signal for this track. On deterministic balanced semiprimes with
seed `20260521`, two samples at each of 32, 40, 48, and 56 bits, public
factor-base bound `97`, and `100000` continued-fraction convergents per
sample, the recorded aggregate relation yields are 16325.500, 2756.000,
556.500, and 234.500 relations per 100k convergents. These values clear the
predeclared adjacent-bit 3x gate against the stricter P003-W02/P004-W01
baseline at 32-40, 40-48, and 48-56.

This is a bounded toy-grid relation-yield claim. It does not claim practical
RSA breakage, asymptotic improvement, GNFS success, or hidden factor-derived
parameter selection.

## W03 Certificate Note

The W03 certificate checker independently replayed the W02 rows and verified
the declared parameters, regenerated public moduli, continued-fraction
recurrence, smooth signed residual counts, dependency counts, aggregate yields,
and adjacent-bit 3x gate. The W03 certificate therefore supports citing the W02
relation-yield and gate records as checked for the deterministic toy grid.

W03 did not certify the compact W02 factor-recovery samples. All four recorded
32-bit `factor_recovery_sample` entries fail `x^2 == y^2 (mod N)`, although
the named gcd side and factor/cofactor multiplication recompute. The working
paper should not describe these records as certified square-congruence factor
recoveries unless a later artifact corrects the dependency-to-`y`
construction.

## W04 Corrected Certificate Note

W04 resolved the narrow certificate-construction defect for the deterministic
toy grid. For a smooth continued-fraction relation
`p_k^2 - N q_k^2 = r_k`, the replay certifies dependencies with
`x = prod(p_k) mod N` and `y = sqrt(prod(r_k)) mod N`; no denominator-product
factor is included in `y`.

The W04 replay preserves the W03-certified W02 relation counts, dependency
counts, smoothness rates, aggregate relation yields, and adjacent-bit 3x gate
with zero drift. It emits 19772 corrected square-congruence-valid nontrivial-gcd
certificates across the same 32-56 bit grid. Corrected certificate counts are
16334, 2717, 519, and 202 at 32, 40, 48, and 56 bits, respectively.

For the four compact W02 recovery samples rejected by W03 as written, W04 finds
that two are repairable by replacing `y`; the other two become valid square
congruences under the corrected formula but yield only trivial gcds and remain
excluded. This supports only a bounded toy-grid certificate claim, not a
practical RSA break, asymptotic improvement, GNFS result, larger sweep, hidden
factor-derived parameter-selection claim, or Lean proof claim.

## Appendix Work To Add

The next draft artifact should be a compact appendix table extracted from the
existing W04 JSON, not a new benchmark. It should list the W03-certified
relation-yield rows, W04 corrected nontrivial-gcd certificate counts, one small
auditable certificate sample per bit size, and the four-record W02 compact
recovery disposition. The appendix should restate that all claims are bounded
to the deterministic toy grid.

## W05 Appendix Extraction

The compact appendix artifact is
`workstreams/P014-W05-certificate-appendix-table/cfrac_certificate_appendix.md`.
It reports the W03/W04 relation-yield table separately from W04 corrected
factor-recovery certificate samples, validates all `19772` W04 corrected
certificates with zero mismatch records, and keeps the claim bounded to the
deterministic W02 32-56 bit toy grid.

## Manager Closure

Problem 14 is closed as of 2026-05-21T23:24:59Z. The usable draft material is
the W03-certified relation-yield/gate table, the W04 corrected
square-congruence certificate result, and the W05 appendix extraction. The
contribution is a bounded toy-grid continued-fraction/CFRAC comparison and
certificate appendix, not a practical RSA break or asymptotic factoring claim.
