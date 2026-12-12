import QuantumNetwork.Gap

/-! The seven-vertex example in the uniform-gap note.
The four triangles induce a K4 on vertices 0 through 3. -/
namespace QuantumNetwork.Example
open Slot

local instance : Fintype Slot := ⟨{I,O,S}, by intro i; cases i <;> simp⟩

def triangles : Finset (Frame (Fin 7)) :=
  {frame 0 1 2, frame 0 3 4, frame 1 3 5, frame 2 3 6}

theorem partition : TrianglePartition triangles := by
  constructor
  · unfold Function.Injective
    decide +kernel
  · decide +kernel

theorem obstruction : ¬ThreeColourable triangles := by
  rintro ⟨c, h⟩
  have a := h (frame 0 1 2) (by decide)
  have b := h (frame 0 3 4) (by decide)
  have d := h (frame 1 3 5) (by decide)
  have e := h (frame 2 3 6) (by decide)
  have noFour : ∀ i j k l : Slot, i ≠ j → i ≠ k → j ≠ k →
      i ≠ l → j ≠ l → k ≠ l → False := by
    intro i j k l
    cases i <;> cases j <;> cases k <;> cases l <;> decide
  exact noFour (c 0) (c 1) (c 2) (c 3)
    (a.ne (show I ≠ O by decide)) (a.ne (show I ≠ S by decide))
    (a.ne (show O ≠ S by decide)) (b.ne (show I ≠ O by decide))
    (d.ne (show I ≠ O by decide)) (e.ne (show I ≠ O by decide))

theorem bound : partitionKappa triangles ≤ 283/32 := by
  have h := uniformBound triangles partition obstruction
  rw [show triangles.card = 4 by decide] at h
  norm_num at h ⊢
  exact h

end QuantumNetwork.Example
