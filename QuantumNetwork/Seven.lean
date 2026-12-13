import QuantumNetwork.Core7
import QuantumNetwork.Example
import QuantumNetwork.Witness

/-! A rational three-class witness for the seven-vertex partition.
The first triangle has a repeated class. The total deficit is 11/20. -/
namespace QuantumNetwork.Example
open Tint Slot
local instance : Fintype Slot := ⟨{I,O,S}, by intro i; cases i <;> simp⟩

def bucket (i : Fin 7) : Tint :=
  match i.val with
  | 0 | 1 | 6 => A
  | 3 => B
  | _ => C

noncomputable def delta : Tint → Tint → ℝ
  | A, A | B, B | C, C => 0
  | A, C | C, A => 91/100
  | _, _ => 13/20

noncomputable def seven : Fin 7 → Fin 7 → ℝ := fun i j => delta (bucket i) (bucket j)

private noncomputable def x : Tint → ℝ
  | B => 10
  | _ => -3

private noncomputable def y : Tint → ℝ
  | A => 1
  | B => 0
  | C => -1

private theorem factor (a b : Tint) :
    100 * (1 - 2*delta a b) = x a * x b + 91 * (y a * y b) := by
  cases a <;> cases b <;> norm_num [x, y, delta]

private theorem squareSum (w : Fin 7 → ℝ) :
    (∑ i, w i)^2 = ∑ i, ∑ j, w i * w j := by
  rw [pow_two, Finset.sum_mul]
  simp only [Finset.mul_sum]

private theorem sumSquares (w : Fin 7 → ℝ) :
    100 * ((∑ i, w i)^2 - 2 * form seven w w) =
      (∑ i, w i * x (bucket i))^2 + 91 * (∑ i, w i * y (bucket i))^2 := by
  rw [squareSum w, squareSum (fun i => w i * x (bucket i)),
    squareSum (fun i => w i * y (bucket i))]
  simp only [form, Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  unfold seven
  have E := congrArg (fun z : ℝ => w i * w j * z) (factor (bucket i) (bucket j))
  dsimp only at E
  linarith only [E]

private theorem triangle (a b c : Tint) : delta a c ≤ delta a b + delta b c := by
  cases a <;> cases b <;> cases c <;> norm_num [delta]

set_option maxHeartbeats 800000 in
private theorem ptolemy (a b c e : Tint) :
    delta a b * delta c e ≤ delta a c * delta b e + delta a e * delta b c := by
  cases a <;> cases b <;> cases c <;> cases e <;> norm_num [delta]

theorem sevenFeasible : Admissible seven where
  pos := by
    intro i j
    unfold seven
    cases bucket i <;> cases bucket j <;> norm_num [delta]
  diag := by
    intro i
    unfold seven
    cases bucket i <;> rfl
  sym := by
    intro i j
    unfold seven
    cases bucket i <;> cases bucket j <;> rfl
  tri := fun _ _ _ => triangle _ _ _
  pt := fun _ _ _ _ => ptolemy _ _ _ _
  mass := by
    intro w _
    linarith only [sumSquares w, sq_nonneg (∑ i, w i * x (bucket i)),
      sq_nonneg (∑ i, w i * y (bucket i))]

theorem sevenScore : partitionScore triangles seven = 169/20 := by
  unfold partitionScore triangles
  rw [Finset.sum_insert (by decide), Finset.sum_insert (by decide),
    Finset.sum_insert (by decide), Finset.sum_singleton]
  norm_num [frame, seven, bucket, delta]

theorem sevenLower : 169/20 ≤ partitionKappa triangles := by
  apply le_csSup
  · refine ⟨9*(triangles.card:ℝ)/4, ?_⟩
    rintro _ ⟨d, h, rfl⟩
    have H : 0 ≤ ∑ q ∈ triangles, h.space.loss q :=
      Finset.sum_nonneg fun q _ => h.space.nonneg _ _ _
    simp only [Space.loss, Space.gap, Finset.sum_sub_distrib, Finset.sum_const,
      nsmul_eq_mul, Admissible.space] at H
    unfold partitionScore
    linarith only [H]
  · exact ⟨seven, sevenFeasible, sevenScore⟩

/-- All admissible pseudometrics on the seven vertices obey the matching upper bound. -/
theorem exactSeven : partitionKappa triangles = 169/20 := by
  apply le_antisymm _ sevenLower
  apply csSup_le
  · exact ⟨_, seven, sevenFeasible, rfl⟩
  rintro _ ⟨d, h, rfl⟩
  have H := core7 h (fun i => (⟨i % 7, Nat.mod_lt _ (by decide)⟩ : Fin 7))
  unfold partitionScore triangles
  rw [Finset.sum_insert (by decide), Finset.sum_insert (by decide),
    Finset.sum_insert (by decide), Finset.sum_singleton]
  change (d 0 1 + d 0 2 + d 1 2) + (d 0 3 + d 0 4 + d 3 4) +
      (d 1 3 + d 1 5 + d 3 5) + (d 2 3 + d 2 6 + d 3 6) ≤ 169/20 at H
  simp only [frame, h.sym] at H ⊢
  linarith only [H]

/-- Apply any proposed universal additive gap to the explicit partition. -/
theorem ceiling {c : ℝ} (universal : ∀ (s : Finset (Frame (Fin 7))),
    TrianglePartition s → ¬ThreeColourable s →
    partitionKappa s ≤ 9*(s.card:ℝ)/4 - c) : c ≤ 11/20 := by
  have h := universal triangles partition obstruction
  rw [show triangles.card = 4 by decide] at h
  norm_num at h
  linarith only [sevenLower, h]

end QuantumNetwork.Example
