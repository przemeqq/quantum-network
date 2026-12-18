import QuantumNetwork.SharpIncidence
import QuantumNetwork.SharpScan

namespace QuantumNetwork.Sharp

private def rowMask (p : Nat → Bool) : Nat → Nat
  | 0 => 0
  | n + 1 => rowMask p n ||| if p n then 2 ^ n else 0

private theorem rowMask_bit (p : Nat → Bool) (n i : Nat) :
    (rowMask p n).testBit i = (decide (i < n) && p i) := by
  induction n with
  | zero => simp [rowMask]
  | succ n ih =>
    rw [rowMask, Nat.testBit_or, ih]
    by_cases eq : i = n
    · subst i
      cases p n <;> simp
    · have hlt : (i < n + 1) ↔ (i < n) := by omega
      cases p n <;> simp [hlt, Ne.symm eq]

private theorem rowMask_lt (p : Nat → Bool) : rowMask p 6 < 64 := by
  by_contra! h
  obtain ⟨i, hi, bit⟩ := Nat.exists_ge_and_testBit_of_ge_two_pow (n := 6) h
  simp [rowMask_bit, Nat.not_lt_of_ge hi] at bit

private theorem singleton_small :
    ∀ b : Fin 64, singletonOrEmpty b.val = true ↔
      ∀ i j : Fin 6, b.val.testBit i.val = true → b.val.testBit j.val = true → i = j := by
  decide

private theorem singleton_iff {b : Nat} (hb : b < 64) :
    singletonOrEmpty b = true ↔
      ∀ i j, b.testBit i = true → b.testBit j = true → i = j := by
  rw [singleton_small ⟨b, hb⟩]
  constructor
  · intro uni i j hi hj
    have low (k : Nat) (hk : b.testBit k = true) : k < 6 := by
      by_contra! ge
      have tooSmall := Nat.lt_of_lt_of_le hb (Nat.pow_le_pow_right (by decide : 0 < 2) ge)
      simp [Nat.testBit_lt_two_pow tooSmall] at hk
    exact congrArg Fin.val (uni ⟨i, low i hi⟩ ⟨j, low j hj⟩ hi hj)
  · intro uni i j hi hj
    exact Fin.ext (uni _ _ hi hj)

private theorem choices_nodup : choices.Nodup :=
  (List.filter_sublist).nodup List.nodup_range

variable {X : Type}

/-- Encode the shared vertices of a family of at most six triangles for the scan. -/
theorem incidence_of_small {s : Finset (Frame X)} (hs : TrianglePartition s)
    (bad : MinimalBad s) (n : s.card ≤ 6) :
    ∃ masks : List Nat, masks.Sublist choices ∧
      masks.Pairwise (fun a b => singletonOrEmpty (b &&& a) = true) ∧
      (∀ i, degree i masks ≤ 3) ∧ Nonempty (Incidence s masks.reverse) := by
  classical
  have nonempty : s.Nonempty := by
    by_contra h
    have empty := Finset.not_nonempty_iff_eq_empty.mp h
    exact bad.1 ⟨fun _ => Slot.I, by simp [empty]⟩
  obtain ⟨T₀, _⟩ := nonempty
  let row (T : Frame X) : Nat := if h : T ∈ s then (s.equivFin ⟨T, h⟩).val else 0
  have row_lt (T : Frame X) (hT : T ∈ s) : row T < 6 := by
    simpa [row, hT] using (s.equivFin ⟨T, hT⟩).isLt.trans_le n
  have row_inj (T : Frame X) (hT : T ∈ s) (U : Frame X) (hU : U ∈ s)
      (eq : row T = row U) : T = U := by
    exact congrArg Subtype.val (s.equivFin.injective (Fin.ext (by simpa [row, hT, hU] using eq)))
  let has (x : X) (i : Nat) := ∃ T ∈ s, row T = i ∧ x ∈ Set.range T
  let mask (x : X) := rowMask (fun i => decide (has x i)) 6
  have mask_bit (x : X) (i : Nat) : (mask x).testBit i = true ↔ has x i := by
    simp only [mask, rowMask_bit, Bool.and_eq_true, decide_eq_true_eq]
    exact ⟨And.right, fun h => ⟨by obtain ⟨T, hT, rfl, _⟩ := h; exact row_lt T hT, h⟩⟩
  let shared (x : X) := ∃ T ∈ s, ∃ U ∈ s, T ≠ U ∧ x ∈ Set.range T ∧ x ∈ Set.range U
  have mask_mem (x : X) (hx : shared x) : mask x ∈ choices := by
    have bound : mask x < 64 := rowMask_lt _
    obtain ⟨T, hT, U, hU, ne, xT, xU⟩ := hx
    apply List.mem_filter.mpr
    refine ⟨List.mem_range.mpr bound, ?_⟩
    cases h : singletonOrEmpty (mask x)
    · rfl
    · exact (ne (row_inj T hT U hU ((singleton_iff bound).mp h _ _
        ((mask_bit _ _).mpr ⟨T, hT, rfl, xT⟩) ((mask_bit _ _).mpr ⟨U, hU, rfl, xU⟩)))).elim
  have mask_inj (x : X) (hx : shared x) (y : X) (eq : mask x = mask y) : x = y := by
    obtain ⟨T, hT, U, hU, ne, ⟨i, hi⟩, ⟨j, hj⟩⟩ := hx
    have in_row (V : Frame X) (hV : V ∈ s) (inV : x ∈ Set.range V) : y ∈ Set.range V := by
      have bit := (mask_bit x (row V)).mpr ⟨V, hV, rfl, inV⟩
      rw [eq] at bit
      obtain ⟨W, hW, same, inW⟩ := (mask_bit y (row V)).mp bit
      simpa only [row_inj W hW V hV same] using inW
    obtain ⟨k, hk⟩ := in_row T hT ⟨i, hi⟩
    obtain ⟨l, hl⟩ := in_row U hU ⟨j, hj⟩
    have ik := hs.meet T hT U hU ne i j k l (hi.trans hj.symm) (hk.trans hl.symm)
    exact hi.symm.trans (ik ▸ hk)
  let represented (b : Nat) := ∃ x, shared x ∧ mask x = b
  let masks := choices.filter (fun b => decide (represented b))
  have sub : masks.Sublist choices := List.filter_sublist
  have listed {b : Nat} (hb : b ∈ masks) : represented b :=
    of_decide_eq_true (List.mem_filter.mp hb).2
  have nodup : masks.Nodup := sub.nodup choices_nodup
  have picked (x : X) (hx : shared x) : mask x ∈ masks :=
    List.mem_filter.mpr ⟨mask_mem x hx, decide_eq_true ⟨x, hx, rfl⟩⟩
  let pt (b : Nat) : X := if h : represented b then h.choose else T₀ Slot.I
  have pt_spec (b : Nat) (hb : b ∈ masks) : shared (pt b) ∧ mask (pt b) = b := by
    simpa only [pt, dif_pos (listed hb)] using (listed hb).choose_spec
  have signal (b : Nat) (hb : b ∈ masks) (i : Nat) :
      b.testBit i = true ↔ has (pt b) i := by
    simpa only [(pt_spec b hb).2] using mask_bit (pt b) i
  have pt_inj (b : Nat) (hb : b ∈ masks) (c : Nat) (hc : c ∈ masks)
      (eq : pt b = pt c) : b = c := by
    rw [← (pt_spec b hb).2, ← (pt_spec c hc).2, eq]
  refine ⟨masks, sub, ?_, ?_, ⟨⟨row, pt, row_lt, row_inj,
    fun b hb c hc => pt_inj b (List.mem_reverse.mp hb) c (List.mem_reverse.mp hc),
    fun b hb => signal b (List.mem_reverse.mp hb), ?_, by simpa using nodup⟩⟩⟩
  · apply List.pairwise_iff_forall_sublist.mpr
    intro b c two
    have hb : b ∈ masks := two.subset (by simp)
    have hc : c ∈ masks := two.subset (by simp)
    have ne : b ≠ c := by
      have h := nodup.sublist two
      simpa using h
    have bound : c &&& b < 64 := Nat.and_le_left.trans_lt
      (List.mem_range.mp (List.mem_filter.mp (sub.subset hc)).1)
    apply (singleton_iff bound).mpr
    intro i j hi hj
    simp only [Nat.testBit_and, Bool.and_eq_true] at hi hj
    obtain ⟨T, hT, iT, ⟨k, kb⟩⟩ := (signal b hb i).mp hi.2
    obtain ⟨V, hV, iV, ⟨l, lc⟩⟩ := (signal c hc i).mp hi.1
    obtain ⟨U, hU, jU, ⟨m, mb⟩⟩ := (signal b hb j).mp hj.2
    obtain ⟨W, hW, jW, ⟨o, oc⟩⟩ := (signal c hc j).mp hj.1
    have sameT := row_inj V hV T hT (iV.trans iT.symm)
    have sameU := row_inj W hW U hU (jW.trans jU.symm)
    subst V
    subst W
    by_contra different
    have TU : T ≠ U := fun eq => different (iT.symm.trans ((congrArg row eq).trans jU))
    have kl := hs.meet T hT U hU TU k m l o (kb.trans mb.symm) (lc.trans oc.symm)
    exact ne (pt_inj b hb c hc (kb.symm.trans (kl ▸ lc)))
  · intro i
    rw [degree, List.countP_eq_length_filter]
    let bits := masks.filter (fun b => b.testBit i)
    have bits_nodup : bits.Nodup := (List.filter_sublist).nodup nodup
    change bits.length ≤ 3
    rw [← List.toFinset_card_of_nodup bits_nodup]
    by_cases hit : ∃ T ∈ s, row T = i
    · obtain ⟨T, hT, iT⟩ := hit
      let vertices : Finset X := {T Slot.I, T Slot.O, T Slot.S}
      have maps (b : Nat) (hb : b ∈ bits.toFinset) : pt b ∈ vertices := by
        obtain ⟨inMasks, trueBit⟩ := List.mem_filter.mp (List.mem_toFinset.mp hb)
        obtain ⟨U, hU, iU, ⟨k, hk⟩⟩ := (signal b inMasks i).mp trueBit
        have eq := row_inj U hU T hT (iU.trans iT.symm)
        subst U
        rw [← hk]
        cases k <;> simp [vertices]
      have inj (b : Nat) (hb : b ∈ bits.toFinset) (c : Nat) (hc : c ∈ bits.toFinset)
          (eq : pt b = pt c) : b = c :=
        pt_inj b (List.mem_filter.mp (List.mem_toFinset.mp hb)).1
          c (List.mem_filter.mp (List.mem_toFinset.mp hc)).1 eq
      have bound : vertices.card ≤ 3 := by
        calc
          _ ≤ ({T Slot.O, T Slot.S} : Finset X).card + 1 := Finset.card_insert_le _ _
          _ ≤ 3 := by
            have h := Finset.card_insert_le (T Slot.O) ({T Slot.S} : Finset X)
            simp only [Finset.card_singleton] at h
            omega
      exact (Finset.card_le_card_of_injOn pt maps inj).trans bound
    · have empty : bits.toFinset = ∅ := by
        apply Finset.eq_empty_iff_forall_notMem.mpr
        intro b hb
        obtain ⟨inMasks, trueBit⟩ := List.mem_filter.mp (List.mem_toFinset.mp hb)
        obtain ⟨T, hT, iT, _⟩ := (signal b inMasks i).mp trueBit
        exact hit ⟨T, hT, iT⟩
      simp [empty]
  · intro T hT i sh
    obtain ⟨U, hU, ne, j, hj⟩ := sh
    have h : shared (T i) := ⟨T, hT, U, hU, ne.symm, ⟨i, rfl⟩, ⟨j, hj⟩⟩
    have hb := picked (T i) h
    exact ⟨mask (T i), List.mem_reverse.mpr hb,
      (mask_inj (T i) h (pt (mask (T i))) (pt_spec _ hb).2.symm).symm⟩

end QuantumNetwork.Sharp
