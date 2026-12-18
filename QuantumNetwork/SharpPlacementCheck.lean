import QuantumNetwork.SharpPlacement

namespace QuantumNetwork.Sharp

open Slot

private def slots : List Slot := [I, O, S]

private theorem mem_slots (h : Slot) : h ∈ slots := by
  cases h <;> simp [slots]

private def checkSlot (bs : List ℕ) (entries : List (Pattern × ℕ)) (code : ℕ → ℕ)
    (a : Pattern × ℕ) (h : Slot) : Bool :=
  let x := vertex a.1 h
  let v := code x
  if v = 0 then
    entries.all fun b => slots.all fun k =>
      decide (x = vertex b.1 k → a.2 = b.2 ∧ h = k)
  else
    decide (v ∈ bs) && v.testBit a.2 &&
      slots.all (fun k => decide (v = code (vertex a.1 k) → h = k))

def checkPlacement (bs : List ℕ) (ps : List Pattern) (rs : List ℕ)
    (code : ℕ → ℕ) : Bool :=
  let entries := ps.zip rs
  decide (ps.length = rs.length) && decide rs.Nodup &&
    rs.all (fun i => bs.any fun b => b.testBit i) &&
    entries.all (fun a => slots.all (checkSlot bs entries code a))

theorem checkPlacement_sound {bs rs : List ℕ} {ps : List Pattern} {code : ℕ → ℕ}
    (h : checkPlacement bs ps rs code = true) : Placement bs ps rs code := by
  simp only [checkPlacement, Bool.and_eq_true_iff, decide_eq_true_eq] at h
  obtain ⟨⟨⟨len, nodup⟩, active⟩, checked⟩ := h
  have checkedSlot {a : Pattern × ℕ} (ha : a ∈ ps.zip rs) (i : Slot) :
      checkSlot bs (ps.zip rs) code a i = true :=
    List.all_eq_true.mp (List.all_eq_true.mp checked a ha) i (mem_slots i)
  refine ⟨len, nodup, ?_, ?_, ?_, ?_⟩
  · intro i hi
    exact List.any_eq_true.mp (List.all_eq_true.mp active i hi)
  · intro a ha i nonzero
    have good := checkedSlot ha i
    simp only [checkSlot, if_neg nonzero, Bool.and_eq_true_iff, decide_eq_true_eq] at good
    exact good.1
  · intro a ha i k nonzero same
    have good := checkedSlot ha i
    simp only [checkSlot, if_neg nonzero, Bool.and_eq_true_iff, decide_eq_true_eq] at good
    exact (of_decide_eq_true (List.all_eq_true.mp good.2 k (mem_slots k))) same
  · intro a ha i zero b hb k same
    have good := checkedSlot ha i
    simp only [checkSlot, if_pos zero] at good
    exact (of_decide_eq_true
      (List.all_eq_true.mp (List.all_eq_true.mp good b hb) k (mem_slots k))) same

end QuantumNetwork.Sharp
