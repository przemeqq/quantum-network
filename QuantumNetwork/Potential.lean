import QuantumNetwork.Matching
import Mathlib.Data.Fintype.Sum

/-!
Argument globalny z sekcji o potencjałach w artykule `uniform.tex`.
Nierówności lokalne dla potencjałów pozostają przesłankami. Wynik dotyczy
sumy deficytów dla ustalonej pseudometryki. Do ścisłego ograniczenia
`partitionKappa` potrzebny jest jeszcze dowód osiągania supremum.
-/
namespace QuantumNetwork.Potential
open Slot
open QuantumNetwork.Labels (refLoss)

variable {X : Type}

local instance : Fintype Slot :=
  ⟨{I, O, S}, by intro i; cases i <;> simp⟩

/-- Wierzchołek mający wystąpienie także poza trójkątem `T`. -/
def SharedAt (s : Finset (Frame X)) (T : Frame X) (x : X) : Prop :=
  ∃ U ∈ s, U ≠ T ∧ ∃ k, U k = x

/-- Konflikt na dwóch wspólnych wierzchołkach daje trzy różne trójkąty. -/
theorem threeTriangles {s : Finset (Frame X)} (hs : TrianglePartition s)
    (bad : ¬ ThreeColourable s) (c : X → Slot) :
    ∃ T ∈ s, ∃ U ∈ s, ∃ V ∈ s, T ≠ U ∧ T ≠ V ∧ U ≠ V ∧
      ∃ i j k l, i ≠ j ∧ U k = T i ∧ V l = T j ∧ c (T i) = c (T j) := by
  classical
  by_contra no
  apply bad
  have localInj (T : Frame X) (hT : T ∈ s) :
      Set.InjOn (c ∘ T) {i | SharedAt s T (T i)} := by
    intro i hi j hj eq
    by_contra ne
    obtain ⟨U, hU, UT, k, hk⟩ := hi
    obtain ⟨V, hV, VT, l, hl⟩ := hj
    have UV : U ≠ V := by
      rintro rfl
      exact ne (hs.meet T hT U hU UT.symm i k j l hk.symm hl.symm)
    exact no ⟨T, hT, U, hU, V, hV, UT.symm, VT.symm, UV, i, j, k, l, ne, hk, hl, eq⟩
  have extend (T : Frame X) (hT : T ∈ s) :
      ∃ f : Slot → Slot, Function.Injective f ∧
        ∀ i, SharedAt s T (T i) → f i = c (T i) := by
    have into : Set.MapsTo (c ∘ T) {i | SharedAt s T (T i)} (Finset.univ : Finset Slot) :=
      fun _ _ => Finset.mem_univ _
    obtain ⟨g, hg⟩ := into.exists_equiv_extend_of_card_eq (by simp) (localInj T hT)
    exact ⟨fun i => (g i : Slot), fun _ _ e => g.injective (Subtype.ext e), hg⟩
  let f (T : Frame X) (hT : T ∈ s) := (extend T hT).choose
  have compatible {U T : Frame X} (hU : U ∈ s) (hT : T ∈ s) {j i : Slot}
      (eq : U j = T i) : f U hU j = f T hT i := by
    by_cases same : U = T
    · subst U
      rw [hs.inj T hT eq]
    · change (extend U hU).choose j = (extend T hT).choose i
      rw [(extend U hU).choose_spec.2 j ⟨T, hT, Ne.symm same, i, eq.symm⟩,
          (extend T hT).choose_spec.2 i ⟨U, hU, same, j, eq⟩, eq]
  let occurs (x : X) := ∃ T ∈ s, ∃ i, T i = x
  let colour (x : X) : Slot := if hx : occurs x then
    f hx.choose hx.choose_spec.1 hx.choose_spec.2.choose else I
  have agrees (T : Frame X) (hT : T ∈ s) (i : Slot) : colour (T i) = f T hT i := by
    have hx : occurs (T i) := ⟨T, hT, i, rfl⟩
    unfold colour
    rw [dif_pos hx]
    exact compatible hx.choose_spec.1 hT hx.choose_spec.2.choose_spec
  refine ⟨colour, fun T hT i j e => (extend T hT).choose_spec.1 ?_⟩
  exact (agrees T hT i).symm.trans (e.trans (agrees T hT j))

private def otherSlots : Slot → Slot × Slot
  | I => (O, S)
  | O => (I, S)
  | S => (I, O)

noncomputable def colourCost (d : X → X → ℝ) (r : Frame X) (x : X) (i : Slot) : ℝ :=
  2 * d x (r i) + d (r i) (r (otherSlots i).1) + d (r i) (r (otherSlots i).2)

private theorem exists_min_colour (d : X → X → ℝ) (r : Frame X) (x : X) :
    ∃ i, ∀ j, colourCost d r x i ≤ colourCost d r x j := by
  obtain ⟨i, _, hi⟩ := Finset.exists_min_image Finset.univ (colourCost d r x)
    ⟨I, Finset.mem_univ I⟩
  exact ⟨i, fun j => hi j (Finset.mem_univ j)⟩

/-- Ustalamy jeden kolor minimalizujący koszt dla każdego wierzchołka. -/
noncomputable def colourOf (d : X → X → ℝ) (r : Frame X) (x : X) : Slot :=
  (exists_min_colour d r x).choose

theorem colourOf_min (d : X → X → ℝ) (r : Frame X) (x : X) (j : Slot) :
    colourCost d r x (colourOf d r x) ≤ colourCost d r x j :=
  (exists_min_colour d r x).choose_spec j

noncomputable def potential7 (d : X → X → ℝ) (r : Frame X) (x : X) : ℝ :=
  min (230 * d x (r (colourOf d r x)) - 1) 60 / 500

noncomputable def potential11 (d : X → X → ℝ) (r : Frame X) (x : X) : ℝ :=
  let i := colourOf d r x
  let j := (otherSlots i).1
  let k := (otherSlots i).2
  let p := 1400 * d x (r i) - 300 * d (r j) (r k) + 219
  let q := 360 + 200 * (d x (r j) + d x (r k) - 2 * d x (r i)) - 800 * refLoss d r
  min p q / 2000

/-- Dwie nierówności lokalne, dla jednego wierzchołka i dla pary o tym samym kolorze. -/
structure LocalBounds (s : Finset (Frame X)) (d : X → X → ℝ) (r : Frame X)
    (P : X → ℝ) (a b bound : ℝ) : Prop where
  single : ∀ T ∈ s, ∀ i, P (T i) < refLoss d T + a * refLoss d r
  pair : ∀ T ∈ s, ∀ i j, i ≠ j → colourOf d r (T i) = colourOf d r (T j) →
    bound < refLoss d T + b * refLoss d r + P (T i) + P (T j)

/-- Sumujemy trzy nierówności lokalne i odejmujemy minimalny deficyt
od deficytu każdego z pozostałych trójkątów. -/
theorem sumLoss_gt {s : Finset (Frame X)} (hs : TrianglePartition s)
    (bad : ¬ ThreeColourable s) {d : X → X → ℝ} {r : Frame X}
    (mn : ∀ T ∈ s, refLoss d r ≤ refLoss d T)
    {P : X → ℝ} {a b bound : ℝ} (localBounds : LocalBounds s d r P a b bound) :
    bound + ((s.card : ℝ) - (3 + 2 * a + b)) * refLoss d r <
      ∑ T ∈ s, refLoss d T := by
  classical
  obtain ⟨T, hT, U, hU, V, hV, TU, TV, UV, i, j, k, l, ij, hk, hl, eq⟩ :=
    threeTriangles hs bad (colourOf d r)
  have first := localBounds.single U hU k
  have second := localBounds.single V hV l
  rw [hk] at first
  rw [hl] at second
  have pair := localBounds.pair T hT i j ij eq
  have sub : ({T, U, V} : Finset (Frame X)) ⊆ s :=
    Finset.insert_subset hT (Finset.insert_subset hU (Finset.singleton_subset_iff.mpr hV))
  have other := Finset.sum_le_sum_of_subset_of_nonneg
    (f := fun Q => refLoss d Q - refLoss d r) sub
    (fun Q hQ _ => sub_nonneg.mpr (mn Q hQ))
  rw [Finset.sum_insert (by simp [TU, TV]), Finset.sum_insert (by simpa using UV),
    Finset.sum_singleton, Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul] at other
  linarith only [first, second, pair, other]

theorem sumLoss_gt11 {s : Finset (Frame X)} (hs : TrianglePartition s)
    (bad : ¬ ThreeColourable s) {d : X → X → ℝ} {r : Frame X}
    (mn : ∀ T ∈ s, refLoss d r ≤ refLoss d T)
    (loc : LocalBounds s d r (potential11 d r) 2 4 (11 / 20)) :
    11 / 20 + ((s.card : ℝ) - 11) * refLoss d r < ∑ T ∈ s, refLoss d T := by
  have h := sumLoss_gt hs bad mn loc
  norm_num at h
  exact h

theorem sumLoss_gt_large {s : Finset (Frame X)} (hs : TrianglePartition s)
    (bad : ¬ ThreeColourable s) (n : 11 ≤ s.card) {d : X → X → ℝ} {r : Frame X}
    (mn : ∀ T ∈ s, refLoss d r ≤ refLoss d T) (nonneg : 0 ≤ refLoss d r)
    (loc : LocalBounds s d r (potential11 d r) 2 4 (11 / 20)) :
    11 / 20 < ∑ T ∈ s, refLoss d T := by
  have size : (11 : ℝ) ≤ s.card := by exact_mod_cast n
  linarith only [sumLoss_gt11 hs bad mn loc, mul_nonneg (sub_nonneg.mpr size) nonneg]

theorem sumLoss_gt_interpolated {s : Finset (Frame X)} (hs : TrianglePartition s)
    (bad : ¬ ThreeColourable s) (n7 : 7 ≤ s.card) (n11 : s.card ≤ 11)
    {d : X → X → ℝ} {r : Frame X} (mn : ∀ T ∈ s, refLoss d r ≤ refLoss d T)
    (loc7 : LocalBounds s d r (potential7 d r) 1 2 (2 / 5))
    (loc11 : LocalBounds s d r (potential11 d r) 2 4 (11 / 20)) :
    2 / 5 + 3 * ((s.card : ℝ) - 7) / 80 < ∑ T ∈ s, refLoss d T := by
  have low : (7 : ℝ) ≤ s.card := by exact_mod_cast n7
  have high : (s.card : ℝ) ≤ 11 := by exact_mod_cast n11
  have h7 := sumLoss_gt hs bad mn loc7
  norm_num at h7
  have h11 := sumLoss_gt11 hs bad mn loc11
  rcases high.lt_or_eq with below | atTop
  · have left := mul_lt_mul_of_pos_left h7 (sub_pos.mpr below)
    have right := mul_le_mul_of_nonneg_left h11.le (sub_nonneg.mpr low)
    nlinarith only [left, right]
  · rw [atTop] at h11 ⊢
    norm_num at h11 ⊢
    exact h11

section Admissible
variable {d : X → X → ℝ} {s : Finset (Frame X)}

theorem admissibleSumLoss_gt_large [Fintype X] (hs : TrianglePartition s)
    (bad : ¬ ThreeColourable s) (n : 11 ≤ s.card) (hd : Admissible d)
    (loc : ∀ r ∈ s, (∀ T ∈ s, refLoss d r ≤ refLoss d T) →
      LocalBounds s d r (potential11 d r) 2 4 (11 / 20)) :
    11 / 20 < ∑ T ∈ s, refLoss d T := by
  have hn : s.Nonempty := Finset.card_pos.mp (by omega)
  obtain ⟨r, hr, mn⟩ := Finset.exists_min_image s (refLoss d) hn
  exact sumLoss_gt_large hs bad n mn (Labels.loss_nonneg hd _ _ _) (loc r hr mn)

theorem minSumLoss_gt_interpolated (hs : TrianglePartition s)
    (bad : ¬ ThreeColourable s) (n7 : 7 ≤ s.card) (n11 : s.card ≤ 11)
    (loc7 : ∀ r ∈ s, (∀ T ∈ s, refLoss d r ≤ refLoss d T) →
      LocalBounds s d r (potential7 d r) 1 2 (2 / 5))
    (loc11 : ∀ r ∈ s, (∀ T ∈ s, refLoss d r ≤ refLoss d T) →
      LocalBounds s d r (potential11 d r) 2 4 (11 / 20)) :
    2 / 5 + 3 * ((s.card : ℝ) - 7) / 80 < ∑ T ∈ s, refLoss d T := by
  have hn : s.Nonempty := Finset.card_pos.mp (by omega)
  obtain ⟨r, hr, mn⟩ := Finset.exists_min_image s (refLoss d) hn
  exact sumLoss_gt_interpolated hs bad n7 n11 mn (loc7 r hr mn) (loc11 r hr mn)

end Admissible

end QuantumNetwork.Potential
