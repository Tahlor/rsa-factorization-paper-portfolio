# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Manager-Reviewed Scaffold

Problem 7 is framed as a bounded source-gate barrier for RSA semiprime leakage
models. The working target is to show, with reproducible finite certificates,
when public `N` and low bits `p mod 2^k` fail to determine odd components of
the prime gap. This is not a factoring method and is not a practical RSA-break
claim.

The first artifact should decide whether the P001-W06 ambiguity argument
persists across a broader named sample set, and should leave enough structure
for a later Lean proof pass if the finite evidence supports the barrier.

## P007-W01 Finite Source-Gate Artifact

The first problem_7 artifact checks the public-`N` plus `p mod 2^k` leakage
model on deterministic balanced semiprime samples at 32, 48, 64, and 80 total
bits, with `k = 8,16` and odd moduli `3,5,17,257,65537`. The result JSON
contains 40 checked rows. The true gap residue is present in every row; 38 rows
are non-unique and include explicit compatible witnesses with distinct gap
residues.

The artifact also records a boundary condition: for the 64-bit sample at index
0, `m = 3` and `N mod 3 = 1` make the compatible gap set the singleton `{0}`
for both `k = 8` and `k = 16`. The paper claim must therefore distinguish
sampled non-uniqueness for the larger listed moduli from singleton cases where
the public product relation alone fixes a small odd gap residue.

## P007-W02 Lean Proof Pass

The second artifact checks the public-product side of the source-gate model in
Lean: when `N = p*q` and `m > 0`, the pair `(p mod m, q mod m)` is compatible
with `N mod m`. It also checks the finite witness non-uniqueness helper and the
singleton public-product boundary helper.

The general low-bit reachability theorem for positive odd `m` is not yet
machine-checked. The current blocker is a missing modular arithmetic lemma:
for `m > 0` and `Nat.Coprime a m`, multiplication by `a` should be surjective
on residue classes modulo `m`. Until that lemma is proved or imported, the
draft should not state a machine-checked general low-bit source-gate theorem.

## P007-W03 Lean Low-Bit Reachability Pass

The third proof pass resolves the missing modular arithmetic lemma. In Lean
4.29.1 with `Std`, `coprime_mul_surjectivity.lean` proves that multiplication
by a natural number coprime to a positive modulus is surjective on residue
classes modulo that modulus. It also proves that `2^k` is coprime to every
positive odd modulus and closes `low_bits_impose_no_fixed_odd_residue`.

The draft may now state the low-bit source-gate theorem for positive odd
moduli: the family `p0 + 2^k*x` reaches every residue class modulo `m` when
`m % 2 = 1`. This does not by itself prove public-product non-uniqueness, and
it does not remove the finite `m = 3`, `N mod 3 = 1` singleton boundary found
in P007-W01.

## P007-W04 Claim Composition

The checked pieces compose into a bounded paper claim. P007-W03 supports the
general low-bit source-gate theorem for positive odd moduli: the family
`p0 + 2^k*x` reaches every residue class modulo `m` when `m % 2 = 1`. P007-W02
supports the public-product compatibility helper and the finite
certificate/boundary helpers. P007-W01 supplies the finite sampled
public-product ambiguity certificates: 38 of 40 checked rows are non-unique
and include explicit distinct-gap witnesses, while all 40 rows include the
true gap residue.

Public-product non-uniqueness remains a finite certified statement, not a
theorem over all semiprimes or all odd moduli. The two `m = 3`, `N mod 3 = 1`
rows at the 64-bit index-0 sample remain explicit singleton boundary cases.
They do not contradict the W03 low-bit theorem; they show that after imposing
the public product relation in those finite rows, the compatible gap set
modulo 3 has one element.

## P007-W05 W01 Finite Ambiguity Table

The W01 source-gate ambiguity JSON can be summarized by modulus as follows.
Each row below is finite evidence for the deterministic W01 samples only; the
public-product non-uniqueness statement is row-scoped and is not promoted to a
theorem over all semiprimes or all odd moduli.

| m | checked rows | non-unique rows | unique rows | compatible gap-count range | every true gap present |
| ---: | ---: | ---: | ---: | ---: | :---: |
| 3 | 8 | 6 | 2 | 1-2 | yes |
| 5 | 8 | 8 | 0 | 2-3 | yes |
| 17 | 8 | 8 | 0 | 8-9 | yes |
| 257 | 8 | 8 | 0 | 128-129 | yes |
| 65537 | 8 | 8 | 0 | 32768-32769 | yes |

The singleton public-product boundary rows are:

| sample bits | sample index | k | m | N mod m | true gap residue |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 64 | 0 | 8 | 3 | 1 | 0 |
| 64 | 0 | 16 | 3 | 1 | 0 |

These two `m = 3`, `N mod 3 = 1` rows are boundary cases for the finite
public-product ambiguity certificates, not failures of the W03 low-bit
reachability theorem and not evidence for factor recovery.
