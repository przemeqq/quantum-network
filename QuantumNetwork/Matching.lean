import QuantumNetwork.LocalBounds

/-! A least-cost labelling of a triple, and cancellation at one conflict.
The slot labels are independent for each triple. -/
namespace QuantumNetwork.Labels
open Slot

def rainbow (i j k : Slot) : Prop := i ≠ j ∧ i ≠ k ∧ j ≠ k
instance (i j k : Slot) : Decidable (rainbow i j k) := by unfold rainbow; infer_instance

theorem rainbow.turn {i j k : Slot} (p : rainbow i j k) : rainbow j k i :=
  ⟨p.2.2, p.1.symm, p.2.1.symm⟩

theorem rainbow.swap {i j k : Slot} (p : rainbow i j k) : rainbow i k j :=
  ⟨p.2.1,p.1,p.2.2.symm⟩

private theorem covers {i j k : Slot} (p : rainbow i j k) (v : Slot) :
    v = i ∨ v = j ∨ v = k := by
  revert p
  cases i <;> cases j <;> cases k <;> cases v <;> decide

private theorem third {i j : Slot} (ne : i ≠ j) : ∃ k, rainbow i j k := by
  cases i <;> cases j <;> first | contradiction | exact ⟨I, by decide⟩ | exact ⟨O, by decide⟩ | exact ⟨S, by decide⟩

variable {X : Type} {d : X → X → ℝ} {r : Frame X} {x y z : X} {i j k : Slot}

noncomputable def refLoss (d : X → X → ℝ) (r : Frame X) := loss d (r I) (r O) (r S)

def Best (d : X → X → ℝ) (r : Frame X) (x y z : X) (i j k : Slot) : Prop :=
  ∀ a b c, rainbow a b c →
    d (r i) x + d (r j) y + d (r k) z ≤ d (r a) x + d (r b) y + d (r c) z

theorem Best.swap (b : Best d r x y z i j k) : Best d r x z y i k j := by
  intro u v w p
  linarith only [b _ _ _ p.swap]

theorem Best.turn (b : Best d r x y z i j k) : Best d r y z x j k i := by
  intro u v w p
  linarith only [b _ _ _ p.turn.turn]

private theorem chooseBest (d : X → X → ℝ) (r : Frame X) (x y z : X) :
    ∃ i j k, rainbow i j k ∧ Best d r x y z i j k := by
  let t : Finset (Slot × Slot × Slot) :=
    {(I,O,S),(I,S,O),(O,I,S),(O,S,I),(S,I,O),(S,O,I)}
  have mem (a b c : Slot) : (a,b,c) ∈ t ↔ rainbow a b c := by
    cases a <;> cases b <;> cases c <;> decide
  obtain ⟨⟨a,b,c⟩,h,g⟩ := Finset.exists_min_image t
    (fun p => d (r p.1) x + d (r p.2.1) y + d (r p.2.2) z)
    ⟨(I,O,S),(mem I O S).2 (by decide)⟩
  exact ⟨a,b,c,(mem _ _ _).1 h,fun u v w p => g _ ((mem u v w).2 p)⟩

def Paid (d : X → X → ℝ) (r : Frame X) (D : ℝ) (x : X) (i : Slot) : Prop :=
  ∀ j k, rainbow i j k →
    11/80 ≤ D + 3/2 * refLoss d r +
      21/100 * (d (r j) x - d (r i) x) + (d (r i) (r k) - d (r j) (r k))/16 ∧
    3/20 ≤ D + 5/2 * refLoss d r +
      1/4 * (d (r j) x - d (r i) x) + (d (r i) (r k) - d (r j) (r k))/16

theorem conflict {D E : ℝ} (a : Paid d r D x i) (b : Paid d r E x j) (ne : i ≠ j) :
    11/40 ≤ D + E + 3 * refLoss d r ∧ 3/10 ≤ D + E + 5 * refLoss d r := by
  obtain ⟨k,p⟩ := third ne
  obtain ⟨a1,a2⟩ := a _ _ p
  obtain ⟨b1,b2⟩ := b _ _ p.turn.swap
  constructor
  · linarith only [a1,b1]
  · linarith only [a2,b2]

variable [Fintype X] (h : Admissible d)
include h

theorem loss_nonneg (x y z : X) : 0 ≤ loss d x y z :=
  by simpa [Space.gap, Admissible.space, loss] using h.space.nonneg x y z

theorem turn_loss (x y z : X) : loss d x y z = loss d y z x :=
  by simpa [Space.gap, Admissible.space, loss] using h.space.turn x y z

private theorem permuted (r : Frame X) (p : rainbow i j k) :
    loss d (r i) (r j) (r k) = refLoss d r := by
  cases i <;> cases j <;> cases k <;> first
    | exact absurd p (by decide)
    | simp only [refLoss, loss, h.sym] <;> ring

private theorem price (p : rainbow i j k) (s : refLoss d r ≤ loss d x y z)
    (b : Best d r x y z i j k) : Paid d r (loss d x y z) x i := by
  intro u v q
  have good : Best d r x y z i u v ∧ u = j ∧ v = k ∨
      Best d r x z y i u v ∧ u = k ∧ v = j := by
    rcases covers p u with e|e|e <;> rcases covers p v with f|f|f <;>
      subst u <;> subst v <;> first
      | exact (q.1 rfl).elim
      | exact (q.2.1 rfl).elim
      | exact (q.2.2 rfl).elim
      | exact Or.inl ⟨b,rfl,rfl⟩
      | exact Or.inr ⟨b.swap,rfl,rfl⟩
  have aux {a c : X} (best : Best d r x a c i u v) (eq : loss d x a c = loss d x y z) :
      11/80 ≤ loss d x y z + 3/2 * refLoss d r +
        21/100 * (d (r u) x - d (r i) x) + (d (r i) (r v) - d (r u) (r v))/16 ∧
      3/20 ≤ loss d x y z + 5/2 * refLoss d r +
        1/4 * (d (r u) x - d (r i) x) + (d (r i) (r v) - d (r u) (r v))/16 := by
    have e := permuted h r q
    rw [← eq, ← e]
    have sm : loss d (r i) (r u) (r v) ≤ loss d x a c := by rw [e,eq]; exact s
    constructor
    · apply localTen h _ _ _ _ _ _ sm <;>
        linarith only [best _ _ _ q.swap, best _ _ _ q.turn.swap,
          best _ _ _ q.turn, best _ _ _ q.turn.turn, best _ _ _ q.swap.turn]
    · apply localMargin h _ _ _ _ _ _ sm <;>
        linarith only [best _ _ _ q.swap, best _ _ _ q.turn.swap,
          best _ _ _ q.turn, best _ _ _ q.turn.turn, best _ _ _ q.swap.turn]
  rcases good with g|g
  · exact aux g.1 rfl
  · exact aux g.1 (by simpa [Space.gap, Admissible.space, loss] using h.space.swap x z y)

theorem assign (r : Frame X) (x y z : X) (s : refLoss d r ≤ loss d x y z) :
    ∃ i j k, rainbow i j k ∧ Paid d r (loss d x y z) x i ∧
      Paid d r (loss d x y z) y j ∧ Paid d r (loss d x y z) z k := by
  obtain ⟨i,j,k,p,b⟩ := chooseBest d r x y z
  have s' := s.trans_eq (turn_loss h x y z)
  have s'' := s'.trans_eq (turn_loss h y z x)
  refine ⟨i,j,k,p,price h p s b,?_,?_⟩
  · rw [turn_loss h x y z]
    exact price h p.turn s' b.turn
  · rw [turn_loss h x y z, turn_loss h y z x]
    exact price h p.turn.turn s'' b.turn.turn

end QuantumNetwork.Labels
