import QuantumNetwork.Gap

/-! A sharp barrier for pseudometrics pulled back from at most three points.
The argument needs only the triangle inequalities and the mass tests. -/
namespace QuantumNetwork
open Slot Classical

namespace Space
variable (g : Space Slot)

/-- No image of three slots has larger perimeter than the full triangle. -/
private theorem full (v : Frame Slot) : g.loss id ≤ g.loss v := by
  have a := g.tri I O S
  have b := g.tri O S I
  have c := g.tri S I O
  have p := g.pos I O
  have q := g.pos I S
  have r := g.pos O S
  simp only [loss, gap, id_eq] at *
  cases v I <;> cases v O <;> cases v S <;>
    simp only [g.diag, g.sym] at * <;> linarith only [a, b, c, p, q, r]

/-- One repeated colour, together with three full triangles, costs 11/20.
The weights 5,5,3 have product ratios 5,3,3 on the three sides. -/
private theorem repeated (v : Frame Slot) (h : ¬Function.Injective v) :
    11/20*g.C ≤ g.loss v + 3*g.loss id := by
  have dup : v I = v O ∨ v I = v S ∨ v O = v S := by
    by_contra! diff
    apply h
    intro i j
    cases i <;> cases j <;> simp_all [Ne.symm]
  have test (a b c : Slot) : 5*g.d a b + 3*g.d a c + 3*g.d b c ≤ 169/20*g.C := by
    linarith only [g.mass a b c a b 5 5 3 0 0 (by norm_num) (by norm_num)
      (by norm_num) (by norm_num) (by norm_num)]
  have l := test I O S
  have m := test I S O
  have n := test O S I
  have p := g.pos I O
  have side (i j : Slot) :
      11/20*g.C ≤ 9/4*g.C - 2*g.d i j + 3*g.loss id := by
    cases i <;> cases j <;> simp only [loss, gap, id_eq, g.diag, g.sym] at l m n p ⊢ <;>
      linarith only [l, m, n, p]
  unfold loss gap
  rcases dup with e | e | e
  · rw [e, g.diag]
    simpa only [loss, gap, zero_add, two_mul] using side (v O) (v S)
  · rw [e, g.diag]
    simpa only [loss, gap, add_zero, two_mul] using side (v O) (v S)
  · rw [e, g.diag, g.sym (v S) (v I)]
    simpa only [loss, gap, add_zero, two_mul] using side (v I) (v S)

end Space

/-- For four or more triangles, no map into a three-point space can beat
the seven-vertex construction on the non-three-colourable class. -/
theorem threeClassBarrier {X : Type} (s : Finset (Frame X)) (many : 4 ≤ s.card)
    (bad : ¬ThreeColourable s) (g : Space Slot) (c : X → Slot) :
    11/20*g.C ≤ ∑ q ∈ s, g.loss (c ∘ q) := by
  have existsBad : ∃ q ∈ s, ¬Function.Injective (c ∘ q) := by
    by_contra! allGood
    exact bad ⟨c, allGood⟩
  obtain ⟨q, hq, dup⟩ := existsBad
  have count : (3 : ℝ) ≤ ((s.erase q).card : ℝ) := by
    have le : 3 ≤ (s.erase q).card := by
      rw [Finset.card_erase_of_mem hq]
      exact Nat.le_sub_one_of_lt many
    exact_mod_cast le
  have nonneg : 0 ≤ g.loss id := g.nonneg _ _ _
  have estimate : ∑ _ ∈ s.erase q, g.loss id ≤ ∑ v ∈ s.erase q, g.loss (c ∘ v) :=
    Finset.sum_le_sum (fun v _ => g.full (c ∘ v))
  rw [Finset.sum_const, nsmul_eq_mul] at estimate
  rw [← Finset.add_sum_erase _ _ hq]
  linarith only [estimate, mul_le_mul_of_nonneg_right count nonneg, g.repeated _ dup]

end QuantumNetwork
