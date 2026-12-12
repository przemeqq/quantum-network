import QuantumNetwork.Petersen
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Archimedean

/-! Passage from the all-weights copositivity constraint to the five-slot tests.
Slots may coincide. The sum in 'form' uses ordered pairs, including the diagonal. -/

namespace QuantumNetwork

abbrev Lab := Fin 15
abbrev Dist := Lab → Lab → ℝ
abbrev Weights := Lab → ℝ

noncomputable def form (d : Dist) (u v : Weights) :=
  ∑ i, ∑ j, u i * v j * d i j

structure Admissible (d : Dist) : Prop where
  pos : ∀ i j, 0 ≤ d i j
  diag : ∀ i, d i i = 0
  sym : ∀ i j, d i j = d j i
  tri : ∀ i j k, d i k ≤ d i j + d j k
  pt : ∀ i j k l, d i j * d k l ≤ d i k * d j l + d i l * d j k
  mass : ∀ w : Weights, (∀ i, 0 ≤ w i) → 2 * form d w w ≤ (∑ i, w i)^2

private noncomputable def atom (a : Lab) (s : ℝ) : Weights :=
  fun i => if a = i then s else 0

private theorem atom_pos {s : ℝ} (h : 0 ≤ s) (a i : Lab) : 0 ≤ atom a s i := by
  unfold atom
  split <;> simp [h]

private theorem atom_sum (a : Lab) (s : ℝ) : (∑ i, atom a s i) = s := by
  simp [atom]

private theorem addLeft (d : Dist) (u v w : Weights) :
    form d (u+v) w = form d u w + form d v w := by
  simp only [form, Pi.add_apply, add_mul, Finset.sum_add_distrib]

private theorem addRight (d : Dist) (u v w : Weights) :
    form d u (v+w) = form d u v + form d u w := by
  simp only [form, Pi.add_apply, mul_add, add_mul, Finset.sum_add_distrib]

private theorem atom_form (d : Dist) (i j : Lab) (s t : ℝ) :
    form d (atom i s) (atom j t) = s*t*d i j := by
  simp [form, atom, ite_mul, mul_ite]

set_option maxHeartbeats 800000 in
noncomputable def Admissible.space {d : Dist} (h : Admissible d) : Space Lab where
  d := d
  C := 1
  pos := h.pos
  diag := h.diag
  sym := h.sym
  tri := h.tri
  pt := h.pt
  mass := by
    intro x a b c e i j k l m hi hj hk hl hm
    have H := h.mass (atom x i + atom a j + atom b k + atom c l + atom e m)
      (fun r => add_nonneg (add_nonneg (add_nonneg (add_nonneg
        (atom_pos hi x r) (atom_pos hj a r)) (atom_pos hk b r))
        (atom_pos hl c r)) (atom_pos hm e r))
    simp only [addLeft, addRight, atom_form, Pi.add_apply, Finset.sum_add_distrib,
      atom_sum, h.diag, h.sym] at H
    linarith only [H]

theorem upper {d : Dist} (h : Admissible d) : score d id ≤ 1241/56 := by
  have H : score d id ≤ 1241/56 * 1 := petersen h.space id
  simpa using H

end QuantumNetwork
