# P016-W02 Finite Ambiguity Theorem Target

## Scope

This theorem target is finite. It is bounded to the six generated P016-W01
RSA-style semiprimes and the five final named moduli recorded in
`final_row_ambiguity_certificate.json`:

- `pow2_to_2^8`, final modulus `256`
- `pow2_to_2^10`, final modulus `1024`
- `pow3_to_3^5`, final modulus `243`
- `pow5_to_5^4`, final modulus `625`
- `mixed_3^3_5^2`, final modulus `675`

The target claims only non-uniqueness of the public predicate
`r^2 - N is a square modulo M` on those recorded rows. It does not claim
factor recovery, an ordinary RSA break, an asymptotic speed-up, hidden leakage,
interval leakage, Coppersmith applicability, GNFS relevance, or any GPU/remote
compute result.

## Certified Statement

For each row in the W02 certificate, let `N` be the recorded generated
semiprime, let `M` be the row's final modulus, let `a` and `g` be the recorded
Fermat midpoint variables, let `r_true = a mod M`, and let `r_wit` be the
recorded ambiguity witness. The verifier recomputes square residues modulo
`M` and checks:

```text
a * a = N + g * g
r_true != r_wit (mod M)
(r_true^2 - N) mod M is a square residue modulo M
(r_wit^2 - N) mod M is a square residue modulo M
```

Therefore, on each of the 30 final-level W01 rows, the public square-root
compatibility predicate does not identify the Fermat midpoint residue modulo
`M`: at least two distinct residues satisfy the predicate.

## Lean-Style Target Shape

The intended later Lean proof can avoid search by importing the finite
certificate rows as explicit constants or generated declarations.

```lean
def IsSquareMod (M x : Nat) : Prop :=
  exists y : Fin M, (y.val * y.val) % M = x % M

def PublicPredicate (N M r : Nat) : Prop :=
  IsSquareMod M ((r * r + M - (N % M)) % M)

structure FinalAmbiguityRow where
  N : Nat
  M : Nat
  a : Nat
  g : Nat
  rTrue : Nat
  rWitness : Nat
  fermatIdentity : a * a = N + g * g
  trueResidue : rTrue = a % M
  distinct : rTrue % M != rWitness % M
  trueAllowed : PublicPredicate N M rTrue
  witnessAllowed : PublicPredicate N M rWitness

theorem P016_W02_finite_public_predicate_nonunique :
  forall row in P016_W02_certificate_rows,
    PublicPredicate row.N row.M row.rTrue /\
    PublicPredicate row.N row.M row.rWitness /\
    row.rTrue % row.M != row.rWitness % row.M := by
  -- finite certificate proof over the 30 generated rows
  native_decide
```

The exact Lean encoding may change in a later work order. This W02 artifact
does not run Lean.
