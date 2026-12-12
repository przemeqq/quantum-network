import QuantumNetwork.Mass

/-! Exact three-point witness. Its quadratic mass inequality follows from a
rank-two positive semidefinite factorization, even for signed weights. -/

namespace QuantumNetwork

inductive Tint | A | B | C
open Tint

def colour (i : Lab) : Tint :=
  match i.val with
  | 0 | 8 | 10 | 11 | 13 | 14 => A
  | 1 | 5 | 6 | 12 => B
  | _ => C

noncomputable def delta : Tint → Tint → ℝ
  | A, A | B, B | C, C => 0
  | A, C | C, A => 8/9
  | _, _ => 2/3

noncomputable def witness : Dist := fun i j => delta (colour i) (colour j)

private noncomputable def x : Tint → ℝ
  | B => 3
  | _ => -1

private noncomputable def y : Tint → ℝ
  | A => 1
  | B => 0
  | C => -1

private theorem factor (a b : Tint) :
    9 * (1 - 2*delta a b) = x a * x b + 8 * (y a * y b) := by
  cases a <;> cases b <;> norm_num [x, y, delta]

private theorem squareSum (w : Weights) :
    (∑ i, w i)^2 = ∑ i, ∑ j, w i * w j := by
  rw [pow_two, Finset.sum_mul]
  simp only [Finset.mul_sum]

private theorem sumSquares (w : Weights) :
    9 * ((∑ i, w i)^2 - 2 * form witness w w) =
      (∑ i, w i * x (colour i))^2 + 8 * (∑ i, w i * y (colour i))^2 := by
  rw [squareSum w, squareSum (fun i => w i * x (colour i)),
    squareSum (fun i => w i * y (colour i))]
  simp only [form, Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  unfold witness
  have E := congrArg (fun z : ℝ => w i * w j * z) (factor (colour i) (colour j))
  dsimp only at E
  linarith only [E]

private theorem triangle (a b c : Tint) : delta a c ≤ delta a b + delta b c := by
  cases a <;> cases b <;> cases c <;> norm_num [delta]

set_option maxHeartbeats 800000 in
private theorem ptolemy (a b c e : Tint) :
    delta a b * delta c e ≤ delta a c * delta b e + delta a e * delta b c := by
  cases a <;> cases b <;> cases c <;> cases e <;> norm_num [delta]

theorem feasible : Admissible witness where
  pos := by
    intro i j
    unfold witness
    cases colour i <;> cases colour j <;> norm_num [delta]
  diag := by
    intro i
    unfold witness
    cases colour i <;> rfl
  sym := by
    intro i j
    unfold witness
    cases colour i <;> cases colour j <;> rfl
  tri := fun _ _ _ => triangle _ _ _
  pt := fun _ _ _ _ => ptolemy _ _ _ _
  mass := by
    intro w _
    linarith only [sumSquares w, sq_nonneg (∑ i, w i * x (colour i)),
      sq_nonneg (∑ i, w i * y (colour i))]

theorem witnessScore : score witness id = 64/3 := by
  norm_num [score, witness, colour, delta]

end QuantumNetwork
