# Working Paper

This draft records only the W01 checked claim.

P61 contributes a standalone Lean certificate kernel for supplied finite
relation-row lists. The checked W01 artifact defines relation rows
`x_i^2 = y_i (mod N)`, folds the supplied `x_i` and `y_i` values into explicit
aggregate products, proves the finite-list product congruence by an empty-list
base lemma plus a reusable cons/fold lemma, derives an aggregate square
congruence from a supplied dependency-square witness, and hands that congruence
to P011-style plus/minus gcd endpoints.

The verified scope is certificate checking only. The rows, selected list, and
dependency-square witness are supplied; the artifact does not generate
relations, discover dependencies, or claim any factoring speed-up.
