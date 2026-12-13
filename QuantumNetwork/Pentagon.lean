import QuantumNetwork.Geometry

/-! Transport on an ordered triple (incoming edge, outgoing edge, spare edge).
The outgoing slot is always the incoming slot at the next vertex. -/

namespace QuantumNetwork

inductive Slot | I | O | S deriving DecidableEq
open Slot

def step (z : Bool) : Slot → Slot
  | I => if z then O else S
  | O => I
  | S => if z then S else O

def around (a b c d e : Bool) (i : Slot) : Slot :=
  step e (step d (step c (step b (step a i))))

def bad (a b c d e : Bool) : Bool :=
  let f := around a b c d e
  !(f I == I && f O == O && f S == S)

theorem rotate : ∀ a b c d e : Bool, bad a b c d e = bad b c d e a := by decide

private theorem moves : ∀ a b c d e : Bool, bad a b c d e = true →
    let f := around a b c d e
    (f I ≠ I ∧ f O ≠ O) ∨ (f I ≠ I ∧ f S ≠ S) ∨ (f O ≠ O ∧ f S ≠ S) := by
  decide

abbrev Frame (X : Type) := Slot → X

def frame {X : Type} (x y z : X) : Frame X
  | I => x
  | O => y
  | S => z

namespace Space
variable {X : Type} (g : Space X)

noncomputable def loss (u : Frame X) := g.gap (u O) (u I) (u S)

noncomputable def cost (u v : Frame X) (f : Slot → Slot) :=
  g.d (u I) (v (f I)) + g.d (u O) (v (f O)) + g.d (u S) (v (f S))

theorem hop {x y z r s : X} {a : Bool} (h : g.link y x z r s a) :
    Cheap g.C (g.loss (frame x y z) + g.loss (frame y r s))
      (g.cost (frame x y z) (frame y r s) (step a)) := by
  have t : g.gap r y s = g.gap y r s := (g.turn r y s).trans (g.swap y s r)
  cases a <;> simpa only [cost, loss, frame, step, link, g.diag, add_zero, t,
    Bool.false_eq_true, if_false, if_true] using h

private theorem composeCost (u v w : Frame X) (a : Bool) (f : Slot → Slot) :
    g.cost u w (fun i => f (step a i)) ≤ g.cost u v (step a) + g.cost v w f := by
  have p := g.tri (u I) (v (step a I)) (w (f (step a I)))
  have q := g.tri (u O) (v (step a O)) (w (f (step a O)))
  have r := g.tri (u S) (v (step a S)) (w (f (step a S)))
  cases a <;> simp only [cost, step, Bool.false_eq_true, if_false, if_true] at * <;>
    linarith only [p, q, r]

private theorem moved (u : Frame X) (i j : Slot) (h : j ≠ i) :
    19/28*g.C - 9/2*g.loss u ≤ g.d (u i) (u j) := by
  have p := g.side (u O) (u I) (u S)
  have q := g.side (u I) (u S) (u O)
  have r := g.side (u S) (u O) (u I)
  rw [← g.turn (u O) (u I) (u S)] at q
  rw [g.turn (u S) (u O) (u I)] at r
  unfold loss
  cases i <;> cases j <;> first | exact (h rfl).elim | assumption | rw [g.sym]; assumption

private theorem travel (u v w x y : Frame X) {a b c d e : Bool}
    (hb : bad a b c d e = true) :
    19/14*g.C - 9*g.loss u ≤ g.cost u v (step a) + g.cost v w (step b) +
      g.cost w x (step c) + g.cost x y (step d) + g.cost y u (step e) := by
  let f := around a b c d e
  have lower : 19/14*g.C - 9*g.loss u ≤ g.cost u u f := by
    unfold cost
    rcases moves a b c d e hb with ⟨i,j⟩ | ⟨i,j⟩ | ⟨i,j⟩
    · linarith only [g.moved u I (f I) i, g.moved u O (f O) j, g.pos (u S) (u (f S))]
    · linarith only [g.moved u I (f I) i, g.moved u S (f S) j, g.pos (u O) (u (f O))]
    · linarith only [g.moved u O (f O) i, g.moved u S (f S) j, g.pos (u I) (u (f I))]
  have p := g.composeCost u v u a (fun i => step e (step d (step c (step b i))))
  have q := g.composeCost v w u b (fun i => step e (step d (step c i)))
  have r := g.composeCost w x u c (fun i => step e (step d i))
  have s := g.composeCost x y u d (step e)
  unfold f around at lower
  linarith only [lower, p, q, r, s]

/- A large transport forces a loss at *every* vertex by cyclic rotation.
This leaves less budget for any adjacent pair, improving the next estimate. -/
set_option maxHeartbeats 900000 in
private theorem pentagonLoss {C a b c d e p q r s t H : ℝ}
    (na : 0 ≤ a) (nb : 0 ≤ b) (nc : 0 ≤ c) (nd : 0 ≤ d) (ne : 0 ≤ e)
    (hp : Cheap C (a+b) p) (hq : Cheap C (b+c) q) (hr : Cheap C (c+d) r)
    (hs : Cheap C (d+e) s) (ht : Cheap C (e+a) t)
    (total : H = p+q+r+s+t)
    (fa : 19/14*C - 9*a ≤ H) (fb : 19/14*C - 9*b ≤ H)
    (fc : 19/14*C - 9*c ≤ H) (fd : 19/14*C - 9*d ≤ H)
    (fe : 19/14*C - 9*e ≤ H) : 41/200*C ≤ a+b+c+d+e := by
  by_contra! small
  have cap (u k : ℝ) (localCost : ∀ {D h}, Cheap C D h → D ≤ u*C → h ≤ k*D)
      (ab : a+b ≤ u*C) (bc : b+c ≤ u*C) (cd : c+d ≤ u*C)
      (de : d+e ≤ u*C) (ea : e+a ≤ u*C) : H ≤ 2*k*(a+b+c+d+e) := by
    linarith only [total, localCost hp ab, localCost hq bc, localCost hr cd,
      localCost hs de, localCost ht ea]
  have h₀ := cap (41/200) (16/5) Cheap.at205
    (by linarith) (by linarith) (by linarith) (by linarith) (by linarith)
  have h₁ := cap (19/100) (29/10) Cheap.at190
    (by linarith) (by linarith) (by linarith) (by linarith) (by linarith)
  have h₂ := cap (2/11) (14/5) Cheap.atTwoElevenths
    (by linarith) (by linarith) (by linarith) (by linarith) (by linarith)
  have h₃ := cap (18/125) (5/2) Cheap.at144
    (by linarith) (by linarith) (by linarith) (by linarith) (by linarith)
  have h₄ := cap (1/8) (12/5) Cheap.at125
    (by linarith) (by linarith) (by linarith) (by linarith) (by linarith)
  linarith only [small, h₄, fa, fb, fc, fd, fe, na, nb, nc, nd, ne]

theorem pentagon {u v w x y : Frame X} {a b c d e : Bool}
    (hp : Cheap g.C (g.loss u + g.loss v) (g.cost u v (step a)))
    (hq : Cheap g.C (g.loss v + g.loss w) (g.cost v w (step b)))
    (hr : Cheap g.C (g.loss w + g.loss x) (g.cost w x (step c)))
    (hs : Cheap g.C (g.loss x + g.loss y) (g.cost x y (step d)))
    (ht : Cheap g.C (g.loss y + g.loss u) (g.cost y u (step e)))
    (hb : bad a b c d e = true) :
    41/200*g.C ≤ g.loss u + g.loss v + g.loss w + g.loss x + g.loss y := by
  have na (z : Frame X) : 0 ≤ g.loss z := g.nonneg _ _ _
  have f1 := g.travel u v w x y hb
  rw [rotate] at hb
  have f2 := g.travel v w x y u hb
  rw [rotate] at hb
  have f3 := g.travel w x y u v hb
  rw [rotate] at hb
  have f4 := g.travel x y u v w hb
  rw [rotate] at hb
  have f5 := g.travel y u v w x hb
  refine pentagonLoss (na u) (na v) (na w) (na x) (na y) hp hq hr hs ht rfl f1 ?_ ?_ ?_ ?_
  · linarith only [f2]
  · linarith only [f3]
  · linarith only [f4]
  · linarith only [f5]

end Space
end QuantumNetwork
