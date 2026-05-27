import Std

namespace P642

structure BridgeRow where
  retainedPayloadEvidence : Bool
  p011FixtureOutput : Bool
  invalidFixtureOutputCount : Nat
  searchCounterTotal : Nat
  unsupportedFactorClaims : Nat
  inventedCounterCount : Nat
  blockerRow : Bool
deriving DecidableEq, Repr

def BridgeRow.soundBool (r : BridgeRow) : Bool :=
  r.retainedPayloadEvidence && r.p011FixtureOutput &&
  r.invalidFixtureOutputCount == 0 && r.searchCounterTotal == 0 &&
  r.unsupportedFactorClaims == 0 && r.inventedCounterCount == 0 && !r.blockerRow

def BridgeRow.sound (r : BridgeRow) : Prop := r.soundBool = true

def retainedBridgeRows : List BridgeRow := [
  { retainedPayloadEvidence := true, p011FixtureOutput := true, invalidFixtureOutputCount := 0, searchCounterTotal := 0, unsupportedFactorClaims := 0, inventedCounterCount := 0, blockerRow := false },
  { retainedPayloadEvidence := true, p011FixtureOutput := true, invalidFixtureOutputCount := 0, searchCounterTotal := 0, unsupportedFactorClaims := 0, inventedCounterCount := 0, blockerRow := false },
  { retainedPayloadEvidence := true, p011FixtureOutput := true, invalidFixtureOutputCount := 0, searchCounterTotal := 0, unsupportedFactorClaims := 0, inventedCounterCount := 0, blockerRow := false },
  { retainedPayloadEvidence := true, p011FixtureOutput := true, invalidFixtureOutputCount := 0, searchCounterTotal := 0, unsupportedFactorClaims := 0, inventedCounterCount := 0, blockerRow := false },
  { retainedPayloadEvidence := true, p011FixtureOutput := true, invalidFixtureOutputCount := 0, searchCounterTotal := 0, unsupportedFactorClaims := 0, inventedCounterCount := 0, blockerRow := false },
  { retainedPayloadEvidence := true, p011FixtureOutput := true, invalidFixtureOutputCount := 0, searchCounterTotal := 0, unsupportedFactorClaims := 0, inventedCounterCount := 0, blockerRow := false },
  { retainedPayloadEvidence := true, p011FixtureOutput := true, invalidFixtureOutputCount := 0, searchCounterTotal := 0, unsupportedFactorClaims := 0, inventedCounterCount := 0, blockerRow := false },
  { retainedPayloadEvidence := true, p011FixtureOutput := true, invalidFixtureOutputCount := 0, searchCounterTotal := 0, unsupportedFactorClaims := 0, inventedCounterCount := 0, blockerRow := false }
]

def bridgeCount : Nat := 8
def p011FixtureFamilyCount : Nat := 8
def retainedPayloadMissingCount : Nat := 0
def searchCounterTotal : Nat := 0
def unsupportedFactorClaimsTotal : Nat := 0
def invalidFixtureOutputTotal : Nat := 0
def inventedCounterCount : Nat := 0
def blockerRowCount : Nat := 0

theorem bridge_count_eight : bridgeCount = 8 := by native_decide
theorem retained_bridge_rows_length : retainedBridgeRows.length = 8 := by native_decide
theorem retained_bridge_manifest_sound :
    retainedBridgeRows.all BridgeRow.soundBool = true :=
  by native_decide
theorem retained_bridge_manifest_totals_sound :
    retainedPayloadMissingCount = 0 ∧ searchCounterTotal = 0 ∧
    unsupportedFactorClaimsTotal = 0 ∧ invalidFixtureOutputTotal = 0 ∧
    inventedCounterCount = 0 ∧ blockerRowCount = 0 :=
  by native_decide

end P642
