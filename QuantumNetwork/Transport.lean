import QuantumNetwork.Pentagon
import Mathlib.Logic.Equiv.Basic

/-! Matching two ordered triangles. Relabelling both triples costs nothing.
A nontrivial return permutation, on the other hand, moves at least two slots. -/
namespace QuantumNetwork
open Slot
namespace Space
variable {X : Type} (g : Space X)

noncomputable def dist3 (u v : Frame X) := g.cost u v id

theorem self3 (u : Frame X) : g.dist3 u u = 0 := by
  simp [dist3, cost, g.diag]

theorem sym3 (u v : Frame X) : g.dist3 u v = g.dist3 v u := by
  simp only [dist3, cost, id_eq, g.sym]

theorem tri3 (u v w : Frame X) : g.dist3 u w ≤ g.dist3 u v + g.dist3 v w := by
  simp only [dist3, cost, id_eq]
  linarith only [g.tri (u I) (v I) (w I), g.tri (u O) (v O) (w O),
    g.tri (u S) (v S) (w S)]

private theorem permCases {P : Slot → Slot → Slot → Prop} (p : Equiv.Perm Slot)
    (a : P I O S) (b : P I S O) (c : P O I S) (d : P O S I)
    (e : P S I O) (f : P S O I) : P (p I) (p O) (p S) := by
  have h : ∀ i j k : Slot, i ≠ j → j ≠ k → i ≠ k → P i j k := by
    intro i j k hij hjk hik
    cases i <;> cases j <;> cases k <;> first | contradiction | assumption
  exact h _ _ _ (p.injective.ne (by decide)) (p.injective.ne (by decide))
    (p.injective.ne (by decide))

theorem relabel3 (u v : Frame X) (p : Equiv.Perm Slot) :
    g.dist3 (u ∘ p) (v ∘ p) = g.dist3 u v := by
  simp only [dist3, cost, Function.comp_apply, id_eq]
  apply permCases (P := fun i j k => g.d (u i) (v i) + g.d (u j) (v j) +
    g.d (u k) (v k) = g.dist3 u v) p <;> simp only [dist3, cost, id_eq] <;> ring

theorem relabelLoss (u : Frame X) (p : Equiv.Perm Slot) : g.loss (u ∘ p) = g.loss u := by
  apply permCases (P := fun i j k => g.gap (u j) (u i) (u k) = g.loss u) p <;>
    simp only [loss, gap, g.sym] <;> ring

theorem sideUniform (x a b : X) : 5/8*g.C - 3*g.gap x a b ≤ g.d a b := by
  have h := g.mass x a b x x 3 2 2 0 0 (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num)
  unfold gap
  linarith only [h]

private theorem movedUniform (u : Frame X) (i j : Slot) (h : j ≠ i) :
    5/8*g.C - 3*g.loss u ≤ g.d (u i) (u j) := by
  have a := g.sideUniform (u O) (u I) (u S)
  have b := g.sideUniform (u I) (u S) (u O)
  have c := g.sideUniform (u S) (u O) (u I)
  rw [← g.turn (u O) (u I) (u S)] at b
  rw [g.turn (u S) (u O) (u I)] at c
  unfold loss
  cases i <;> cases j <;> first | exact (h rfl).elim | assumption | rw [g.sym]; assumption

theorem returnCost (u : Frame X) (p : Equiv.Perm Slot) (h : p ≠ Equiv.refl _) :
    5/4*g.C - 6*g.loss u ≤ g.dist3 u (u ∘ p) := by
  have t : ¬ (p I = I ∧ p O = O ∧ p S = S) := by
    rintro ⟨a,b,c⟩
    apply h
    ext i
    cases i <;> assumption
  have moves : (p I ≠ I ∧ p O ≠ O) ∨ (p I ≠ I ∧ p S ≠ S) ∨ (p O ≠ O ∧ p S ≠ S) := by
    revert t
    apply permCases (P := fun a b c => ¬ (a = I ∧ b = O ∧ c = S) →
      (a ≠ I ∧ b ≠ O) ∨ (a ≠ I ∧ c ≠ S) ∨ (b ≠ O ∧ c ≠ S)) p <;> decide
  simp only [dist3, cost, id_eq, Function.comp_apply]
  rcases moves with ⟨a,b⟩ | ⟨a,c⟩ | ⟨b,c⟩
  · linarith only [g.movedUniform u _ _ a, g.movedUniform u _ _ b, g.pos (u S) (u (p S))]
  · linarith only [g.movedUniform u _ _ a, g.movedUniform u _ _ c, g.pos (u O) (u (p O))]
  · linarith only [g.movedUniform u _ _ b, g.movedUniform u _ _ c, g.pos (u I) (u (p I))]

private theorem alignFirst (u v : Frame X) (h : u I = v I) :
    ∃ p : Equiv.Perm Slot, p I = I ∧
      g.dist3 u (v ∘ p) ≤ 4*(g.loss u + g.loss v) := by
  have f (w : Frame X) : g.loss w = g.gap (w I) (w O) (w S) :=
    (g.turn (w O) (w I) (w S)).trans (g.swap (w I) (w S) (w O))
  obtain ⟨z, hz⟩ := g.chooseLink (u I) (u O) (u S) (v O) (v S)
  have e := hz.1
  rw [f u, f v, ← h]
  cases z
  · refine ⟨Equiv.swap O S, by decide, ?_⟩
    change g.d (u I) (v I) + g.d (u O) (v S) + g.d (u S) (v O) ≤ _
    rw [← h, g.diag, zero_add]
    exact e
  · refine ⟨Equiv.refl _, rfl, ?_⟩
    change g.d (u I) (v I) + g.d (u O) (v O) + g.d (u S) (v S) ≤ _
    rw [← h, g.diag, zero_add]
    exact e

theorem align (u v : Frame X) (i j : Slot) (h : u i = v j) :
    ∃ p : Equiv.Perm Slot, p i = j ∧
      g.dist3 u (v ∘ p) ≤ 4*(g.loss u + g.loss v) := by
  let a := Equiv.swap I i
  let b := Equiv.swap I j
  have eq : (u ∘ a) I = (v ∘ b) I := by simpa [a, b]
  obtain ⟨r, hr, hcost⟩ := g.alignFirst _ _ eq
  let p := a.symm.trans (r.trans b)
  refine ⟨p, ?_, ?_⟩
  · have t : a.symm i = I := a.symm_apply_eq.mpr (Equiv.swap_apply_left I i).symm
    simp [p, t, hr, b]
  · have t : (v ∘ p) ∘ a = (v ∘ b) ∘ r := by funext l; simp [p]
    rw [← g.relabel3 u (v ∘ p) a, t]
    rw [g.relabelLoss, g.relabelLoss] at hcost
    exact hcost

end Space
end QuantumNetwork
