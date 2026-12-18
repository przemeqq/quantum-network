import QuantumNetwork.SharpBridge
import QuantumNetwork.SharpSmallLink
import QuantumNetwork.SharpFinite
import QuantumNetwork.SharpClassification

/-! The two finite premises in this file are intentionally visible.
The generic proof uses neither an external oracle nor a new axiom. -/
namespace QuantumNetwork.Sharp

/-- All deficits over finite triangle partitions of chromatic number above three. -/
def deficits : Set ℝ :=
  {z | ∃ (X : Type) (_ : Fintype X) (s : Finset (Frame X)),
    TrianglePartition s ∧ ¬ ThreeColourable s ∧ z = 9 * (s.card : ℝ) / 4 - partitionKappa s}

theorem sharp_witness : (11 / 20 : ℝ) ∈ deficits := by
  refine ⟨Fin 7, inferInstance, Example.triangles, Example.partition, Example.obstruction, ?_⟩
  rw [Example.exactSeven, show Example.triangles.card = 4 by decide]
  norm_num

variable {X : Type} [Fintype X] {s : Finset (Frame X)}

theorem checked_inputs (trees : Certified) (small : scanPass = true) : Inputs s :=
  trees.inputs fun _ hd => small_of_scan hd (small_template_bounds hd) small

theorem checked_gap (trees : Certified) (small : scanPass = true)
    (hs : TrianglePartition s) (bad : ¬ ThreeColourable s) :
    11/20 ≤ 9 * (s.card : ℝ) / 4 - partitionKappa s ∧
    (7 ≤ s.card → 11/20 < 9 * (s.card : ℝ) / 4 - partitionKappa s) := by
  have inputs : Inputs s := checked_inputs trees small
  constructor
  · linarith only [uniform_gap inputs hs bad]
  · intro n
    linarith only [strict_gap inputs hs bad n]

theorem sharp_minimum (trees : Certified) (small : scanPass = true) :
    IsLeast deficits (11 / 20 : ℝ) := by
  refine ⟨sharp_witness, ?_⟩
  rintro z ⟨Y, inst, u, part, bad, rfl⟩
  exact (checked_gap trees small part bad).1

theorem cStar (trees : Certified) (small : scanPass = true) :
    sInf deficits = 11 / 20 :=
  (sharp_minimum trees small).csInf_eq

end QuantumNetwork.Sharp
