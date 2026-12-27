import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity.Basic
import Mathlib.Tactic.Ring

/-!
# Sumowanie premii cykli nieparzystych

`x` oznacza `n - 2`, a `t` liczbę cykli. Dowody sumują lokalne ograniczenia
obwodów przekazane jako hipotezy i sprawdzają wartość dla zadanych wag.
-/

open scoped BigOperators

namespace OddCycleCharge

noncomputable def scale (x t : ℝ) : ℝ := (t * x + 1) / (t - 1)

def base (x D : ℝ) : ℝ := (x + 1) * D

noncomputable def bonus (L D : ℝ) : ℝ := (L + 1) * (1 - D) + 1 / (4 * L)

noncomputable def cap (x t : ℝ) : ℝ := t * (x + 1) + (t - 1) ^ 2 / (4 * (t * x + 1))

noncomputable def loss (x t : ℝ) : ℝ := t / (4 * x) - (t - 1) ^ 2 / (4 * (t * x + 1))

theorem scale_ge {x t : ℝ} (hx : 0 < x) (ht : 2 ≤ t) : x ≤ scale x t := by
  have ht₁ : 0 < t - 1 := by linarith
  exact (le_div_iff₀ ht₁).2 (by linarith only [hx])

theorem scale_pos {x t : ℝ} (hx : 0 < x) (ht : 2 ≤ t) : 0 < scale x t :=
  hx.trans_le (scale_ge hx ht)

theorem bonus_nonneg {L D : ℝ} (hL : 0 < L) (hD : D ≤ 1) : 0 ≤ bonus L D := by
  have hGap := sub_nonneg.mpr hD
  unfold bonus
  positivity

/-- Przy `D = 1 - s²` premia wystarcza na pokrycie `s`. -/
theorem le_bonus {L : ℝ} (hL : 0 < L) (s : ℝ) : s ≤ bonus L (1 - s ^ 2) := by
  have hSquare : 0 ≤ L * (s - 1 / (2 * L)) ^ 2 := by positivity
  have hIdentity : bonus L (1 - s ^ 2) - s = s ^ 2 + L * (s - 1 / (2 * L)) ^ 2 := by
    unfold bonus
    field_simp [hL.ne']
    ring
  linarith only [hSquare, hIdentity, sq_nonneg s]

/-- Po wykorzystaniu najwyżej `t - 1` premii średnica znika z granicy. -/
theorem budget_eq_cap {x t : ℝ} (hx : 0 < x) (ht : 2 ≤ t) (D : ℝ) :
    t * base x D + (t - 1) * bonus (scale x t) D = cap x t := by
  have ht₁ : 0 < t - 1 := by linarith
  have hWeight : 0 < t * x + 1 := by positivity
  unfold base bonus scale cap
  field_simp [ht₁.ne', hWeight.ne']
  ring

/-- Dwa cykle z co najwyżej połową premii oszczędzają co najmniej jedną premię. -/
theorem sum_le_cap_of_two {ι : Type*} [DecidableEq ι] {cycles discounted : Finset ι}
    {x D : ℝ} (perimeter : ι → ℝ) (hx : 0 < x) (hD : D ≤ 1)
    (hSubset : discounted ⊆ cycles) (hCount : 2 ≤ discounted.card)
    (hDiscount : ∀ i ∈ discounted,
      perimeter i ≤ base x D + bonus (scale x cycles.card) D / 2)
    (hOther : ∀ i ∈ cycles \ discounted,
      perimeter i ≤ base x D + bonus (scale x cycles.card) D) :
    ∑ i ∈ cycles, perimeter i ≤ cap x cycles.card := by
  have hCountCycles := hCount.trans (Finset.card_le_card hSubset)
  have ht : 2 ≤ (cycles.card : ℝ) := by exact_mod_cast hCountCycles
  have hr : 2 ≤ (discounted.card : ℝ) := by exact_mod_cast hCount
  let B := base x D
  let R := bonus (scale x cycles.card) D
  have hR : 0 ≤ R := bonus_nonneg (scale_pos hx ht) hD
  have hTotal : (↑(cycles \ discounted).card : ℝ) + discounted.card = cycles.card := by
    exact_mod_cast Finset.card_sdiff_add_card_eq_card hSubset
  have hFirst : ∑ i ∈ discounted, perimeter i ≤ (discounted.card : ℝ) * (B + R / 2) := by
    simpa only [Finset.sum_const, nsmul_eq_mul] using Finset.sum_le_sum hDiscount
  have hRest : ∑ i ∈ cycles \ discounted, perimeter i ≤
      (↑(cycles \ discounted).card : ℝ) * (B + R) := by
    simpa only [Finset.sum_const, nsmul_eq_mul] using Finset.sum_le_sum hOther
  rw [← budget_eq_cap hx ht D, ← Finset.sum_sdiff hSubset]
  change _ ≤ (cycles.card : ℝ) * B + ((cycles.card : ℝ) - 1) * R
  rw [← hTotal]
  nlinarith only [hFirst, hRest, mul_nonneg (sub_nonneg.mpr hr) hR]

/-- Przy jednym wyróżnionym cyklu dopłata `C` znosi się z obniżką reszty. -/
theorem sum_le_cap_of_one {ι : Type*} [DecidableEq ι] {cycles : Finset ι} {i : ι}
    {x D C : ℝ} (perimeter : ι → ℝ) (hx : 0 < x) (ht : 2 ≤ cycles.card)
    (hi : i ∈ cycles) (hFirst : perimeter i ≤ base x D + C)
    (hRest : ∑ j ∈ cycles.erase i, perimeter j ≤
      ((cycles.card : ℝ) - 1) * (base x D + bonus (scale x cycles.card) D) - C) :
    ∑ j ∈ cycles, perimeter j ≤ cap x cycles.card := by
  have ht' : 2 ≤ (cycles.card : ℝ) := by exact_mod_cast ht
  rw [← budget_eq_cap hx ht' D, ← Finset.sum_erase_add _ _ hi]
  linarith only [hFirst, hRest]

/-- Parametr odległości między trzema blokami dla świadectwa wagowego. -/
noncomputable def witnessParameter (x t : ℝ) : ℝ := (t - 1) / (2 * (t * x + 1))

theorem witness_parameter_range {x t : ℝ} (hx : 1 ≤ x) (ht : 2 ≤ t) :
    0 ≤ witnessParameter x t ∧ witnessParameter x t ≤ 1 := by
  have hNumerator : 0 ≤ t - 1 := by linarith
  have hDenominator : 0 < 2 * (t * x + 1) := by positivity
  constructor
  · exact div_nonneg hNumerator hDenominator.le
  · apply (div_le_iff₀ hDenominator).2
    nlinarith only [ht, mul_nonneg (show 0 ≤ t by linarith) (sub_nonneg.mpr hx)]

/-- Wagi `tx+1, t-1, t-1` i jedna krawędź jednobarwna dają wartość granicy. -/
theorem witness_value {x t : ℝ} (hx : 0 < x) (ht : 2 ≤ t) :
    let s := witnessParameter x t
    (t * x + 1) * (1 - s ^ 2) + (t - 1) * ((1 + s) / 2) +
      (t - 1) * ((1 + s) / 2) + 1 * 0 = cap x t := by
  have hWeight : 0 < t * x + 1 := by positivity
  dsimp [witnessParameter, cap]
  field_simp [hWeight.ne']
  ring

/-- Jawna różnica między stratą dla `t` cykli a stratą dla dwóch cykli. -/
theorem loss_sub_two {x t : ℝ} (hx : 0 < x) (ht : 2 ≤ t) :
    loss x t - loss x 2 = (t - 2) * (x + 1) ^ 2 / (4 * x * (t * x + 1) * (2 * x + 1)) := by
  have hWeight : 0 < t * x + 1 := by positivity
  have hWeightTwo : 0 < 2 * x + 1 := by positivity
  unfold loss
  field_simp [hx.ne', hWeight.ne', hWeightTwo.ne']
  ring

theorem loss_min_at_two {x t : ℝ} (hx : 0 < x) (ht : 2 ≤ t) :
    loss x 2 ≤ loss x t := by
  apply sub_nonneg.mp
  rw [loss_sub_two hx ht]
  exact div_nonneg (mul_nonneg (sub_nonneg.mpr ht) (sq_nonneg _)) (by positivity)

theorem loss_strict_above_two {x t : ℝ} (hx : 0 < x) (ht : 2 < t) :
    loss x 2 < loss x t := by
  apply sub_pos.mp
  rw [loss_sub_two hx ht.le]
  have ht₀ := sub_pos.mpr ht
  positivity

#print axioms scale_ge
#print axioms scale_pos
#print axioms bonus_nonneg
#print axioms le_bonus
#print axioms budget_eq_cap
#print axioms sum_le_cap_of_two
#print axioms sum_le_cap_of_one
#print axioms witness_parameter_range
#print axioms witness_value
#print axioms loss_sub_two
#print axioms loss_min_at_two
#print axioms loss_strict_above_two

end OddCycleCharge
