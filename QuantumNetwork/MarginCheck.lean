import QuantumNetwork.Certificate
import QuantumNetwork.Bins

/-! A certificate uses distance constraints, comparisons in the current
branch, or the negation of the claimed lower bound. All weights are natural.
The arithmetic checker reduces a closed polynomial identity in the kernel. -/
namespace QuantumNetwork.Polynomial.Margin

variable {X : Type} [Fintype X] {d : X → X → ℝ} (h : Admissible d)

include h in
theorem spread (i j k : X) :
    0 ≤ d j k * (9 - 4 * (d i j + d i k + d j k)) - (d i j - d i k)^2 := by
  have t := h.tri i j k
  have u := h.tri i k j
  rw [h.sym k j] at u
  rcases (h.pos j k).eq_or_lt with z|z
  · have eq : d i j = d i k := by linarith
    simp [← z, eq]
  have p := h.space.mass i j k i i (2*d j k)
    (2*d j k + (d i j-d i k)) (2*d j k - (d i j-d i k)) 0 0
    (by linarith) (by linarith) (by linarith) le_rfl le_rfl
  simp only [Admissible.space, mul_zero, zero_mul, add_zero, mul_one] at p
  apply nonneg_of_mul_nonneg_right _ z
  linarith only [p]

include h in
theorem height (i j k : X) :
    0 ≤ (1-d j k) - (d i j+d i k-1)^2 := by
  rcases le_total 1 (d i j + d i k) with high|low
  · have p := h.space.mass i j k i i (2*(d i j+d i k-1)) 1 1 0 0
      (by linarith) (by norm_num) (by norm_num) le_rfl le_rfl
    simp only [Admissible.space, mul_zero, zero_mul, add_zero, mul_one] at p
    linarith only [p]
  · have p := h.tri j i k
    rw [h.sym j i] at p
    linarith only [p, mul_nonneg (add_nonneg (h.pos i j) (h.pos i k)) (sub_nonneg.mpr low)]

inductive Atom where
  | basic (a : Factor)
  | given (i : ℕ)

inductive Row where
  | product (a b : Atom)
  | ptolemy (a b c e : ℕ)
  | sq (l : Lin)
  | spread (a b c : ℕ)
  | height (a b c : ℕ)

abbrev Table := List (ℕ × Row)
abbrev Assumptions := List Lin

def Atom.lin (ctx : Assumptions) : Atom → Lin
  | .basic a => a.poly
  | .given i => ctx.getD i []

def Row.poly (ctx : Assumptions) : Row → Quad
  | .product a b => prod (a.lin ctx) (b.lin ctx)
  | .ptolemy a b c e => (Test.pt a b c e).poly
  | .sq l => prod l l
  | .spread i j k =>
    let l := [(edge i j, (1:ℤ)),(edge i k,-1)]
    prod [(edge j k,1)] [(unit,9),(edge i j,-4),(edge i k,-4),(edge j k,-4)] ++
      smul (-1) (prod l l)
  | .height i j k =>
    let l := [(edge i j, (1:ℤ)),(edge i k,1),(unit,-1)]
    prod [(unit,1)] [(unit,1),(edge j k,-1)] ++ smul (-1) (prod l l)

def total (ctx : Assumptions) (s : Table) : Quad :=
  s.flatMap fun a => smul a.1 (a.2.poly ctx)

def check (ctx : Assumptions) (s : Table) (k : ℕ) : Bool :=
  Bins.closed (total ctx s ++ smul k (prod [(unit,1)] (ctx.getD 0 [])))

def Holds (v : Edge → ℝ) : Assumptions → Prop
  | [] => True
  | l::t => 0 ≤ eval v l ∧ Holds v t

theorem Holds.get {v : Edge → ℝ} {ctx : Assumptions} (hs : Holds v ctx) (i : ℕ) :
    0 ≤ eval v (ctx.getD i []) := by
  induction ctx generalizing i with
  | nil => cases i <;> exact le_rfl
  | cons a t ih =>
    rw [Holds] at hs
    cases i with
    | zero => exact hs.1
    | succ i => exact ih hs.2 i

variable (f : ℕ → X) {ctx : Assumptions} (hs : Holds (val d f) ctx)
include h hs

theorem Atom.valid (a : Atom) : 0 ≤ eval (val d f) (a.lin ctx) := by
  cases a with
  | basic a => exact Factor.valid h f a
  | given i => exact hs.get i

theorem Row.valid (a : Row) : 0 ≤ eval (pair (val d f)) (a.poly ctx) := by
  cases a with
  | product a b =>
    rw [poly, eval_prod]
    exact mul_nonneg (Atom.valid h f hs a) (Atom.valid h f hs b)
  | ptolemy a b c e => exact Test.valid h f (.pt a b c e)
  | sq l => rw [poly, eval_prod]; exact mul_self_nonneg _
  | spread i j k =>
    simp [poly, eval_add, eval_smul, eval_prod, val_edge h]
    linarith only [Margin.spread h (f i) (f j) (f k)]
  | height i j k =>
    simp [poly, eval_add, eval_smul, eval_prod, val_edge h]
    linarith only [Margin.height h (f i) (f j) (f k)]

theorem contradiction (s : Table) (k : ℕ) (hk : 0 < k)
    (ok : check ctx s k = true) (pos : 0 < eval (val d f) (ctx.getD 0 [])) : False := by
  have tot : 0 ≤ eval (pair (val d f)) (total ctx s) := by
    rw [total, eval_flat]
    apply List.sum_nonneg
    intro x hx
    obtain ⟨a, _, rfl⟩ := List.mem_map.mp hx
    rw [eval_smul, Int.cast_natCast]
    exact mul_nonneg (Nat.cast_nonneg _) (Row.valid h f hs _)
  have e := Bins.closed_eval (pair (val d f)) _ ok
  rw [eval_add, eval_smul, eval_prod, Int.cast_natCast] at e
  have o : eval (val d f) [(unit,1)] = 1 := by simp
  rw [o, one_mul] at e
  have r := mul_pos (show (0:ℝ) < k by exact_mod_cast hk) pos
  linarith only [e, tot, r]

end QuantumNetwork.Polynomial.Margin
