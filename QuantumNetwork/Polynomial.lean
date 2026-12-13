import QuantumNetwork.Mass

/-! A small reflection procedure for quadratic inequalities.
The sorting key only affects performance. Cancellation checks the full monomial. -/
namespace QuantumNetwork.Polynomial

abbrev Edge := ℕ × ℕ
abbrev Lin := List (Edge × ℤ)
abbrev Mono := Edge × Edge
abbrev Quad := List (Mono × ℤ)
abbrev Points := List ℕ

def unit : Edge := (0,0)
def edge (i j : ℕ) : Edge :=
  if i ≤ j then (i+1,j+1) else (j+1,i+1)
def key (a : Edge) := 16*a.1+a.2
def mon (a b : Edge) : Mono := if key a ≤ key b then (a,b) else (b,a)

def smul {α : Type} (k : ℤ) (p : List (α × ℤ)) := p.map fun u => (u.1,k*u.2)

def prod (p q : Lin) : Quad :=
  p.flatMap fun a => q.map fun b => (mon a.1 b.1,a.2*b.2)

def insertTerm (a : Mono × ℤ) : Quad → Quad
  | [] => [a]
  | b::s => if a.1 = b.1 then (a.1,a.2+b.2)::s else a::b::s

def code (a : Mono × ℤ) := 256*key a.1.1 + key a.1.2

/-- Stable radix passes are structurally recursive, so the kernel can
check a concrete identity by reduction without an external evaluator. -/
def bit (k : ℕ) (u : Mono × ℤ) := decide ((code u / 2^k) % 2 = 0)

def radix : ℕ → Quad → Quad
  | 0, l => l
  | k+1, l =>
    let t := radix k l
    t.filter (bit k) ++ t.filter (fun u => !(bit k u))

def reduce (p : Quad) : Quad :=
  ((radix 16 p).foldr insertTerm []).filter (fun x => decide (x.2 ≠ 0))

noncomputable def eval {α : Type} (v : α → ℝ) (p : List (α × ℤ)) : ℝ :=
  (p.map fun a => (a.2 : ℝ) * v a.1).sum

noncomputable def pair (v : Edge → ℝ) (m : Mono) := v m.1 * v m.2

variable {α : Type} (v : α → ℝ) (p q : List (α × ℤ))

@[simp] theorem eval_nil : eval v [] = 0 := rfl
@[simp] theorem eval_cons (a : α × ℤ) :
    eval v (a::p) = a.2 * v a.1 + eval v p := rfl

theorem eval_add : eval v (p++q) = eval v p + eval v q := by
  simp [eval]

theorem eval_smul (k : ℤ) : eval v (smul k p) = (k:ℝ) * eval v p := by
  induction p with
  | nil => simp [smul]
  | cons a t ih => simp only [smul, List.map_cons, eval_cons, Int.cast_mul] at *
                   rw [ih]; ring

theorem eval_flat {β : Type} (f : β → List (α × ℤ)) (l : List β) :
    eval v (l.flatMap f) = (l.map fun x => eval v (f x)).sum := by
  induction l with
  | nil => simp
  | cons a t ih => simp [eval_add, ih]

theorem eval_prod (x : Edge → ℝ) (a b : Lin) :
    eval (pair x) (prod a b) = eval x a * eval x b := by
  have one (u : Edge × ℤ) (l : Lin) :
      eval (pair x) (l.map fun w => (mon u.1 w.1,u.2*w.2)) =
        (u.2:ℝ) * x u.1 * eval x l := by
    induction l with
    | nil => simp
    | cons h t ih =>
      simp only [List.map_cons, eval_cons, ih, Int.cast_mul]
      unfold pair mon
      split <;> ring
  induction a with
  | nil => simp [prod]
  | cons h t ih =>
    unfold prod at *
    rw [List.flatMap_cons, eval_add, one, ih, eval_cons]
    ring

theorem eval_reduce (x : Mono → ℝ) (l : Quad) : eval x (reduce l) = eval x l := by
  have ins (a : Mono × ℤ) (s : Quad) :
      eval x (insertTerm a s) = (a.2:ℝ)*x a.1 + eval x s := by
    cases s with
    | nil => rfl
    | cons b t =>
      simp only [insertTerm]
      split
      · rename_i h
        rw [eval_cons, eval_cons, h, Int.cast_add]
        ring
      · rfl
  have combine (s : Quad) : eval x (s.foldr insertTerm []) = eval x s := by
    induction s with
    | nil => rfl
    | cons a t ih => rw [List.foldr_cons, ins, ih, eval_cons]
  have zeros (s : Quad) :
      eval x (s.filter fun u => decide (u.2 ≠ 0)) = eval x s := by
    induction s with
    | nil => rfl
    | cons a t ih =>
      rw [List.filter_cons]
      split
      · rw [eval_cons, ih, eval_cons]
      · rename_i h
        simp at h
        rw [ih, eval_cons, h]
        simp
  unfold reduce
  rw [zeros, combine]
  have pass (k : ℕ) (t : Quad) :
      eval x (t.filter (bit k)) + eval x (t.filter (fun u => !(bit k u))) = eval x t := by
    induction t with
    | nil => simp
    | cons a t ih =>
      cases e : bit k a <;> simp only [List.filter_cons, e, Bool.not_true, Bool.not_false,
        Bool.false_eq_true, if_false, if_true, eval_cons] <;> linarith only [ih]
  have ok (k : ℕ) : eval x (radix k l) = eval x l := by
    induction k with
    | zero => rfl
    | succ k ih =>
      simp only [radix, eval_add]
      rw [pass, ih]
  exact ok 16

end QuantumNetwork.Polynomial
