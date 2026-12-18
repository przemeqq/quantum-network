import QuantumNetwork.Core7
import QuantumNetwork.Core10
import QuantumNetwork.Matching

namespace QuantumNetwork.Sharp

open Slot
open Labels (loss refLoss)

variable {X : Type}

/-- Four distinct vertices whose six edges occur in the triangle family. -/
def HasClique (s : Finset (Frame X)) : Prop :=
  ∃ v : Fin 4 → X, Function.Injective v ∧
    ∀ i j, i ≠ j → ∃ T ∈ s, v i ∈ Set.range T ∧ v j ∈ Set.range T

private theorem unique_edge {s : Finset (Frame X)} (hs : TrianglePartition s)
    {T U : Frame X} (hT : T ∈ s) (hU : U ∈ s) {x y : X} (ne : x ≠ y)
    (tx : x ∈ Set.range T) (ty : y ∈ Set.range T)
    (ux : x ∈ Set.range U) (uy : y ∈ Set.range U) : T = U := by
  obtain ⟨i, hi⟩ := tx
  obtain ⟨j, hj⟩ := ty
  obtain ⟨k, hk⟩ := ux
  obtain ⟨l, hl⟩ := uy
  by_contra different
  have eq := hs.meet T hT U hU different i k j l (hi.trans hk.symm) (hj.trans hl.symm)
  exact ne (hi.symm.trans ((congrArg T eq).trans hj))

private theorem fourth : ∀ i j k : Fin 4, ∃ l, i ≠ l ∧ j ≠ l ∧ k ≠ l := by decide

private theorem third : ∀ i j : Slot, i ≠ j → ∃ k, Labels.rainbow i j k := by
  intro i j ne
  cases i <;> cases j <;> first
  | contradiction
  | exact ⟨I, by decide⟩
  | exact ⟨O, by decide⟩
  | exact ⟨S, by decide⟩

private theorem slot_covered {i j k : Slot} (h : Labels.rainbow i j k) (p : Slot) :
    p = i ∨ p = j ∨ p = k := by
  revert h
  cases i <;> cases j <;> cases k <;> cases p <;> decide

private theorem triangle_covered {T : Frame X} {x y z p : X}
    (xy : x ≠ y) (xz : x ≠ z) (yz : y ≠ z)
    (hx : x ∈ Set.range T) (hy : y ∈ Set.range T) (hz : z ∈ Set.range T)
    (hp : p ∈ Set.range T) : p = x ∨ p = y ∨ p = z := by
  obtain ⟨i, rfl⟩ := hx
  obtain ⟨j, rfl⟩ := hy
  obtain ⟨k, rfl⟩ := hz
  obtain ⟨l, rfl⟩ := hp
  rcases slot_covered ⟨fun h => xy (congrArg T h), fun h => xz (congrArg T h),
      fun h => yz (congrArg T h)⟩ l with h | h | h
  · exact Or.inl (congrArg T h)
  · exact Or.inr (Or.inl (congrArg T h))
  · exact Or.inr (Or.inr (congrArg T h))

variable [Fintype X] {d : X → X → ℝ}

private theorem permuted_loss (hd : Admissible d) (T : Frame X) {i j k : Slot}
    (h : Labels.rainbow i j k) : refLoss d T = loss d (T i) (T j) (T k) := by
  cases i <;> cases j <;> cases k <;> first
  | exact absurd h (by decide)
  | simp only [refLoss, loss, hd.sym] <;> ring

private theorem loss_on_triangle (hd : Admissible d) {T : Frame X} {x y z : X}
    (xy : x ≠ y) (xz : x ≠ z) (yz : y ≠ z)
    (hx : x ∈ Set.range T) (hy : y ∈ Set.range T) (hz : z ∈ Set.range T) :
    refLoss d T = loss d x y z := by
  obtain ⟨i, rfl⟩ := hx
  obtain ⟨j, rfl⟩ := hy
  obtain ⟨k, rfl⟩ := hz
  exact permuted_loss hd T ⟨fun h => xy (congrArg T h), fun h => xz (congrArg T h),
    fun h => yz (congrArg T h)⟩

private theorem complete_edge (hd : Admissible d) {T : Frame X} {x y : X}
    (xy : x ≠ y) (hx : x ∈ Set.range T) (hy : y ∈ Set.range T) :
    ∃ z, refLoss d T = loss d x y z := by
  obtain ⟨i, rfl⟩ := hx
  obtain ⟨j, rfl⟩ := hy
  obtain ⟨k, hk⟩ := third i j (fun h => xy (congrArg T h))
  exact ⟨T k, permuted_loss hd T hk⟩

private theorem sum_core_le {s : Finset (Frame X)} (hd : Admissible d)
    (core : List (Frame X)) (nodup : core.Nodup)
    (mem : ∀ T ∈ core, T ∈ s) :
    (core.map (refLoss d)).sum ≤ ∑ T ∈ s, refLoss d T := by
  classical
  rw [← List.sum_toFinset _ nodup]
  exact Finset.sum_le_sum_of_subset_of_nonneg
    (fun T hT => mem T (List.mem_toFinset.mp hT))
    (fun T _ _ => Labels.loss_nonneg hd _ _ _)

/-- A four-clique contains one of the two certified cores. -/
theorem clique_bound {s : Finset (Frame X)} (hs : TrianglePartition s) (h : HasClique s)
    (hd : Admissible d) : 11/20 ≤ ∑ T ∈ s, refLoss d T := by
  obtain ⟨v, vi, edge⟩ := h
  have different {i j} (hij : i ≠ j) : v i ≠ v j := fun e => hij (vi e)
  have complete {i j} (ne : i ≠ j) :
      ∃ T ∈ s, v i ∈ Set.range T ∧ v j ∈ Set.range T ∧
        ∃ z, refLoss d T = loss d (v i) (v j) z := by
    obtain ⟨T, hT, hi, hj⟩ := edge i j ne
    exact ⟨T, hT, hi, hj, complete_edge hd (different ne) hi hj⟩
  by_cases internal : ∃ T ∈ s, ∃ i j k : Fin 4, i ≠ j ∧ i ≠ k ∧ j ≠ k ∧
      v i ∈ Set.range T ∧ v j ∈ Set.range T ∧ v k ∈ Set.range T
  · obtain ⟨T, hT, i, j, k, ij, ik, jk, ti, tj, tk⟩ := internal
    obtain ⟨l, il, jl, kl⟩ := fourth i j k
    have outside : v l ∉ Set.range T := by
      intro tl
      rcases triangle_covered (different ij) (different ik) (different jk) ti tj tk tl with e | e | e
      · exact different il e.symm
      · exact different jl e.symm
      · exact different kl e.symm
    obtain ⟨U, hU, ui, ul, a, ua⟩ := complete il
    obtain ⟨V, hV, vj, vl, b, vb⟩ := complete jl
    obtain ⟨W, hW, wk, wl, c, wc⟩ := complete kl
    have separate {Q : Frame X} (ql : v l ∈ Set.range Q) : T ≠ Q := by
      rintro rfl
      exact outside ql
    have spokes {Q R : Frame X} {m n} (hq : Q ∈ s) (mn : m ≠ n)
        (tm : v m ∈ Set.range T) (tn : v n ∈ Set.range T)
        (qm : v m ∈ Set.range Q) (rn : v n ∈ Set.range R)
        (ql : v l ∈ Set.range Q) : Q ≠ R := by
      rintro rfl
      exact separate ql (unique_edge hs hT hq (different mn) tm tn qm rn)
    have bound := sum_core_le (s := s) hd [T, U, V, W]
      (by simp [separate ul, separate vl, separate wl, spokes hU ij ti tj ui vj ul,
        spokes hU ik ti tk ui wk ul, spokes hV jk tj tk vj wk vl])
      (by simp [hT, hU, hV, hW])
    let f (n : ℕ) := [v i, v j, v k, v l, a, b, c][n]?.getD (v i)
    have cert := core7 hd f
    norm_num [f] at cert
    have tloss := loss_on_triangle hd (different ij) (different ik) (different jk) ti tj tk
    simp only [List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, tloss,
      ua, vb, wc, loss] at bound
    linarith only [bound, cert]
  · push_neg at internal
    obtain ⟨T01, h01, t01a, t01b, a, aLoss⟩ := complete (i := 0) (j := 1) (by decide)
    obtain ⟨T02, h02, t02a, t02b, b, bLoss⟩ := complete (i := 0) (j := 2) (by decide)
    obtain ⟨T03, h03, t03a, t03b, c, cLoss⟩ := complete (i := 0) (j := 3) (by decide)
    obtain ⟨T12, h12, t12a, t12b, e, eLoss⟩ := complete (i := 1) (j := 2) (by decide)
    obtain ⟨T13, h13, t13a, t13b, g, gLoss⟩ := complete (i := 1) (j := 3) (by decide)
    obtain ⟨T23, h23, t23a, t23b, p, pLoss⟩ := complete (i := 2) (j := 3) (by decide)
    have separate {T U : Frame X} {i j k : Fin 4} (hT : T ∈ s)
        (ij : i ≠ j) (ik : i ≠ k) (jk : j ≠ k)
        (ti : v i ∈ Set.range T) (tj : v j ∈ Set.range T) (uk : v k ∈ Set.range U) :
        T ≠ U := by
      rintro rfl
      exact internal T hT i j k ij ik jk ti tj uk
    have nodup : [T01, T02, T03, T12, T13, T23].Nodup := by
      simp only [List.nodup_cons, List.mem_nil_iff, List.nodup_nil, List.mem_cons,
        or_false, not_or, not_false_eq_true, and_true]
      exact ⟨⟨separate h01 (by decide) (by decide) (by decide) t01a t01b t02b,
          separate h01 (by decide) (by decide) (by decide) t01a t01b t03b,
          separate h01 (by decide) (by decide) (by decide) t01a t01b t12b,
          separate h01 (by decide) (by decide) (by decide) t01a t01b t13b,
          separate h01 (by decide) (by decide) (by decide) t01a t01b t23a⟩,
        ⟨separate h02 (by decide) (by decide) (by decide) t02a t02b t03b,
          separate h02 (by decide) (by decide) (by decide) t02a t02b t12a,
          separate h02 (by decide) (by decide) (by decide) t02a t02b t13a,
          separate h02 (by decide) (by decide) (by decide) t02a t02b t23b⟩,
        ⟨separate h03 (by decide) (by decide) (by decide) t03a t03b t12a,
          separate h03 (by decide) (by decide) (by decide) t03a t03b t13a,
          separate h03 (by decide) (by decide) (by decide) t03a t03b t23a⟩,
        ⟨separate h12 (by decide) (by decide) (by decide) t12a t12b t13b,
          separate h12 (by decide) (by decide) (by decide) t12a t12b t23b⟩,
        separate h13 (by decide) (by decide) (by decide) t13a t13b t23a⟩
    have bound := sum_core_le (s := s) hd _ nodup (by simp [h01, h02, h03, h12, h13, h23])
    let f (n : ℕ) := [v 0, v 1, v 2, v 3, a, b, c, e, g, p][n]?.getD (v 0)
    have cert := core10 hd f
    norm_num [f] at cert
    simp only [List.map_cons, List.map_nil, List.sum_cons, List.sum_nil,
      aLoss, bLoss, cLoss, eLoss, gLoss, pLoss, loss] at bound
    linarith only [bound, cert]

end QuantumNetwork.Sharp
