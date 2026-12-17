import QuantumNetwork.Parity
import QuantumNetwork.Bridge
import QuantumNetwork.PetersenUpper
import QuantumNetwork.Conflict
import QuantumNetwork.Potential
import QuantumNetwork.Core10
import QuantumNetwork.ThreeClass
import QuantumNetwork.Seven
import QuantumNetwork.Example
import QuantumNetwork.Gap
import QuantumNetwork.Witness
import QuantumNetwork.Graph

/-! The Ptolemaic optimum for triangle partitions and the Petersen line graph.
The endpoints are purely geometric. No theorem about tensor rank is imported. -/

namespace QuantumNetwork

def values : Set ℝ := {s | ∃ d : Dist, Admissible d ∧ score d id = s}
noncomputable def kappaP : ℝ := sSup values

/-- Normalized Ptolemaic optimum on the line graph of Petersen. -/
theorem boundsV2 : 64/3 ≤ kappaP ∧ kappaP ≤ 439/20 := by
  have lower : (64:ℝ)/3 ∈ values := ⟨witness, feasible, witnessScore⟩
  have cap : ∀ s ∈ values, s ≤ 439/20 := by
    rintro _ ⟨d, h, rfl⟩
    exact Labels.petersenUpper h
  exact ⟨le_csSup ⟨_, cap⟩ lower, csSup_le ⟨_, lower⟩ cap⟩

theorem improvedBounds : 64/3 ≤ kappaP ∧ kappaP ≤ 2209/100 := by
  have lower : (64:ℝ)/3 ∈ values := ⟨witness, feasible, witnessScore⟩
  have cap : ∀ s ∈ values, s ≤ 2209/100 := by
    rintro _ ⟨d, h, rfl⟩
    exact upper h
  exact ⟨le_csSup ⟨_, cap⟩ lower, csSup_le ⟨_, lower⟩ cap⟩

theorem bounds : 64/3 ≤ kappaP ∧ kappaP ≤ 1241/56 :=
  ⟨improvedBounds.1, by linarith only [improvedBounds.2]⟩

theorem originalBound : kappaP ≤ 355/16 := by
  linarith only [bounds.2]

end QuantumNetwork

#print axioms QuantumNetwork.obstruction
#print axioms QuantumNetwork.petersen
#print axioms QuantumNetwork.bounds
#print axioms QuantumNetwork.originalBound
#print axioms QuantumNetwork.lineGraph
#print axioms QuantumNetwork.score_eq_sum
#print axioms QuantumNetwork.Space.colourOfSmall
#print axioms QuantumNetwork.Space.uniformGap
#print axioms QuantumNetwork.uniformBound
#print axioms QuantumNetwork.uniformEighth
#print axioms QuantumNetwork.strongGapFactor
#print axioms QuantumNetwork.gapFactor
#print axioms QuantumNetwork.Example.bound
#print axioms QuantumNetwork.improvedUniformBound
#print axioms QuantumNetwork.improvedBounds
#print axioms QuantumNetwork.Example.sevenFeasible
#print axioms QuantumNetwork.Example.sevenScore
#print axioms QuantumNetwork.Example.sevenLower
#print axioms QuantumNetwork.Example.ceiling
#print axioms QuantumNetwork.threeClassBarrier
#print axioms QuantumNetwork.core7
#print axioms QuantumNetwork.core10
#print axioms QuantumNetwork.Example.exactSeven
#print axioms QuantumNetwork.uniformThreeSixteenths
#print axioms QuantumNetwork.Labels.localTen
#print axioms QuantumNetwork.Labels.localMargin
#print axioms QuantumNetwork.Labels.uniformLarge
#print axioms QuantumNetwork.Potential.threeTriangles
#print axioms QuantumNetwork.Potential.admissibleSumLoss_gt_large
#print axioms QuantumNetwork.Potential.minSumLoss_gt_interpolated
#print axioms QuantumNetwork.Labels.twoPairBound
#print axioms QuantumNetwork.Labels.petersenUpper
#print axioms QuantumNetwork.boundsV2
#print axioms QuantumNetwork.small0
#print axioms QuantumNetwork.Labels.deleteStar
#print axioms QuantumNetwork.Labels.parity
#print axioms QuantumNetwork.Labels.cubicBound
