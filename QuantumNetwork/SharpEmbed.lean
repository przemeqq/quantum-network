import QuantumNetwork.SharpPlacement

namespace QuantumNetwork.Sharp
open Slot

local instance : Fintype Slot :=
  ⟨{I, O, S}, by intro i; cases i <;> simp⟩

/-- Realize a template by choosing its triangles and ordering their slots. -/
theorem Placement.realize {X : Type} {s : Finset (Frame X)}
    {bs rs : List ℕ} {ps : List Pattern} {code : ℕ → ℕ}
    (p : Placement bs ps rs code) (_hs : TrianglePartition s) (bad : MinimalBad s)
    (e : Incidence s bs) :
    ∃ (f : ℕ → X) (qs : List (Frame X)),
      qs.Nodup ∧ (∀ T ∈ qs, T ∈ s) ∧ List.Forall₂ (Matches f) qs ps := by
  classical
  have nonempty : s.Nonempty := by
    by_contra h
    have empty := Finset.not_nonempty_iff_eq_empty.mp h
    exact bad.1 ⟨fun _ => I, by simp [empty]⟩
  have found (i : ℕ) (hi : i ∈ rs) : ∃ T ∈ s, e.row T = i := by
    obtain ⟨b, hb, bit⟩ := p.active i hi
    obtain ⟨T, hT, row, _⟩ := (e.signal b hb i).mp bit
    exact ⟨T, hT, row⟩
  let tri (i : ℕ) : Frame X := if hi : i ∈ rs then (found i hi).choose else nonempty.choose
  have tri_spec (i : ℕ) (hi : i ∈ rs) : tri i ∈ s ∧ e.row (tri i) = i := by
    simpa [tri, hi] using (found i hi).choose_spec
  let entries := ps.zip rs
  have row_mem {a : Pattern × ℕ} (ha : a ∈ entries) : a.2 ∈ rs :=
    (List.of_mem_zip (by simpa only using ha)).2
  have row_nodup : (entries.map Prod.snd).Nodup := by
    dsimp [entries]
    rw [List.map_snd_zip p.len.ge]
    exact p.nodup
  have slot_found (a : Pattern × ℕ) (ha : a ∈ entries) (h : Slot)
      (hc : code (vertex a.1 h) ≠ 0) : ∃ j, tri a.2 j = e.pt (code (vertex a.1 h)) := by
    obtain ⟨hb, bit⟩ := p.present a ha h hc
    obtain ⟨T, hT, row, v⟩ := (e.signal _ hb a.2).mp bit
    have ht := tri_spec a.2 (row_mem ha)
    rwa [e.row_inj T hT (tri a.2) ht.1 (row.trans ht.2.symm)] at v
  have extend (a : Pattern × ℕ) (ha : a ∈ entries) :
      ∃ perm : Equiv.Perm Slot,
        ∀ h, code (vertex a.1 h) ≠ 0 → tri a.2 (perm h) = e.pt (code (vertex a.1 h)) := by
    let active := {h : Slot | code (vertex a.1 h) ≠ 0}
    let pick (h : Slot) : Slot := if hc : h ∈ active then (slot_found a ha h hc).choose else I
    have pick_spec (h : Slot) (hc : h ∈ active) :
        tri a.2 (pick h) = e.pt (code (vertex a.1 h)) := by
      simpa [pick, hc] using (slot_found a ha h hc).choose_spec
    have inj : Set.InjOn pick active := by
      intro h hh k hk eq
      apply p.distinct a ha h k hh
      apply e.pt_inj _ (p.present a ha h hh).1 _ (p.present a ha k hk).1
      rw [← pick_spec h hh, ← pick_spec k hk, eq]
    have into : Set.MapsTo pick active (Finset.univ : Finset Slot) :=
      fun _ _ => Finset.mem_univ _
    obtain ⟨g, hg⟩ := into.exists_equiv_extend_of_card_eq (by simp) inj
    refine ⟨g.trans (Equiv.subtypeUnivEquiv Finset.mem_univ), fun h hc => ?_⟩
    change tri a.2 (g h : Slot) = _
    rw [hg h hc, pick_spec h hc]
  let value (a : Pattern × ℕ) (ha : a ∈ entries) (h : Slot) :=
    tri a.2 ((extend a ha).choose h)
  have consistent (a : Pattern × ℕ) (ha : a ∈ entries) (h : Slot)
      (b : Pattern × ℕ) (hb : b ∈ entries) (k : Slot)
      (eq : vertex a.1 h = vertex b.1 k) : value a ha h = value b hb k := by
    by_cases hc : code (vertex a.1 h) = 0
    · obtain ⟨rows, slots⟩ := p.privateSlot a ha h hc b hb k eq
      have same := List.inj_on_of_nodup_map row_nodup ha hb rows
      subst b
      subst k
      rfl
    · change tri a.2 ((extend a ha).choose h) = tri b.2 ((extend b hb).choose k)
      rw [(extend a ha).choose_spec h hc, (extend b hb).choose_spec k (by rwa [← eq]), eq]
  let occurs (n : ℕ) := ∃ a ∈ entries, ∃ h, vertex a.1 h = n
  let f (n : ℕ) : X := if hn : occurs n then
    value hn.choose hn.choose_spec.1 hn.choose_spec.2.choose else nonempty.choose I
  have agrees (a : Pattern × ℕ) (ha : a ∈ entries) (h : Slot) :
      f (vertex a.1 h) = value a ha h := by
    have hn : occurs (vertex a.1 h) := ⟨a, ha, h, rfl⟩
    unfold f
    rw [dif_pos hn]
    exact consistent hn.choose hn.choose_spec.1 hn.choose_spec.2.choose a ha h
      hn.choose_spec.2.choose_spec
  refine ⟨f, rs.map tri, p.nodup.map_on ?_, ?_, ?_⟩
  · intro i hi j hj eq
    rw [← (tri_spec i hi).2, ← (tri_spec j hj).2, eq]
  · intro T hT
    obtain ⟨i, hi, rfl⟩ := List.mem_map.mp hT
    exact (tri_spec i hi).1
  · rw [List.forall₂_map_left_iff]
    apply List.Forall₂.flip
    apply List.forall₂_iff_zip.mpr
    refine ⟨p.len, fun {a i} h => ?_⟩
    refine ⟨(extend (a, i) h).choose, ?_⟩
    funext j
    have hj := (agrees (a, i) h j).symm
    cases j <;> exact hj

end QuantumNetwork.Sharp
