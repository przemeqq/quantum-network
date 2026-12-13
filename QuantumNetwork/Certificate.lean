import QuantumNetwork.Gap
import QuantumNetwork.Polynomial

/-! Quadratic certificates using nonnegative distances, triangle slacks,
mass slacks, and the Ptolemy inequalities. Locations may coincide. -/
namespace QuantumNetwork.Polynomial
open Classical

abbrev Weights := List (ℕ × ℕ)

def row (i : ℕ) (s : Weights) : Lin := s.map fun a => (edge i a.1, (a.2:ℤ))

def upper : Weights → Lin
  | [] => []
  | a::s => smul a.2 (row a.1 s) ++ upper s

def weight (s : Weights) : ℕ := (s.map Prod.snd).sum

def slack (s : Weights) : Lin :=
  (unit, (weight s:ℤ)^2) :: smul (-4) (upper s)

variable {X : Type} [Fintype X] {d : X → X → ℝ} (h : Admissible d) (f : ℕ → X)

noncomputable def val (d : X → X → ℝ) (f : ℕ → X) (e : Edge) : ℝ :=
  if e.1 = 0 then 1 else d (f (e.1-1)) (f (e.2-1))

omit [Fintype X] in
@[simp] theorem val_unit : val d f unit = 1 := rfl
include h in
@[simp] theorem val_edge (a b : ℕ) : val d f (edge a b) = d (f a) (f b) := by
  unfold edge
  split <;> simp [val, h.sym]

noncomputable def vector (f : ℕ → X) : Weights → X → ℝ
  | [] => 0
  | a::s => atom (f a.1) a.2 + vector f s

omit [Fintype X] in
private theorem vpos (s : Weights) (x : X) : 0 ≤ vector f s x := by
  induction s with
  | nil => exact le_rfl
  | cons a t ih => exact add_nonneg (atom_pos (Nat.cast_nonneg _) _ _) ih

private theorem vsum (s : Weights) : ∑ x, vector f s x = (weight s:ℝ) := by
  induction s with
  | nil => simp [vector, weight]
  | cons a t ih =>
    rw [vector, Pi.add_def, Finset.sum_add_distrib, atom_sum, ih]
    simp [weight]

include h

private theorem formRow (i k : ℕ) (s : Weights) :
    form d (atom (f i) k) (vector f s) = (k:ℝ) * eval (val d f) (row i s) ∧
    form d (vector f s) (atom (f i) k) = (k:ℝ) * eval (val d f) (row i s) := by
  induction s with
  | nil => simp [form, vector, row]
  | cons a t ih =>
    rw [vector, addRight, addLeft, ih.1, ih.2, atom_form, atom_form, h.sym (f a.1) (f i)]
    unfold row
    rw [List.map_cons, eval_cons, val_edge h]
    push_cast
    constructor <;> ring

private theorem square (s : Weights) :
    form d (vector f s) (vector f s) = 2 * eval (val d f) (upper s) := by
  induction s with
  | nil => simp [form, vector, upper]
  | cons a t ih =>
    have u := formRow h f a.1 a.2 t
    rw [vector, addRight, addLeft, addLeft, atom_form, h.diag, u.1, u.2, ih, upper,
      eval_add, eval_smul]
    push_cast
    ring

theorem slack_nonneg (s : Weights) : 0 ≤ eval (val d f) (slack s) := by
  have b := h.mass (vector f s) (vpos f s)
  rw [square h, vsum] at b
  rw [slack, eval_cons, eval_smul, val_unit]
  push_cast
  linarith only [b]

inductive Factor where
  | one
  | dist (a b : ℕ)
  | cap (a b : ℕ)
  | tri (a b c : ℕ)
  | mass (w : Weights)

def Factor.poly : Factor → Lin
  | .one => [(unit,1)]
  | .dist i j => [(edge i j,1)]
  | .cap i j => [(unit,1),(edge i j,-1)]
  | .tri i j k => [(edge i j,1),(edge j k,1),(edge i k,-1)]
  | .mass w => slack w

theorem Factor.valid (a : Factor) : 0 ≤ eval (val d f) a.poly := by
  cases a with
  | one => simp [poly]
  | dist i j => simpa [poly, val_edge h] using h.pos (f i) (f j)
  | cap i j =>
    have cap := h.space.mass (f i) (f j) (f i) (f i) (f i) 1 1 0 0 0
      (by norm_num) (by norm_num) le_rfl le_rfl le_rfl
    simp [poly, val_edge h]
    simp [Admissible.space] at cap
    linarith only [cap]
  | tri i j k =>
    simp [poly, val_edge h]
    linarith only [h.tri (f i) (f j) (f k)]
  | mass w => exact slack_nonneg h f w

inductive Test where
  | mul (a b : Factor)
  | pt (a b c e : ℕ)

def Test.poly : Test → Quad
  | .mul a b => prod a.poly b.poly
  | .pt a b c e => [(mon (edge a c) (edge b e),1),
                     (mon (edge a e) (edge b c),1),
                     (mon (edge a b) (edge c e),-1)]

omit h in
theorem pair_mon (v : Edge → ℝ) (a b : Edge) : pair v (mon a b) = v a * v b := by
  unfold pair mon
  split <;> simp [mul_comm]

theorem Test.valid (a : Test) : 0 ≤ eval (pair (val d f)) a.poly := by
  cases a with
  | mul a b =>
    rw [poly, eval_prod]
    exact mul_nonneg (Factor.valid h f a) (Factor.valid h f b)
  | pt a b c e =>
    simp [poly, pair_mon, val_edge h]
    linarith only [h.pt (f a) (f b) (f c) (f e)]

abbrev Cert := List (ℕ × Test)
def expand (s : Cert) : Quad := s.flatMap fun a => smul a.1 a.2.poly

theorem valid (s : Cert) : 0 ≤ eval (pair (val d f)) (expand s) := by
  rw [expand, eval_flat]
  apply List.sum_nonneg
  intro x hx
  obtain ⟨a, _, rfl⟩ := List.mem_map.mp hx
  rw [eval_smul, Int.cast_natCast]
  exact mul_nonneg (Nat.cast_nonneg _) (Test.valid h f _)

def move (p : Points) (a : Edge) : Edge :=
  if a.1 = 0 then unit else edge (p.getD (a.1-1) 0) (p.getD (a.2-1) 0)

def translate (p : Points) (l : Quad) : Quad :=
  l.map fun u => (mon (move p u.1.1) (move p u.1.2),u.2)

private theorem val_move (p : Points) (a : Edge) :
    val d f (move p a) = val d (fun i => f (p.getD i 0)) a := by
  unfold move
  split
  · rename_i eq
    rw [val_unit]
    simp [val, eq]
  · rename_i ne
    rw [val_edge h]
    simp [val, ne]

theorem eval_translate (p : Points) (l : Quad) :
    eval (pair (val d f)) (translate p l) =
    eval (pair (val d (fun i => f (p.getD i 0)))) l := by
  induction l with
  | nil => rfl
  | cons a t ih =>
    unfold translate at *
    rw [List.map_cons, eval_cons, ih, eval_cons, pair_mon, val_move h, val_move h]
    rfl

def check (gs : List Points) (s : Cert) (target : Quad) : Quad :=
  let q := reduce (expand s)
  reduce ((gs.flatMap fun p => translate p q) ++ smul (-1) target)

theorem certified (gs : List Points) (s : Cert) (target : Quad)
    (ok : check gs s target = []) : 0 ≤ eval (pair (val d f)) target := by
  let v := pair (val d f)
  have e : eval v (check gs s target) = 0 := by rw [ok]; rfl
  unfold check at e
  rw [eval_reduce, eval_add, eval_flat, eval_smul] at e
  have n : 0 ≤ (gs.map fun p => eval v (translate p (reduce (expand s)))).sum := by
    apply List.sum_nonneg
    intro x hx
    obtain ⟨p, _, rfl⟩ := List.mem_map.mp hx
    unfold v
    rw [eval_translate h, eval_reduce]
    exact valid h _ _
  push_cast at e
  change 0 ≤ eval v target
  linarith only [e, n]

/-- For larger tables, validate a sum of relabellings in several batches.
No assumption on the maps is required for preservation of nonnegativity. -/
def batch (gs : List Points) (q : Quad) : Quad :=
  reduce (gs.flatMap fun p => translate p q)

def unpack (xs : List (ℕ × ℤ)) : Quad :=
  xs.map fun u => (((u.1/4096, u.1/256%16), (u.1/16%16, u.1%16)),u.2)

omit h in
theorem batch_valid {d : X → X → ℝ} (gs : List Points) (q : Quad)
    (hq : ∀ f : ℕ → X, 0 ≤ eval (pair (val d f)) q) (hd : Admissible d) (f : ℕ → X) :
    0 ≤ eval (pair (val d f)) (batch gs q) := by
  rw [batch, eval_reduce, eval_flat]
  apply List.sum_nonneg
  intro x hx
  obtain ⟨p, _, rfl⟩ := List.mem_map.mp hx
  rw [eval_translate hd]
  exact hq _

end QuantumNetwork.Polynomial
