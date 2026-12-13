import QuantumNetwork.Polynomial

/-! A fixed-depth accumulator for the 136 monomials of six-slot tests.
Hash collisions can make the check fail but cannot give a false positive.
Only identical monomials are combined. -/
namespace QuantumNetwork.Polynomial

inductive Bins where
  | leaf (q : Quad)
  | node (left right : Bins)

namespace Bins

def init : ℕ → Bins
  | 0 => leaf []
  | n+1 => let t := init n; node t t

def add (a : Mono × ℤ) : Bins → ℕ → Bins
  | leaf q, _ => leaf (insertTerm a q)
  | node l r, k => if k % 2 = 0 then node (add a l (k/2)) r else node l (add a r (k/2))

def zero : Bins → Bool
  | leaf q => q.all fun x => x.2 == 0
  | node l r => l.zero && r.zero

def idx (e : Edge) := (e.2-1)*(e.2-2)/2 + e.1

def insert (t : Bins) (a : Mono × ℤ) := add a t (16*idx a.1.1 + idx a.1.2)
def closed (s : Quad) := (s.foldl insert (init 8)).zero

noncomputable def value (v : Mono → ℝ) : Bins → ℝ
  | leaf q => eval v q
  | node l r => value v l + value v r

variable (v : Mono → ℝ)

theorem init_value (n : ℕ) : value v (init n) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp [init, value, ih]

theorem add_value (a : Mono × ℤ) (t : Bins) (k : ℕ) :
    value v (add a t k) = (a.2:ℝ) * v a.1 + value v t := by
  induction t generalizing k with
  | leaf q =>
    rw [add, value, value]
    cases q with
    | nil => rfl
    | cons b s =>
      simp only [insertTerm]
      split
      · rename_i h
        rw [eval_cons, eval_cons, h, Int.cast_add]
        ring
      · rfl
  | node l r il ir =>
    rw [add]
    split <;> simp only [value, il, ir] <;> ring

theorem zero_value (t : Bins) (h : zero t = true) : value v t = 0 := by
  induction t with
  | leaf q =>
    rw [value]
    rw [zero] at h
    induction q with
    | nil => rfl
    | cons a t ih =>
      simp only [List.all_cons, Bool.and_eq_true, beq_iff_eq] at h
      rw [eval_cons, h.1, ih h.2]
      simp
  | node l r il ir =>
    rw [zero, Bool.and_eq_true] at h
    rw [value, il h.1, ir h.2, zero_add]

theorem closed_eval (s : Quad) (h : closed s = true) : eval v s = 0 := by
  have step (l : Quad) (t : Bins) :
      value v (l.foldl insert t) = eval v l + value v t := by
    induction l generalizing t with
    | nil => simp
    | cons a l ih =>
      rw [List.foldl_cons, ih, insert, add_value, eval_cons]
      ring
  have z := zero_value v _ h
  rwa [step, init_value, add_zero] at z

end Bins
end QuantumNetwork.Polynomial
