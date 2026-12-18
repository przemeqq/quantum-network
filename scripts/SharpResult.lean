import SharpCompiled
import QuantumNetwork.SharpConclusion

/-! Final statements, using the two closed computations in SharpCompiled. -/
namespace QuantumNetwork.Sharp.Compiled

theorem exactMinimum : IsLeast deficits (11 / 20 : ℝ) :=
  sharp_minimum certificates enumeration

theorem exactConstant : sInf deficits = 11 / 20 :=
  cStar certificates enumeration

open Labels

variable {X : Type} [Fintype X] {s : Finset (Frame X)}

theorem uniform (hs : TrianglePartition s) (bad : ¬ ThreeColourable s) :
    11/20 ≤ 9 * (s.card : ℝ) / 4 - partitionKappa s ∧
    (7 ≤ s.card → 11/20 < 9 * (s.card : ℝ) / 4 - partitionKappa s) :=
  checked_gap certificates enumeration hs bad

theorem refinement {d : X → X → ℝ} (hd : Admissible d) (hs : TrianglePartition s)
    (bad : ¬ ThreeColourable s) (n : 7 ≤ s.card) {r : Frame X}
    (hr : r ∈ s) (mn : ∀ Q ∈ s, refLoss d r ≤ refLoss d Q) :
    11/20 + max (half s.card : ℝ) ((s.card : ℝ) - 11) * refLoss d r <
      ∑ T ∈ s, refLoss d T := by
  have inputs : Inputs s := checked_inputs certificates enumeration
  exact pointwise hd hs bad n (inputs.transport d hd) (inputs.endpoint d hd)
    (inputs.small d hd) (inputs.appendix d hd) hr mn

theorem tensor (hs : TrianglePartition s) (bad : ¬ ThreeColourable s)
    {τ : ℝ} (transfer : τ ≤ partitionKappa s) :
    11/20 ≤ 9 * (s.card : ℝ) / 4 - τ :=
  tensor_gap (checked_inputs certificates enumeration) hs bad transfer

theorem tensorStrict (hs : TrianglePartition s) (bad : ¬ ThreeColourable s)
    (n : 7 ≤ s.card) {τ : ℝ} (transfer : τ ≤ partitionKappa s) :
    11/20 < 9 * (s.card : ℝ) / 4 - τ :=
  ((uniform hs bad).2 n).trans_le (sub_le_sub_left transfer _)

#check exactMinimum
#check exactConstant
#check uniform
#check refinement
#check tensor
#check tensorStrict

#print axioms exactMinimum
#print axioms exactConstant
#print axioms uniform
#print axioms refinement
#print axioms tensor
#print axioms tensorStrict
end QuantumNetwork.Sharp.Compiled
