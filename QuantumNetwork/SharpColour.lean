import QuantumNetwork.SharpScan
import QuantumNetwork.SharpIncidence
import QuantumNetwork.SharpClique

/-! Soundness of the colouring and clique tests for incidence masks. -/

namespace QuantumNetwork.Sharp

open Slot
open scoped List

private def palette (a b c : Mask) : Slot → Mask
  | I => a
  | O => b
  | S => c

private def Colouring (used : Slot → Mask) (bs : List Mask) (f : Mask → Slot) : Prop :=
  (∀ x ∈ bs, x &&& used (f x) = 0) ∧
  ∀ x ∈ bs, ∀ y ∈ bs, x ≠ y → f x = f y → x &&& y = 0

private theorem split_disjoint {x y z : Mask} (h : x &&& (y ||| z) = 0) :
    x &&& y = 0 ∧ x &&& z = 0 := by
  have bits (i : Nat) : ((x &&& y).testBit i = false) ∧ ((x &&& z).testBit i = false) := by
    have bit := congrArg (·.testBit i) h
    cases hx : x.testBit i
    · simp [hx]
    · simpa [hx] using bit
  exact ⟨Nat.eq_of_testBit_eq fun i => by simpa using (bits i).1,
    Nat.eq_of_testBit_eq fun i => by simpa using (bits i).2⟩

private theorem extend_colour {used fresh : Slot → Mask} {mask : Mask} {bs : List Mask}
    {f : Mask → Slot} (k : Slot) (newMask : mask &&& used k = 0)
    (fresh_eq : ∀ i, fresh i = if i = k then used i ||| mask else used i)
    (hn : mask ∉ bs) (hf : Colouring fresh bs f) :
    ∃ g, Colouring used (mask :: bs) g := by
  let g (x : Mask) := if x = mask then k else f x
  have g_mask : g mask = k := if_pos rfl
  have g_other : ∀ x ∈ bs, g x = f x :=
    fun x hx => if_neg (by rintro rfl; exact hn hx)
  have tail (x : Mask) (hx : x ∈ bs) := hf.1 x hx
  refine ⟨g, ?_, ?_⟩
  · intro x hx
    rcases List.mem_cons.mp hx with rfl | hx
    · simpa only [g_mask] using newMask
    · rw [g_other x hx]
      have h := tail x hx
      rw [fresh_eq] at h
      split at h
      · exact (split_disjoint h).1
      · exact h
  · intro x hx y hy ne same
    have cross (z : Mask) (hz : z ∈ bs) (eq : f z = k) : z &&& mask = 0 := by
      have h := tail z hz
      rw [fresh_eq, if_pos eq] at h
      exact (split_disjoint h).2
    rcases List.mem_cons.mp hx with x_eq | hx <;>
      rcases List.mem_cons.mp hy with y_eq | hy
    · exact (ne (x_eq.trans y_eq.symm)).elim
    · subst x
      rw [g_mask, g_other y hy] at same
      rw [Nat.and_comm]
      exact cross y hy same.symm
    · subst y
      rw [g_other x hx, g_mask] at same
      exact cross x hx same
    · rw [g_other x hx, g_other y hy] at same
      exact hf.2 x hx y hy ne same

private theorem colour_masks (a b c : Mask) (bs : List Mask) (nd : bs.Nodup)
    (ok : colour a b c bs = true) : ∃ f, Colouring (palette a b c) bs f := by
  induction bs generalizing a b c with
  | nil => exact ⟨fun _ => I, by simp [Colouring]⟩
  | cons mask bs ih =>
    rw [List.nodup_cons] at nd
    simp only [colour, Bool.or_eq_true, Bool.and_eq_true, beq_iff_eq] at ok
    rcases ok with (⟨disj, ok⟩ | ⟨disj, ok⟩) | ⟨disj, ok⟩
    · obtain ⟨f, hf⟩ := ih (a ||| mask) b c nd.2 ok
      exact extend_colour I disj (fun i => by cases i <;> simp [palette]) nd.1 hf
    · obtain ⟨f, hf⟩ := ih a (b ||| mask) c nd.2 ok
      exact extend_colour O disj (fun i => by cases i <;> simp [palette]) nd.1 hf
    · obtain ⟨f, hf⟩ := ih a b (c ||| mask) nd.2 ok
      exact extend_colour S disj (fun i => by cases i <;> simp [palette]) nd.1 hf

variable {X : Type} {s : Finset (Frame X)} {bs : List Nat}

theorem colour_sound (hs : TrianglePartition s) (e : Incidence s bs) :
    colour 0 0 0 bs = true → ThreeColourable s := by
  classical
  intro ok
  obtain ⟨f, hf⟩ := colour_masks 0 0 0 bs e.nodup ok
  let c (x : X) : Slot := if hx : ∃ b ∈ bs, e.pt b = x then f hx.choose else I
  have agree (b : Mask) (hb : b ∈ bs) : c (e.pt b) = f b := by
    have ex : ∃ a ∈ bs, e.pt a = e.pt b := ⟨b, hb, rfl⟩
    unfold c
    rw [dif_pos ex, e.pt_inj _ ex.choose_spec.1 _ hb ex.choose_spec.2]
  by_contra bad
  obtain ⟨T, hT, U, hU, V, hV, TU, TV, _, i, j, k, l, ne, hk, hl, same⟩ :=
    Potential.threeTriangles hs bad c
  obtain ⟨a, ha, hpa⟩ := e.covers T hT i ⟨U, hU, TU.symm, k, hk⟩
  obtain ⟨b, hb, hpb⟩ := e.covers T hT j ⟨V, hV, TV.symm, l, hl⟩
  have ab : a ≠ b := by
    rintro rfl
    exact ne (hs.inj T hT (hpa.symm.trans hpb))
  rw [← hpa, ← hpb, agree a ha, agree b hb] at same
  have bit_a := (e.signal a ha (e.row T)).2 ⟨T, hT, rfl, i, hpa.symm⟩
  have bit_b := (e.signal b hb (e.row T)).2 ⟨T, hT, rfl, j, hpb.symm⟩
  have bit := congrArg (·.testBit (e.row T)) (hf.2 a ha b hb ab same)
  simp [bit_a, bit_b] at bit

private theorem adjacent_symm {x y : Mask} (h : adjacent x y = true) :
    adjacent y x = true := by
  simpa only [adjacent, Nat.and_comm y x] using h

private theorem clique_masks {n : Nat} {placed choices : List Mask}
    (ok : cliqueOf n placed choices = true) :
    ∃ picked : List Mask, picked <+ choices ∧ picked.length = n ∧
      picked.Pairwise (fun a b => adjacent a b = true) ∧
      ∀ a ∈ picked, ∀ b ∈ placed, adjacent a b = true := by
  induction choices generalizing n placed with
  | nil =>
    cases n with
    | zero => exact ⟨[], by simp⟩
    | succ n => simp [cliqueOf] at ok
  | cons x xs ih =>
    cases n with
    | zero => exact ⟨[], by simp⟩
    | succ n =>
      simp only [cliqueOf, Bool.or_eq_true, Bool.and_eq_true, List.all_eq_true] at ok
      rcases ok with ⟨head, ok⟩ | ok
      · obtain ⟨picked, sub, len, pair, cross⟩ := ih ok
        refine ⟨x :: picked, sub.cons₂ x, by simp [len], List.pairwise_cons.mpr ⟨?_, pair⟩, ?_⟩
        · intro y hy
          exact adjacent_symm (cross y hy x (by simp))
        · intro a ha b hb
          rcases List.mem_cons.mp ha with rfl | ha
          · exact head b hb
          · exact cross a ha b (by simp [hb])
      · obtain ⟨picked, sub, len, pair, cross⟩ := ih ok
        exact ⟨picked, sub.cons x, len, pair, cross⟩

theorem cliqueOf_sound (e : Incidence s bs) : cliqueOf 4 [] bs = true → HasClique s := by
  intro ok
  obtain ⟨picked, sub, len, pair, _⟩ := clique_masks ok
  let mask : Fin 4 → Mask := fun i => picked.get (i.cast len.symm)
  have mem (i : Fin 4) : mask i ∈ bs := sub.subset (List.get_mem ..)
  refine ⟨e.pt ∘ mask, ?_, ?_⟩
  · intro i j eq
    have same := e.pt_inj _ (mem i) _ (mem j) eq
    have cast_eq := (sub.nodup e.nodup).get_inj_iff.mp same
    have val_eq := congrArg Fin.val cast_eq
    exact Fin.ext val_eq
  · intro i j ne
    have edge (i j : Fin 4) (lt : i < j) : adjacent (mask i) (mask j) = true :=
      List.pairwise_iff_get.mp pair (i.cast len.symm) (j.cast len.symm) lt
    have adj : adjacent (mask i) (mask j) = true := by
      rcases lt_or_gt_of_ne ne with lt | gt
      · exact edge i j lt
      · exact adjacent_symm (edge j i gt)
    have nonzero : mask i &&& mask j ≠ 0 := by simpa [adjacent] using adj
    obtain ⟨r, hr⟩ := Nat.exists_testBit_of_ne_zero nonzero
    simp only [Nat.testBit_and, Bool.and_eq_true] at hr
    obtain ⟨T, hT, rowT, ptT⟩ := (e.signal _ (mem i) r).1 hr.1
    obtain ⟨U, hU, rowU, ptU⟩ := (e.signal _ (mem j) r).1 hr.2
    have eq := e.row_inj T hT U hU (rowT.trans rowU.symm)
    exact ⟨T, hT, ptT, eq ▸ ptU⟩

end QuantumNetwork.Sharp
