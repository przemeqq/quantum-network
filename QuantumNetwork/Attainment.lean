import QuantumNetwork.Gap
import QuantumNetwork.Matching
import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Topology.Order.Compact

/-! The feasible distances form a compact set, so a strict loss bound applies
at a maximizing distance as well. -/
namespace QuantumNetwork.Sharp
open Slot
variable {X : Type}

private theorem continuous_coord (i j : X) :
    Continuous (fun d : X → X → ℝ => d i j) :=
  continuous_apply_apply i j

private theorem closed_forall {D A : Type*} [TopologicalSpace D] {p : A → D → Prop}
    (h : ∀ a, IsClosed {d | p a d}) : IsClosed {d | ∀ a, p a d} := by
  rw [Set.setOf_forall]
  exact isClosed_iInter h

variable [Fintype X]

private theorem admissible_closed : IsClosed {d : X → X → ℝ | Admissible d} := by
  have pos : IsClosed {d : X → X → ℝ | ∀ i j, 0 ≤ d i j} :=
    closed_forall fun i => closed_forall fun j => isClosed_le continuous_const (continuous_coord i j)
  have diag : IsClosed {d : X → X → ℝ | ∀ i, d i i = 0} :=
    closed_forall fun i => isClosed_eq (continuous_coord i i) continuous_const
  have sym : IsClosed {d : X → X → ℝ | ∀ i j, d i j = d j i} :=
    closed_forall fun i => closed_forall fun j => isClosed_eq (continuous_coord i j) (continuous_coord j i)
  have tri : IsClosed {d : X → X → ℝ | ∀ i j k, d i k ≤ d i j + d j k} :=
    closed_forall fun i => closed_forall fun j => closed_forall fun k =>
      isClosed_le (continuous_coord i k) ((continuous_coord i j).add (continuous_coord j k))
  have pt : IsClosed {d : X → X → ℝ |
      ∀ i j k l, d i j * d k l ≤ d i k * d j l + d i l * d j k} :=
    closed_forall fun i => closed_forall fun j => closed_forall fun k => closed_forall fun l =>
      isClosed_le ((continuous_coord i j).mul (continuous_coord k l))
        (((continuous_coord i k).mul (continuous_coord j l)).add
          ((continuous_coord i l).mul (continuous_coord j k)))
  have mass : IsClosed {d : X → X → ℝ |
      ∀ w : X → ℝ, (∀ i, 0 ≤ w i) → 2 * form d w w ≤ (∑ i, w i)^2} := by
    apply closed_forall
    intro w
    by_cases hw : ∀ i, 0 ≤ w i
    · have hcont : Continuous fun d : X → X → ℝ => 2 * form d w w := by
        apply continuous_const.mul
        unfold form
        exact continuous_finset_sum _ (fun i _ =>
          continuous_finset_sum _ (fun j _ => continuous_const.mul (continuous_coord i j)))
      convert isClosed_le hcont (continuous_const (y := (∑ i, w i)^2)) using 1
      ext d
      exact ⟨fun h => h hw, fun h _ => h⟩
    · simp [hw]
  convert pos.inter (diag.inter (sym.inter (tri.inter (pt.inter mass)))) using 1
  ext d
  simp only [Set.mem_setOf_eq, Set.mem_inter_iff]
  exact ⟨fun h => ⟨h.pos, h.diag, h.sym, h.tri, h.pt, h.mass⟩,
    fun ⟨hp, hd, hs, ht, hpt, hm⟩ => ⟨hp, hd, hs, ht, hpt, hm⟩⟩

private theorem admissible_compact : IsCompact {d : X → X → ℝ | Admissible d} := by
  apply (isCompact_Icc (α := X → X → ℝ) (a := 0) (b := 1)).of_isClosed_subset admissible_closed
  intro d hd
  change Admissible d at hd
  refine ⟨hd.pos, fun i j => ?_⟩
  -- The mass test on two points bounds every distance by one.
  have h := hd.space.mass i j j j j 1 1 0 0 0
    (by norm_num) (by norm_num) le_rfl le_rfl le_rfl
  change d i j ≤ 1
  norm_num [Admissible.space] at h
  linarith only [h]

omit [Fintype X] in
private theorem continuous_partitionScore (s : Finset (Frame X)) :
    Continuous (partitionScore s) := by
  unfold partitionScore
  exact continuous_finset_sum _ fun T _ =>
    ((continuous_coord (T O) (T I)).add (continuous_coord (T O) (T S))).add
      (continuous_coord (T I) (T S))

/-- Every finite triangle objective has an admissible maximizing distance. -/
theorem partitionKappa_attained (s : Finset (Frame X)) :
    ∃ d : X → X → ℝ, Admissible d ∧ partitionScore s d = partitionKappa s := by
  have nonempty : {d : X → X → ℝ | Admissible d}.Nonempty := by
    refine ⟨fun _ _ => 0, ⟨?_, ?_, ?_, ?_, ?_, ?_⟩⟩
    · intros
      exact le_rfl
    · intros
      rfl
    · intros
      rfl
    · intros
      simp
    · intros
      simp
    · intro w _
      simpa [form] using sq_nonneg (∑ i, w i)
  obtain ⟨d, hd, hmax⟩ := admissible_compact.exists_isMaxOn nonempty
    (continuous_partitionScore s).continuousOn
  refine ⟨d, hd, ?_⟩
  symm
  apply IsGreatest.csSup_eq
  refine ⟨⟨d, hd, rfl⟩, ?_⟩
  rintro _ ⟨e, he, rfl⟩
  exact isMaxOn_iff.mp hmax e he

private theorem sum_refLoss_eq {d : X → X → ℝ} (hd : Admissible d) (s : Finset (Frame X)) :
    ∑ T ∈ s, Labels.refLoss d T = 9 * (s.card : ℝ) / 4 - partitionScore s d := by
  have perimeter (T : Frame X) :
      d (T I) (T O) + d (T I) (T S) + d (T O) (T S) =
        d (T O) (T I) + d (T O) (T S) + d (T I) (T S) := by
    rw [hd.sym (T I) (T O), add_right_comm]
  simp only [Labels.refLoss, Labels.loss, perimeter, partitionScore,
    Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul]
  ring

theorem partitionKappa_le_of_sumLoss_ge {s : Finset (Frame X)} {c : ℝ}
    (h : ∀ d : X → X → ℝ, Admissible d → c ≤ ∑ T ∈ s, Labels.refLoss d T) :
    partitionKappa s ≤ 9 * (s.card : ℝ) / 4 - c := by
  obtain ⟨d, hd, hscore⟩ := partitionKappa_attained s
  have bound := h d hd
  rw [sum_refLoss_eq hd, hscore] at bound
  linarith only [bound]

theorem partitionKappa_lt_of_sumLoss_gt {s : Finset (Frame X)} {c : ℝ}
    (h : ∀ d : X → X → ℝ, Admissible d → c < ∑ T ∈ s, Labels.refLoss d T) :
    partitionKappa s < 9 * (s.card : ℝ) / 4 - c := by
  obtain ⟨d, hd, hscore⟩ := partitionKappa_attained s
  have bound := h d hd
  rw [sum_refLoss_eq hd, hscore] at bound
  linarith only [bound]

end QuantumNetwork.Sharp
