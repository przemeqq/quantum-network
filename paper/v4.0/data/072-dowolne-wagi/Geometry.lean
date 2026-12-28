import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
# Geometry of the triangle test in Paper II

Positions may coincide. Distances `p` are normalised by a positive diameter
`D`. The five-position mass test below is the corresponding restriction of
the mass test in the original scale, with masses added at coinciding sites.
-/

namespace OddCycleGeometry

variable {V : Type*}

structure Geometry (p : V → V → ℝ) : Prop where
  diameter : ∀ a b, p a b ≤ 1
  symm : ∀ a b, p a b = p b a
  triangle : ∀ a b c, p a c ≤ p a b + p b c
  ptolemy : ∀ a b u v, p a b * p u v ≤ p a u * p b v + p a v * p b u

def MassTest5 (p : V → V → ℝ) (D : ℝ) : Prop :=
  ∀ a b c P Q, ∀ i j k m n : ℝ, 0 ≤ i → 0 ≤ j → 0 ≤ k → 0 ≤ m → 0 ≤ n →
    D * (i * j * p a b + j * k * p b c + k * i * p c a +
      i * m * p a P + j * m * p b P + k * m * p c P +
      i * n * p a Q + j * n * p b Q + k * n * p c Q +
      m * n * p P Q) ≤ (i + j + k + m + n) ^ 2 / 4

noncomputable def perimeter (p : V → V → ℝ) (a b c : V) : ℝ :=
  p a b + p b c + p c a

noncomputable def ptolemySlack (p : V → V → ℝ) (a b c u v : V) : ℝ :=
  p a u * p b v + p a v * p b u + p b u * p c v + p b v * p c u +
    p c u * p a v + p c v * p a u - perimeter p a b c * p u v

noncomputable def rowSlack (p : V → V → ℝ) (a b c u v : V) : ℝ :=
  p a u + p b u + p c u + p a v + p b v + p c v - perimeter p a b c - 1 +
    2 * (1 - p u v)

/-- The edge estimate `wc:edge-bound` for any triangle and any pair. -/
theorem edge_bound {p : V → V → ℝ} (h : Geometry p) (a b c u v : V) :
    0 ≤ ptolemySlack p a b c u v ∧
    (3 - perimeter p a b c) * (1 - p u v) + 2 * ptolemySlack p a b c u v ≤
      3 * rowSlack p a b c u v := by
  have hab := h.ptolemy a b u v
  have hbc := h.ptolemy b c u v
  have hca := h.ptolemy c a u v
  constructor
  · unfold ptolemySlack perimeter
    nlinarith only [hab, hbc, hca]
  · let defect := fun i j => 1 - p i j
    have hd (i j : V) : 0 ≤ defect i j := sub_nonneg.mpr (h.diameter i j)
    have hcolumn (i j w : V) : defect i w + defect j w ≤ 1 + defect i j := by
      dsimp [defect]
      linarith only [h.triangle i w j, h.symm w j]
    have hrow (i : V) : defect i u + defect i v ≤ 1 + defect u v := by
      dsimp [defect]
      linarith only [h.triangle u i v, h.symm u i]
    have hgroup (i j k : V) (w z : V) :
        defect i w * (defect j z + defect k z) ≤ defect i w * (1 + defect j k) :=
      mul_le_mul_of_nonneg_left (hcolumn j k z) (hd i w)
    have hcap (i j k : V) :
        defect j k * (defect i u + defect i v) ≤ defect j k * (1 + defect u v) :=
      mul_le_mul_of_nonneg_left (hrow i) (hd j k)
    have hA := hgroup a b c u v
    have hB := hgroup b c a u v
    have hC := hgroup c a b u v
    have hA' := hgroup a b c v u
    have hB' := hgroup b c a v u
    have hC' := hgroup c a b v u
    have hCapA := hcap a b c
    have hCapB := hcap b c a
    have hCapC := hcap c a b
    dsimp [defect] at hA hB hC hA' hB' hC' hCapA hCapB hCapC
    unfold ptolemySlack rowSlack perimeter
    nlinarith only [hA, hB, hC, hA', hB', hC', hCapA, hCapB, hCapC]

/-- For a diameter pair `P,Q`, `rowSlack` is the triangle slack `g_T`. -/
theorem diameter_slack {p : V → V → ℝ} (h : Geometry p) (a b c P Q : V)
    (hPQ : p P Q = 1) : 0 ≤ rowSlack p a b c P Q := by
  obtain ⟨hS, hG⟩ := edge_bound h a b c P Q
  rw [hPQ, sub_self, mul_zero, zero_add] at hG
  linarith only [hS, hG]

/-- The test at `q = 0` in `weights:mixed-test`, before discarding `g_T`. -/
theorem triangle_test {p : V → V → ℝ} {D z : ℝ} (hMass : MassTest5 p D)
    (hz : 1 ≤ z) (a b c P Q : V) (hPQ : p P Q = 1) :
    D * (z * (z + perimeter p a b c - 1) + (z - 1) * rowSlack p a b c P Q) ≤
      (z + 1 / 2) ^ 2 := by
  have hExtra := sub_nonneg.mpr hz
  have h := hMass a b c P Q 1 1 1 (z - 1) (z - 1)
    (by norm_num) (by norm_num) (by norm_num) hExtra hExtra
  rw [hPQ] at h
  unfold rowSlack perimeter
  rw [hPQ]
  nlinarith only [h]

noncomputable def excessLine (z s D : ℝ) : ℝ :=
  ((z + 1) * s ^ 2 + 1 / (4 * z)) / D

/-- The triangle bound of `odd-mixing.tex`, with its diameter slacks. -/
theorem triangle_bound {p : V → V → ℝ} {D z s : ℝ}
    (h : Geometry p) (hMass : MassTest5 p D) (hD₀ : 0 < D)
    (hD : D = 1 - s ^ 2) (hz : 1 ≤ z) (a b c P Q : V) (hPQ : p P Q = 1) :
    perimeter p a b c - 2 ≤ excessLine z s D ∧
      (1 < z → perimeter p a b c - 2 = excessLine z s D →
        rowSlack p a b c P Q = 0 ∧ ptolemySlack p a b c P Q = 0) := by
  have hz₀ : 0 < z := by linarith only [hz]
  have hs₀ := diameter_slack h a b c P Q hPQ
  have hProd := mul_nonneg hD₀.le (mul_nonneg (sub_nonneg.mpr hz) hs₀)
  have hTest := triangle_test hMass hz a b c P Q hPQ
  have hLine : (z + 1 / 2) ^ 2 = D * z * (z + 1 + excessLine z s D) := by
    unfold excessLine
    field_simp [hD₀.ne', hz₀.ne']
    rw [hD]
    ring
  rw [hLine] at hTest
  constructor
  · apply (mul_le_mul_iff_right₀ (mul_pos hD₀ hz₀)).mp
    nlinarith only [hTest, hProd]
  · intro hz' hEq
    have hGap := congrArg (fun x => D * z * x) hEq
    have hProd' : D * (z - 1) * rowSlack p a b c P Q ≤ 0 := by
      nlinarith only [hTest, hGap]
    have hZero : rowSlack p a b c P Q = 0 := le_antisymm
      (nonpos_of_mul_nonpos_right hProd' (mul_pos hD₀ (sub_pos.mpr hz'))) hs₀
    obtain ⟨hS, hG⟩ := edge_bound h a b c P Q
    rw [hPQ, sub_self, mul_zero, zero_add, hZero, mul_zero] at hG
    exact ⟨hZero, le_antisymm (by linarith only [hG]) hS⟩

/-- Equality in the triangle bound fixes the parameter `s` used in Paper II. -/
theorem triangle_contact {p : V → V → ℝ} {D z s : ℝ}
    (h : Geometry p) (hMass : MassTest5 p D) (hD₀ : 0 < D)
    (hD : D = 1 - s ^ 2) (hs : 0 ≤ s) (hz : 1 < z) (a b c P Q : V)
    (hPQ : p P Q = 1) (hEq : perimeter p a b c - 2 = excessLine z s D) :
    z * s = 1 / 2 := by
  have hz₀ : 0 < z := by linarith only [hz]
  have hs₀ : 0 < s := by
    by_contra! hZero
    have hsZero := le_antisymm hZero hs
    have hNext := (triangle_bound h hMass hD₀ hD (show 1 ≤ z + 1 by linarith only [hz])
      a b c P Q hPQ).1
    rw [hEq] at hNext
    have hEval (w : ℝ) : excessLine w s D = (1 / (4 * w)) / D := by
      unfold excessLine
      rw [hsZero]
      ring
    rw [hEval z, hEval (z + 1)] at hNext
    have hInv : 1 / (4 * (z + 1)) < 1 / (4 * z) :=
      div_lt_div_of_pos_left (by norm_num) (by linarith only [hz]) (by linarith)
    exact (not_lt_of_ge hNext) (div_lt_div_of_pos_right hInv hD₀)
  have hsHalf : s < 1 / 2 := by
    by_contra! hBig
    have hSquare : (1 / 4 : ℝ) ≤ s ^ 2 := by
      nlinarith only [mul_nonneg (sub_nonneg.mpr hBig) (show 0 ≤ s + 1 / 2 by linarith only [hs])]
    have hScale := mul_le_mul_of_nonneg_left hSquare (show 0 ≤ z + 2 by linarith only [hz])
    have hId : (z + 2) / 4 + 1 / (4 * z) - 1 = (z - 1) ^ 2 / (4 * z) := by
      field_simp [hz₀.ne']
      ring
    have hPos := div_pos (pow_pos (sub_pos.mpr hz) 2) (show 0 < 4 * z by linarith only [hz])
    have hEx : 1 < excessLine z s D := by
      unfold excessLine
      apply (lt_div_iff₀ hD₀).2
      rw [hD]
      linarith only [hId, hPos, hScale]
    rw [← hEq] at hEx
    unfold perimeter at hEx
    linarith only [h.diameter a b, h.diameter b c, h.diameter c a, hEx]
  let t := 1 / (2 * s)
  have ht : 1 ≤ t := (le_div_iff₀ (show 0 < 2 * s by linarith only [hs₀])).2
    (by linarith only [hsHalf])
  have ht₀ : 0 < t := by linarith only [ht]
  have hts : t * s = 1 / 2 := by
    dsimp [t]
    field_simp [hs₀.ne']
  have hNext := (triangle_bound h hMass hD₀ hD ht a b c P Q hPQ).1
  have hDiff : D * (excessLine z s D - excessLine t s D) = (z * s - 1 / 2) ^ 2 / z := by
    have hCancel (A B : ℝ) : D * (A / D - B / D) = A - B := by
      field_simp [hD₀.ne']
    have hConst : 1 / (4 * t) = s / 2 := by
      apply (div_eq_iff (show 4 * t ≠ 0 by linarith only [ht₀])).mpr
      linarith only [hts]
    have hLinear : (t + 1) * s ^ 2 = s / 2 + s ^ 2 := by
      have hMul := congrArg (fun r : ℝ => r * s) hts
      nlinarith only [hMul]
    unfold excessLine
    rw [hCancel, hConst, hLinear]
    field_simp [hz₀.ne']
    ring
  rw [hEq] at hNext
  have hNonpos := mul_nonpos_of_nonneg_of_nonpos hD₀.le (sub_nonpos.mpr hNext)
  rw [hDiff] at hNonpos
  have hSq : (z * s - 1 / 2) ^ 2 ≤ 0 := by
    simpa only [zero_mul] using (div_le_iff₀ hz₀).mp hNonpos
  exact sub_eq_zero.mp ((sq_nonpos_iff _).mp hSq)

#print axioms edge_bound
#print axioms diameter_slack
#print axioms triangle_test
#print axioms triangle_bound
#print axioms triangle_contact

end OddCycleGeometry
