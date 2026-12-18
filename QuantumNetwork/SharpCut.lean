import QuantumNetwork.Potential

namespace QuantumNetwork.Sharp

variable {X : Type}

def Touch (p q : Frame X) : Prop := ∃ i j, p i = q j

def MinimalBad (s : Finset (Frame X)) : Prop :=
  ¬ ThreeColourable s ∧ ∀ u : Finset (Frame X), u ⊂ s → ThreeColourable u

theorem exists_minimal {s : Finset (Frame X)} (bad : ¬ ThreeColourable s) :
    ∃ u ⊆ s, MinimalBad u := by
  revert bad
  refine Finset.strongInductionOn s ?_
  intro s ih bad
  by_cases minimal : ∀ u : Finset (Frame X), u ⊂ s → ThreeColourable u
  · exact ⟨s, Finset.Subset.rfl, bad, minimal⟩
  · push_neg at minimal
    obtain ⟨t, hts, ht⟩ := minimal
    obtain ⟨u, hut, hu⟩ := ih t hts ht
    exact ⟨u, hut.trans (Finset.ssubset_iff_subset_ne.mp hts).1, hu⟩

local instance : Fintype Slot :=
  ⟨{Slot.I, Slot.O, Slot.S}, by intro i; cases i <;> simp⟩

/-- Independently colour the two sides, then match their colours along the boundary. -/
theorem two_neighbors {s a b : Finset (Frame X)} (bad : MinimalBad s)
    (ha : a.Nonempty) (sub : a ⊆ s) (hb : b ⊆ s)
    (out : ∃ t ∈ s, t ∉ a ∧ t ∉ b)
    (cover : ∀ p ∈ a, ∀ q ∈ s, Touch p q → q ∈ a ∨ q ∈ b) :
    2 ≤ b.card := by
  classical
  by_contra few
  have unique := Finset.card_le_one.mp (show b.card ≤ 1 by omega)
  have left : a ∪ b ⊂ s := (Finset.ssubset_iff_of_subset (Finset.union_subset sub hb)).mpr (by
    obtain ⟨t, ht, hta, htb⟩ := out
    exact ⟨t, ht, by simp [hta, htb]⟩)
  have right : s \ a ⊂ s := (Finset.ssubset_iff_of_subset Finset.sdiff_subset).mpr (by
    obtain ⟨p, hp⟩ := ha
    exact ⟨p, sub hp, by simp [hp]⟩)
  obtain ⟨c, hc⟩ := bad.2 _ left
  obtain ⟨d, hd⟩ := bad.2 _ right
  have align : ∃ e : Equiv.Perm Slot,
      ∀ q ∈ b, q ∉ a → ∀ i, e (d (q i)) = c (q i) := by
    by_cases boundary : (b \ a).Nonempty
    · obtain ⟨r, hr⟩ := boundary
      obtain ⟨hrb, hra⟩ := Finset.mem_sdiff.mp hr
      have cinj := hc r (Finset.mem_union_right a hrb)
      have dinj := hd r (Finset.mem_sdiff.mpr ⟨hb hrb, hra⟩)
      let ce := Equiv.ofBijective (c ∘ r) (Finite.injective_iff_bijective.mp cinj)
      let de := Equiv.ofBijective (d ∘ r) (Finite.injective_iff_bijective.mp dinj)
      refine ⟨de.symm.trans ce, fun q hqb _ i => ?_⟩
      have hqr := unique q hqb r hrb
      subst q
      change ce (de.symm (de i)) = ce i
      rw [de.symm_apply_apply]
    · refine ⟨Equiv.refl _, fun q hqb hqa _ => ?_⟩
      exact (boundary ⟨q, Finset.mem_sdiff.mpr ⟨hqb, hqa⟩⟩).elim
  obtain ⟨e, he⟩ := align
  let onLeft (x : X) := ∃ p ∈ a, ∃ i, p i = x
  let colour (x : X) := if onLeft x then c x else e (d x)
  apply bad.1
  refine ⟨colour, fun q hq => ?_⟩
  by_cases hqa : q ∈ a
  · have eq (i : Slot) : colour (q i) = c (q i) :=
      if_pos ⟨q, hqa, i, rfl⟩
    intro i j h
    apply hc q (Finset.mem_union_left b hqa)
    exact (eq i).symm.trans (h.trans (eq j))
  · have eq (i : Slot) : colour (q i) = e (d (q i)) := by
      by_cases sh : onLeft (q i)
      · obtain ⟨p, hp, j, hj⟩ := sh
        have hqb := (cover p hp q hq ⟨j, i, hj⟩).resolve_left hqa
        exact (if_pos (⟨p, hp, j, hj⟩ : onLeft (q i))).trans (he q hqb hqa i).symm
      · exact if_neg sh
    intro i j h
    apply hd q (Finset.mem_sdiff.mpr ⟨hq, hqa⟩)
    exact e.injective ((eq i).symm.trans (h.trans (eq j)))

end QuantumNetwork.Sharp
