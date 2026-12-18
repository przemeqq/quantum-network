import QuantumNetwork.Certificate
import QuantumNetwork.MarginCheck
import QuantumNetwork.Potential

/-! Soundness of the base tests used in the verification appendix of `uniform.tex`. -/
namespace QuantumNetwork.Sharp

open Polynomial

variable {X : Type} [Fintype X] {d : X → X → ℝ}

/-- The first three-point quadratic test. The points may coincide. -/
theorem spread_nonneg (hd : Admissible d) (i j k : X) :
    0 ≤ (9 - 4 * (d i j + d i k + d j k)) * d j k - (d i j - d i k)^2 := by
  simpa only [mul_comm (d j k)] using Margin.spread hd i j k

/-- The second three-point quadratic test. The points may coincide. -/
theorem height_nonneg (hd : Admissible d) (i j k : X) :
    0 ≤ 1 - d j k - (d i j + d i k - 1)^2 :=
  Margin.height hd i j k

/-- The base affine and quadratic tests. The triangle deficits and subset slacks
are mass slacks with unit weights on the corresponding indices. -/
inductive BaseTest where
  | affine (a : Factor)
  | quadratic (a : Test)
  | spread (i j k : ℕ)
  | height (i j k : ℕ)

def BaseTest.poly : BaseTest → Quad
  | .affine a => prod [(unit, 1)] a.poly
  | .quadratic a => a.poly
  | .spread i j k => (Margin.Row.spread i j k).poly []
  | .height i j k => (Margin.Row.height i j k).poly []

/-- All base tests are nonnegative under any assignment of the indices to points. -/
theorem BaseTest.valid (hd : Admissible d) (f : ℕ → X) (a : BaseTest) :
    0 ≤ eval (pair (val d f)) a.poly := by
  cases a with
  | affine a =>
    rw [poly, eval_prod]
    simpa using Factor.valid hd f a
  | quadratic a => exact Test.valid hd f a
  | spread i j k =>
    exact Margin.Row.valid hd f (show Margin.Holds (val d f) [] from trivial) (.spread i j k)
  | height i j k =>
    exact Margin.Row.valid hd f (show Margin.Holds (val d f) [] from trivial) (.height i j k)

end QuantumNetwork.Sharp
