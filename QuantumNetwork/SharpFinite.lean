import QuantumNetwork.SharpSmall
import Mathlib.Data.Fin.Embedding
import Mathlib.Data.List.Forall2

/-! Relabel a family of at most six triangles using its at most eighteen vertices. -/
namespace QuantumNetwork.Sharp

open Slot

local instance finiteReductionSlots : Fintype Slot :=
  ⟨{I, O, S}, by intro i; cases i <;> simp⟩

/-- It suffices to classify the minimal families on eighteen labelled vertices. -/
theorem coveredSmall_of_fin18 (classification : CoveredSmall (Fin 18)) (X : Type) :
    CoveredSmall X := by
  classical
  intro u partition bad small noClique
  have nonempty : u.Nonempty := by
    by_contra h
    rw [Finset.not_nonempty_iff_eq_empty.mp h] at bad
    exact bad.1 ⟨fun _ => I, by simp⟩
  obtain ⟨T₀, hT₀⟩ := nonempty
  let vertices := u.biUnion (fun T => Finset.univ.image T)
  have hasVertex {T : Frame X} (hT : T ∈ u) (i : Slot) : T i ∈ vertices :=
    Finset.mem_biUnion.mpr ⟨T, hT, Finset.mem_image.mpr ⟨i, Finset.mem_univ _, rfl⟩⟩
  have card : vertices.card ≤ 18 := by
    have h := Finset.card_biUnion_le_card_mul u (fun T => Finset.univ.image T) 3
      (fun _ _ => Finset.card_image_le.trans (show (Finset.univ : Finset Slot).card ≤ 3 by decide))
    exact h.trans (by omega)
  let e : vertices ↪ Fin 18 :=
    (Fintype.equivFin vertices).toEmbedding.trans
      (Fin.castLEEmb (by simpa only [Fintype.card_coe] using card))
  letI : Nonempty vertices := ⟨⟨T₀ I, hasVertex hT₀ I⟩⟩
  let f (x : X) : Fin 18 := if h : x ∈ vertices then e ⟨x, h⟩ else 0
  let g (i : Fin 18) : X := (Function.invFun e i).val
  have recover {T : Frame X} (hT : T ∈ u) (i : Slot) : g (f (T i)) = T i := by
    simp only [f, dif_pos (hasVertex hT i), g, Function.leftInverse_invFun e.injective _]
  let F (T : Frame X) : Frame (Fin 18) := f ∘ T
  let G (T : Frame (Fin 18)) : Frame X := g ∘ T
  have back {T : Frame X} (hT : T ∈ u) : G (F T) = T := funext (recover hT)
  let v := u.image F
  have cardV : v.card ≤ 6 := Finset.card_image_le.trans small
  have partitionV : TrianglePartition v := by
    constructor
    · intro R hR i j hij
      obtain ⟨T, hT, rfl⟩ := Finset.mem_image.mp hR
      exact partition.inj T hT (by
        simpa only [F, Function.comp_apply, recover hT] using congrArg g hij)
    · intro R hR S hS ne i j k l hij hkl
      obtain ⟨T, hT, rfl⟩ := Finset.mem_image.mp hR
      obtain ⟨U, hU, rfl⟩ := Finset.mem_image.mp hS
      exact partition.meet T hT U hU (fun same => ne (congrArg F same)) i j k l
        (by simpa only [F, Function.comp_apply, recover hT, recover hU] using congrArg g hij)
        (by simpa only [F, Function.comp_apply, recover hT, recover hU] using congrArg g hkl)
  have badV : MinimalBad v := by
    constructor
    · rintro ⟨c, hc⟩
      exact bad.1 ⟨c ∘ f, fun T hT => hc (F T) (Finset.mem_image_of_mem F hT)⟩
    · intro w hw
      have subset := (Finset.ssubset_iff_subset_ne.mp hw).1
      let a := u.filter (fun T => F T ∈ w)
      have proper : a ⊂ u := by
        obtain ⟨R, hR, hRw⟩ := (Finset.ssubset_iff_of_subset subset).mp hw
        obtain ⟨T, hT, rfl⟩ := Finset.mem_image.mp hR
        exact (Finset.ssubset_iff_of_subset (Finset.filter_subset _ _)).mpr
          ⟨T, hT, fun h => hRw (Finset.mem_filter.mp h).2⟩
      obtain ⟨c, hc⟩ := bad.2 _ proper
      refine ⟨c ∘ g, ?_⟩
      intro R hR
      obtain ⟨T, hT, rfl⟩ := Finset.mem_image.mp (subset hR)
      change Function.Injective (c ∘ G (F T))
      rw [back hT]
      exact hc T (Finset.mem_filter.mpr ⟨hT, hR⟩)
  have noCliqueV : ¬ HasClique v := by
    rintro ⟨q, hq, adjacent⟩
    have lift {i j : Fin 4} (ne : i ≠ j) :
        ∃ T ∈ u, ∃ a b, F T a = q i ∧ F T b = q j := by
      obtain ⟨R, hR, ⟨a, ha⟩, ⟨b, hb⟩⟩ := adjacent i j ne
      obtain ⟨T, hT, rfl⟩ := Finset.mem_image.mp hR
      exact ⟨T, hT, a, b, ha, hb⟩
    apply noClique
    refine ⟨g ∘ q, ?_, ?_⟩
    · intro i j same
      by_contra ne
      obtain ⟨T, hT, a, b, ha, hb⟩ := lift ne
      apply ne (hq ?_)
      have hab : T a = T b := by
        change g (q i) = g (q j) at same
        rw [← ha, ← hb] at same
        simpa only [F, Function.comp_apply, recover hT] using same
      exact ha.symm.trans ((congrArg f hab).trans hb)
    · intro i j ne
      obtain ⟨T, hT, a, b, ha, hb⟩ := lift ne
      exact ⟨T, hT, ⟨a, (recover hT a).symm.trans (congrArg g ha)⟩,
        ⟨b, (recover hT b).symm.trans (congrArg g hb)⟩⟩
  obtain ⟨k, label, qs, nodup, mem, hm⟩ := classification v partitionV badV cardV noCliqueV
  refine ⟨k, g ∘ label, qs.map G, ?_, ?_, ?_⟩
  · apply nodup.map_on
    intro R hR S hS eq
    obtain ⟨T, hT, rfl⟩ := Finset.mem_image.mp ((mem R).mp hR)
    obtain ⟨U, hU, rfl⟩ := Finset.mem_image.mp ((mem S).mp hS)
    rw [back hT, back hU] at eq
    exact congrArg F eq
  · intro T
    constructor
    · intro h
      obtain ⟨R, hR, rfl⟩ := List.mem_map.mp h
      obtain ⟨U, hU, rfl⟩ := Finset.mem_image.mp ((mem R).mp hR)
      simpa only [back hU] using hU
    · intro hT
      exact List.mem_map.mpr ⟨F T, (mem _).mpr (Finset.mem_image_of_mem F hT), back hT⟩
  · rw [List.forall₂_map_left_iff]
    exact hm.imp fun _ _ h => h.map g

end QuantumNetwork.Sharp
