import QuantumNetwork.Certificate
import QuantumNetwork.SharpMatrix
import QuantumNetwork.Bins

namespace QuantumNetwork.Sharp

open Polynomial

private def offDiagonal (e : Edge) : List Edge → List ℤ → Quad
  | f :: es, b :: bs => (mon e f, 2 * b) :: offDiagonal e es bs
  | _, _ => []

/-- Expand a symmetric matrix's packed rows using the given coordinate labels. -/
def expansion : List Edge → SharpMatrix → Quad
  | e :: es, (a :: bs) :: m =>
    (mon e e, a) :: (offDiagonal e es bs ++ expansion es m)
  | _ :: es, [] :: m => expansion es m
  | _, _ => []

private theorem pair_mon (v : Edge → ℝ) (e f : Edge) :
    pair v (mon e f) = v e * v f := by
  unfold mon pair
  split <;> simp [mul_comm]

private theorem eval_offDiagonal (v : Edge → ℝ) (e : Edge) (es : List Edge) (bs : List ℤ) :
    eval (pair v) (offDiagonal e es bs) = 2 * v e * dot bs (es.map v) := by
  induction es generalizing bs with
  | nil => cases bs <;> simp [offDiagonal, dot]
  | cons f es ih =>
    cases bs with
    | nil => simp [offDiagonal, dot]
    | cons b bs =>
      simp [offDiagonal, dot, pair_mon, ih]
      ring

theorem eval_expansion (v : Edge → ℝ) (es : List Edge) (m : SharpMatrix) :
    eval (pair v) (expansion es m) = evalMatrix m (es.map v) := by
  induction es generalizing m with
  | nil =>
    cases m with
    | nil => simp [expansion, evalMatrix]
    | cons row m => cases row <;> simp [expansion, evalMatrix]
  | cons e es ih =>
    cases m with
    | nil => simp [expansion, evalMatrix]
    | cons row m =>
      cases row with
      | nil => simpa [expansion, evalMatrix] using ih m
      | cons a bs =>
        simp only [expansion, eval_cons, eval_add, pair_mon, eval_offDiagonal, ih,
          List.map_cons, evalMatrix]
        ring

theorem eval_neg_of_expansion {X : Type} {d : X → X → ℝ} (f : ℕ → X)
    {es : List Edge} {m : SharpMatrix} {k : ℤ} {p : Quad}
    (hlen : (unit :: es).length = m.length) (hpos : checkPositive m = true)
    (hk : 0 < k) (hred : Bins.closed (smul k p ++ expansion (unit :: es) m) = true) :
    eval (pair (val d f)) p < 0 := by
  let v := val d f
  have hm : 0 < evalMatrix m ((unit :: es).map v) :=
    checkPositive_pos hpos (by simpa using hlen)
      (x := 1) (by simp [v]) one_ne_zero
  have he := Bins.closed_eval (pair v) _ hred
  rw [eval_add, eval_smul, eval_expansion] at he
  have hk' : 0 < (k : ℝ) := by exact_mod_cast hk
  by_contra! hn
  have hnn := mul_nonneg hk'.le hn
  linarith only [hm, he, hnn]

end QuantumNetwork.Sharp
