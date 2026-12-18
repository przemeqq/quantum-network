import QuantumNetwork.Sharp
import QuantumNetwork.SharpCases

/-! Relabelling and splitting the minimum for the four potential-11 rows. -/
namespace QuantumNetwork.Sharp

open Slot Labels Potential

variable {X : Type}

def AppendixBase (d : X → X → ℝ) (r Q : Frame X) (pair : Bool) : Prop :=
  refLoss d r ≤ refLoss d Q ∧ ColourZero d r (Q I) ∧
    (pair = true → ColourZero d r (Q O))

noncomputable def appendixP (d : X → X → ℝ) (r : Frame X) (x : X) : ℝ :=
  1400 * d (r I) x - 300 * d (r O) (r S) + 219

noncomputable def appendixQ (d : X → X → ℝ) (r : Frame X) (x : X) : ℝ :=
  360 + 200 * d (r O) x + 200 * d (r S) x - 400 * d (r I) x - 800 * refLoss d r

noncomputable def appendixSingleSlack (d : X → X → ℝ) (r Q : Frame X) (p : ℝ) : ℝ :=
  p - (2000 * refLoss d Q + 4000 * refLoss d r)

noncomputable def appendixPairSlack (d : X → X → ℝ) (r Q : Frame X) (p q : ℝ) : ℝ :=
  1100 - 2000 * refLoss d Q - 8000 * refLoss d r - p - q

/-- The four normalized rows in the potential-11 verifier. The last tests
are the nonnegative slacks corresponding to failure of the strict bounds. -/
structure AppendixCases (d : X → X → ℝ) : Prop where
  rowU : ∀ r Q, AppendixBase d r Q false → SideOrder d r Q →
    0 ≤ appendixSingleSlack d r Q (appendixQ d r (Q I)) →
    0 ≤ appendixSingleSlack d r Q (appendixP d r (Q I)) → False
  rowA : ∀ r Q, AppendixBase d r Q true →
    0 ≤ appendixPairSlack d r Q (appendixP d r (Q I)) (appendixP d r (Q O)) → False
  rowB : ∀ r Q, AppendixBase d r Q true →
    0 ≤ appendixPairSlack d r Q (appendixP d r (Q I)) (appendixQ d r (Q O)) → False
  rowC : ∀ r Q, AppendixBase d r Q true →
    0 ≤ appendixPairSlack d r Q (appendixQ d r (Q I)) (appendixQ d r (Q O)) → False

variable [Fintype X] {d : X → X → ℝ}

private theorem appendix_base_reorder (hd : Admissible d) (r Q : Frame X)
    {c a b i j k : Slot} (hr : rainbow c a b) (hq : rainbow i j k) (pair : Bool)
    (hc : HasColour d r (Q i) c) (hc' : pair = true → HasColour d r (Q j) c)
    (mn : refLoss d r ≤ refLoss d Q) :
    AppendixBase d (reorder r c a b) (reorder Q i j k) pair :=
  ⟨by rwa [loss_reorder hd r hr, loss_reorder hd Q hq],
    colour_reorder hd r (Q i) hr hc, fun h => colour_reorder hd r (Q j) hr (hc' h)⟩

private theorem appendix_min (hd : Admissible d) (r : Frame X) (x : X) {c a b : Slot}
    (hr : rainbow c a b) (hc : colourOf d r x = c) :
    potential11 d r x = min (appendixP d (reorder r c a b) x)
      (appendixQ d (reorder r c a b) x) / 2000 := by
  unfold potential11
  rw [hc]
  simp only [appendixP, appendixQ, loss_reorder hd r hr]
  congr 1
  apply congrArg₂ min
  · cases c <;> first
    | change 1400 * d x (r I) - 300 * d (r O) (r S) + 219 = _
    | change 1400 * d x (r O) - 300 * d (r I) (r S) + 219 = _
    | change 1400 * d x (r S) - 300 * d (r I) (r O) + 219 = _
    all_goals cases a <;> cases b <;> first
    | exact absurd hr (by decide)
    | simp only [reorder, hd.sym]
  · cases c <;> first
    | change 360 + 200 * (d x (r O) + d x (r S) - 2 * d x (r I)) - 800 * refLoss d r = _
    | change 360 + 200 * (d x (r I) + d x (r S) - 2 * d x (r O)) - 800 * refLoss d r = _
    | change 360 + 200 * (d x (r I) + d x (r O) - 2 * d x (r S)) - 800 * refLoss d r = _
    all_goals cases a <;> cases b <;> first
    | exact absurd hr (by decide)
    | (simp only [reorder, hd.sym]; ring)

theorem appendix_of_cases {s : Finset (Frame X)} (hd : Admissible d)
    (cases : AppendixCases d) : AppendixInput d s := by
  intro r _ mn
  constructor
  · intro Q hQ i
    let c := colourOf d r (Q i)
    have hc : HasColour d r (Q i) c := colourOf_min d r (Q i)
    obtain ⟨a, b, j, k, hr, hq, order⟩ := order_side d r Q c i
    let R := reorder r c a b
    let W := reorder Q i j k
    have tests := appendix_base_reorder hd r Q hr hq false hc (fun e => nomatch e) (mn Q hQ)
    have eq : potential11 d r (Q i) =
        min (appendixP d R (W I)) (appendixQ d R (W I)) / 2000 :=
      appendix_min hd r (Q i) hr rfl
    refine lt_of_not_ge fun h => cases.rowU R W tests order ?_ ?_
    · unfold appendixSingleSlack
      rw [loss_reorder hd Q hq, loss_reorder hd r hr]
      linarith only [h, eq, min_le_right (appendixP d R (W I)) (appendixQ d R (W I))]
    · unfold appendixSingleSlack
      rw [loss_reorder hd Q hq, loss_reorder hd r hr]
      linarith only [h, eq, min_le_left (appendixP d R (W I)) (appendixQ d R (W I))]
  · intro Q hQ i j ij colour
    let c := colourOf d r (Q i)
    have hc : HasColour d r (Q i) c := colourOf_min d r (Q i)
    have hc' : HasColour d r (Q j) c := by
      dsimp only [c]
      rw [colour]
      exact colourOf_min d r (Q j)
    obtain ⟨k, hq⟩ := third ij
    obtain ⟨a, b, hr⟩ := others c
    let R := reorder r c a b
    let W := reorder Q i j k
    have tests := appendix_base_reorder hd r Q hr hq true hc (fun _ => hc') (mn Q hQ)
    have flip := hq.turn.swap
    have testsFlip := appendix_base_reorder hd r Q hr flip true hc' (fun _ => hc) (mn Q hQ)
    have ei : potential11 d r (Q i) =
        min (appendixP d R (Q i)) (appendixQ d R (Q i)) / 2000 :=
      appendix_min hd r (Q i) hr rfl
    have ej : potential11 d r (Q j) =
        min (appendixP d R (Q j)) (appendixQ d R (Q j)) / 2000 :=
      appendix_min hd r (Q j) hr colour.symm
    refine lt_of_not_ge fun h => ?_
    rw [ei, ej] at h
    rcases min_choice (appendixP d R (Q i)) (appendixQ d R (Q i)) with mi | mi <;>
      rcases min_choice (appendixP d R (Q j)) (appendixQ d R (Q j)) with mj | mj <;>
      rw [mi, mj] at h
    · apply cases.rowA R W tests
      unfold appendixPairSlack
      rw [loss_reorder hd Q hq, loss_reorder hd r hr]
      change 0 ≤ 1100 - 2000 * refLoss d Q - 8000 * refLoss d r -
        appendixP d R (Q i) - appendixP d R (Q j)
      linarith only [h]
    · apply cases.rowB R W tests
      unfold appendixPairSlack
      rw [loss_reorder hd Q hq, loss_reorder hd r hr]
      change 0 ≤ 1100 - 2000 * refLoss d Q - 8000 * refLoss d r -
        appendixP d R (Q i) - appendixQ d R (Q j)
      linarith only [h]
    · apply cases.rowB R (reorder Q j i k) testsFlip
      unfold appendixPairSlack
      rw [loss_reorder hd Q flip, loss_reorder hd r hr]
      change 0 ≤ 1100 - 2000 * refLoss d Q - 8000 * refLoss d r -
        appendixP d R (Q j) - appendixQ d R (Q i)
      linarith only [h]
    · apply cases.rowC R W tests
      unfold appendixPairSlack
      rw [loss_reorder hd Q hq, loss_reorder hd r hr]
      change 0 ≤ 1100 - 2000 * refLoss d Q - 8000 * refLoss d r -
        appendixQ d R (Q i) - appendixQ d R (Q j)
      linarith only [h]

end QuantumNetwork.Sharp
