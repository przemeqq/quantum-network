import QuantumNetwork.Uniform
import QuantumNetwork.Mass

/-! The normalized objective for a graph presented as a triangle partition. -/
namespace QuantumNetwork
open Slot
variable {X : Type} [Fintype X]

noncomputable def partitionScore (s : Finset (Frame X)) (d : X → X → ℝ) :=
  ∑ q ∈ s, (d (q O) (q I) + d (q O) (q S) + d (q I) (q S))

noncomputable def partitionKappa (s : Finset (Frame X)) :=
  sSup {v : ℝ | ∃ d : X → X → ℝ, Admissible d ∧ partitionScore s d = v}

private theorem zeroFeasible : Admissible (fun (_ _ : X) => (0 : ℝ)) where
  pos := by intros; exact le_rfl
  diag := by intros; rfl
  sym := by intros; rfl
  tri := by intros; simp
  pt := by intros; simp
  mass := by intro w _; simpa [form] using sq_nonneg (∑ i, w i)

theorem uniformThreeSixteenths (s : Finset (Frame X)) (hs : TrianglePartition s)
    (bad : ¬ThreeColourable s) : partitionKappa s ≤ 9*(s.card:ℝ)/4 - 3/16 := by
  apply csSup_le
  · exact ⟨_, _, zeroFeasible, rfl⟩
  rintro _ ⟨d, h, rfl⟩
  have H := h.space.uniformGap s hs bad
  simp only [Space.loss, Space.gap, Finset.sum_sub_distrib, Finset.sum_const,
    nsmul_eq_mul, Admissible.space] at H
  unfold partitionScore
  linarith only [H]

theorem improvedUniformBound (s : Finset (Frame X)) (hs : TrianglePartition s)
    (bad : ¬ThreeColourable s) : partitionKappa s ≤ 9*(s.card:ℝ)/4 - 2/11 := by
  linarith only [uniformThreeSixteenths s hs bad]

theorem uniformBound (s : Finset (Frame X)) (hs : TrianglePartition s)
    (bad : ¬ThreeColourable s) : partitionKappa s ≤ 9*(s.card:ℝ)/4 - 5/32 := by
  linarith only [improvedUniformBound s hs bad]

/-- The earlier constant and the exact comparison with the cited uniform baseline. -/
theorem uniformEighth (s : Finset (Frame X)) (hs : TrianglePartition s)
    (bad : ¬ThreeColourable s) : partitionKappa s ≤ 9*(s.card:ℝ)/4 - 1/8 := by
  linarith only [uniformBound s hs bad]

theorem strongGapFactor : (156250 : ℝ) * (1/1000000) = 5/32 := by norm_num

theorem gapFactor : (125000 : ℝ) * (1/1000000) = 1/8 := by norm_num

end QuantumNetwork
