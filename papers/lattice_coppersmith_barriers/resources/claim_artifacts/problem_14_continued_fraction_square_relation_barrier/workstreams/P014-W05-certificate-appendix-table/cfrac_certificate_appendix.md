# P014 W05 Relation and Certificate Appendix

This appendix is extracted from the existing W02/W03/W04 artifacts. It separates the W03-certified relation-yield rows from the W04 corrected factor-recovery certificates. No new semiprime sweep, convergent cap increase, factor-base change, or algorithmic variant is introduced here.

## Relation-Yield and Corrected-Certificate Table

| bits | samples | convergents tested | relations | rel/100k | P003 rel/100k | P004 rel/100k | dependencies | corrected nontrivial-gcd certificates | 3x gate |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
| 32 | 2 | 200000 | 32651 | 16325.500 | 9.670 | 6.922 | 32629 | 16334 | pass |
| 40 | 2 | 200000 | 5512 | 2756.000 | 1.128 | 0.675 | 5491 | 2717 | pass |
| 48 | 2 | 200000 | 1113 | 556.500 | 0.174 | 0.169 | 1090 | 519 | pass |
| 56 | 2 | 200000 | 469 | 234.500 | 0.000 | 0.000 | 446 | 202 | pass |

The 3x gate column reports the recorded W04/W03 relation-yield gate status for each bit size on the deterministic W02 toy grid.

## Bounded Certificate Appendix

One corrected certificate per bit size is selected deterministically from the W04 records by sorting on row id, convergent span, dependency size, `x`, corrected `y`, factor, and cofactor.

| bits | row | N | x mod N | corrected y mod N | x^2 mod N | y^2 mod N | gcd side | factor | cofactor | dependency size | convergent span |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: | --- |
| 32 | `32-0` | 2386591561 | 2259992505 | 167257142 | 677377927 | 677377927 | minus | 50129 | 47609 | 9 | 7-59 |
| 40 | `40-0` | 777661721203 | 589487679104 | 581754247932 | 478008653439 | 478008653439 | minus | 1006433 | 772691 | 5 | 0-412 |
| 48 | `48-0` | 201823560963383 | 65929738344017 | 170592619017314 | 24951686414847 | 24951686414847 | minus | 12649111 | 15955553 | 35 | 227-2342 |
| 56 | `56-0` | 36969417508919171 | 1224088357892127 | 7701982491835558 | 36133692521733602 | 36133692521733602 | minus | 142410007 | 259598453 | 6 | 892-33822 |

Each listed certificate was validated against the joined W04 row summary: `x_square_mod_N == y_square_mod_N`, `factor * cofactor == N`, and both reported factors are nontrivial.

## W02 Compact Recovery Dispositions

| W02 record | original square congruence | corrected square congruence | corrected nontrivial gcd | disposition | corrected y | plus gcd | minus gcd |
| --- | :---: | :---: | :---: | --- | ---: | ---: | ---: |
| `32-0:factor_recovery_sample[0]` | no | yes | yes | `repairable_with_corrected_y` | 1811955009 | 50129 | 47609 |
| `32-0:factor_recovery_sample[1]` | no | yes | no | `excluded_trivial_under_corrected_formula` | 1864461850 | 1 | 2386591561 |
| `32-0:factor_recovery_sample[2]` | no | yes | yes | `repairable_with_corrected_y` | 1535759490 | 47609 | 50129 |
| `32-1:factor_recovery_sample[0]` | no | yes | no | `excluded_trivial_under_corrected_formula` | 753930672 | 1 | 2954349899 |

The four W02 compact records remain separated from the relation-yield evidence. Two are repairable by replacing `y` with the W04 corrected no-denominator value; two are corrected square congruences but have only trivial gcds and remain excluded.

## Claim Boundary

Appendix extraction and validation only for the deterministic W02 32-56 bit toy grid with seed 20260521, factor-base bound 97, two samples per bit size, and 100000 convergents per sample. This does not claim a practical RSA break, asymptotic improvement, GNFS success, a larger sweep, hidden factor-derived parameter selection, lattice or Coppersmith progress, or Lean proof support.

Validation status: `passed` with 0 mismatch record(s).
