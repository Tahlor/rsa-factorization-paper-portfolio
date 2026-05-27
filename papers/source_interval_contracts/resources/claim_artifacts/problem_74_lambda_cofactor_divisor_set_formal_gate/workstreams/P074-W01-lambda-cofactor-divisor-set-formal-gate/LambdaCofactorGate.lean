import Std

/-!
P074-W01 finite supplied-lambda/cofactor gate.

This standalone file checks only concrete, certificate-shaped arithmetic for
explicitly supplied toy rows.  It does not infer `lambda(N)`, a cofactor, `p`,
or `q` from public `N`, and it does not state any ordinary RSA leakage claim.
-/

namespace P074

def finiteSquareCheck (D : Nat) : Bool :=
  (List.range (D + 1)).any (fun g => g * g == D)

structure CandidateCofactorRecord where
  N : Nat
  lambda : Nat
  candidateCofactor : Nat
  candidatePhi : Nat
  candidateSum : Nat
  discriminant : Nat
  trueCofactor : Nat
  suppliedP : Nat
  suppliedQ : Nat

def candidateArithmeticGate (row : CandidateCofactorRecord) : Bool :=
  (row.candidatePhi == row.lambda * row.candidateCofactor) &&
  (row.candidateSum == row.N - row.candidatePhi + 1) &&
  (row.discriminant == row.candidateSum * row.candidateSum - 4 * row.N)

def finiteDivisorCandidateGate (row : CandidateCofactorRecord) : Bool :=
  candidateArithmeticGate row &&
  (row.candidateCofactor != 0) &&
  (row.trueCofactor % row.candidateCofactor == 0)

def acceptedCertificateGate
    (row : CandidateCofactorRecord) (g p q : Nat) : Bool :=
  finiteDivisorCandidateGate row &&
  finiteSquareCheck row.discriminant &&
  (g * g == row.discriminant) &&
  ((row.candidateSum - g) % 2 == 0) &&
  ((row.candidateSum + g) % 2 == 0) &&
  (p == (row.candidateSum - g) / 2) &&
  (q == (row.candidateSum + g) / 2) &&
  (p * q == row.N)

def rejectedDiscriminantGate (row : CandidateCofactorRecord) : Bool :=
  finiteDivisorCandidateGate row &&
  (row.candidateCofactor != row.trueCofactor) &&
  !finiteSquareCheck row.discriminant

def validLambdaCofactor65 : CandidateCofactorRecord :=
  { N := 65
    lambda := 12
    candidateCofactor := 4
    candidatePhi := 48
    candidateSum := 18
    discriminant := 64
    trueCofactor := 4
    suppliedP := 5
    suppliedQ := 13 }

def generated001SmallDivisorCandidate : CandidateCofactorRecord :=
  { N := 15
    lambda := 4
    candidateCofactor := 1
    candidatePhi := 4
    candidateSum := 12
    discriminant := 84
    trueCofactor := 2
    suppliedP := 3
    suppliedQ := 5 }

theorem valid_lambda_cofactor_65_arithmetic_gate :
    candidateArithmeticGate validLambdaCofactor65 = true := by
  decide

theorem valid_lambda_cofactor_65_accepts :
    acceptedCertificateGate validLambdaCofactor65 8 5 13 = true := by
  decide

theorem generated_001_small_divisor_candidate_arithmetic_gate :
    candidateArithmeticGate generated001SmallDivisorCandidate = true := by
  decide

theorem generated_001_small_divisor_candidate_finite_divisor_gate :
    finiteDivisorCandidateGate generated001SmallDivisorCandidate = true := by
  decide

theorem generated_001_small_divisor_candidate_rejected_discriminant :
    rejectedDiscriminantGate generated001SmallDivisorCandidate = true := by
  decide

theorem generated_001_small_divisor_candidate_square_check_fails :
    finiteSquareCheck generated001SmallDivisorCandidate.discriminant = false := by
  decide

end P074
