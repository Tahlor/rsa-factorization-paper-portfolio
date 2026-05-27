# P015-W02 Exact-D Theorem Target

## Scope

This note is a Lean-ready target for the checked P015-W02 certificate. It is
bounded to fixed `N` exact-discriminant recovery and to the finite generated
P015-W01 catalogue. It does not claim that ordinary RSA moduli leak
`D=(p+q)^2-4N=(p-q)^2`, and it does not claim a practical RSA break,
asymptotic speed-up, Coppersmith applicability, GNFS relevance, GPU results, or
remote-compute results.

## Exact-D Recovery Target

For natural numbers `N` and `D`, define `g = sqrt D` and `s = sqrt (D + 4*N)`.
If the certificate-side hypotheses hold:

```text
g*g = D
s*s = D + 4*N
(s - g) is even
(s + g) is even
p = (s - g) / 2
q = (s + g) / 2
p*q = N
```

then `(p, q)` is a factorization of the fixed `N`. In the generated P015-W01
baseline rows, the verifier additionally checks that `D` matches the sample
record and that the recovered factors match the generated `p` and `q`.

Lean-style target shape:

```lean
structure ExactDRecoveryRow where
  N : Nat
  D : Nat
  g : Nat
  s : Nat
  p : Nat
  q : Nat
  hD : g * g = D
  hS : s * s = D + 4 * N
  hParityLeft : (s - g) % 2 = 0
  hParityRight : (s + g) % 2 = 0
  hp : p = (s - g) / 2
  hq : q = (s + g) / 2
  hMul : p * q = N

theorem exact_d_recovers_factorization (row : ExactDRecoveryRow) :
  row.p * row.q = row.N := row.hMul
```

The later Lean proof can strengthen side conditions around subtraction and
ordering if it wants a canonical sorted factor pair. P015-W02 only targets the
checked algebraic recovery condition.

## Finite Ambiguity Target

The finite ambiguity side is not an asymptotic theorem. It is a certificate over
selected rows from
`workstreams/P015-W01-discriminant-residue-catalogue/discriminant_residue_catalogue_results.json`.

The verifier selects:

- one fixed-sample multiple-candidate witness for each available pair of
  leakage model in `{residue, high_bits, low_bits}` and bit size in
  `{32, 48, 64, 80, 96}`;
- every cross-sample collision example recorded by the P015-W01 ambiguity
  catalogue.

For each selected fixed-sample witness, the certificate checks that the listed
candidate `D` examples lie within the row's recorded candidate bounds and match
the row's leakage predicate:

```text
residue:   candidate_D % modulus = residue
low_bits:  candidate_D % 2^known_bits = suffix, or full D when all bits known
high_bits: candidate_D lies in the recomputed high-bit interval
```

For each selected cross-sample collision, the certificate checks that the
recorded key groups at least two distinct generated sample ids with the same bit
size, leakage model, leakage parameter, and leakage value.

Lean-style finite target shape:

```lean
inductive LeakageModel where
  | residue
  | highBits
  | lowBits

structure FixedAmbiguityWitness where
  bitSize : Nat
  sampleId : String
  model : LeakageModel
  lowerBound : Nat
  upperBound : Nat
  candidateSpaceSize : Nat
  examples : List Nat
  hMultiple : candidateSpaceSize > 1
  hExamplesInBounds : examples.all (fun d => lowerBound <= d && d <= upperBound)
  hExamplesMatchLeakage : True -- instantiated by model-specific finite checks

structure CrossSampleCollision where
  bitSize : Nat
  model : LeakageModel
  leakageValue : String
  sampleIds : List String
  hAtLeastTwoDistinct : sampleIds.length >= 2

theorem P015_W02_finite_catalogue_ambiguity :
  P015_W02_all_fixed_witnesses_verified /\
  P015_W02_all_recorded_cross_collisions_verified := by
  -- finite certificate proof over exact JSON rows
  native_decide
```

The exact Lean encoding may replace strings with generated finite indices. This
work order does not run Lean.
