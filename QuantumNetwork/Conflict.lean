import QuantumNetwork.Matching

/-! A single conflict suffices from seven triangles on. Two disjoint
conflicts suffice for the interpolated bound in the cubic paper.
The combinatorial parity argument for general cubic graphs is on paper. -/
namespace QuantumNetwork.Labels
open Slot Classical
variable {X : Type}

def Clash (c : Frame X → Frame Slot) (a b : Frame X) : Prop :=
  a ≠ b ∧ ∃ i j, a i = b j ∧ c a i ≠ c b j

def TwoConflicts (s : Finset (Frame X)) : Prop :=
  ∀ c : Frame X → Frame Slot, (∀ a ∈ s, Function.Injective (c a)) →
    ∃ a ∈ s, ∃ b ∈ s, ∃ u ∈ s, ∃ v ∈ s,
      Clash c a b ∧ Clash c u v ∧ a ≠ u ∧ a ≠ v ∧ b ≠ u ∧ b ≠ v

private theorem clashExists {s : Finset (Frame X)} (hs : TrianglePartition s)
    (bad : ¬ThreeColourable s) (c : Frame X → Frame Slot)
    (inj : ∀ a ∈ s, Function.Injective (c a)) :
    ∃ a ∈ s, ∃ b ∈ s, Clash c a b := by
  by_contra no
  apply bad
  let used (x : X) (k : Slot) := ∃ a ∈ s, ∃ i, a i = x ∧ c a i = k
  let f (x : X) := if h : ∃ k, used x k then Classical.choose h else I
  have lab (a : Frame X) (ha : a ∈ s) (i : Slot) : f (a i) = c a i := by
    have occ : ∃ k, used (a i) k := ⟨_, a, ha, i, rfl, rfl⟩
    unfold f
    rw [dif_pos occ]
    obtain ⟨b,hb,j,e,g⟩ := Classical.choose_spec occ
    rw [← g]
    by_cases same : b = a
    · subst b
      exact congrArg (c a) (hs.inj a ha e)
    · exact Classical.byContradiction fun ne => no ⟨b,hb,a,ha,same,j,i,e,ne⟩
  refine ⟨f, fun a ha i j e => inj a ha ?_⟩
  exact (lab a ha i).symm.trans (e.trans (lab a ha j))

variable [Fintype X] {d : X → X → ℝ} (h : Admissible d)

include h in
private theorem labelled (s : Finset (Frame X)) (r : Frame X)
    (mn : ∀ a ∈ s, refLoss d r ≤ refLoss d a) :
    ∃ c : Frame X → Frame Slot, (∀ a ∈ s, Function.Injective (c a)) ∧
      ∀ a ∈ s, ∀ b ∈ s, Clash c a b →
        1/4 ≤ refLoss d a + refLoss d b + 3*refLoss d r ∧
        3/10 ≤ refLoss d a + refLoss d b + 5*refLoss d r := by
  have ready (a : Frame X) : ∃ f : Frame Slot, a ∈ s →
      Function.Injective f ∧ ∀ i, Paid d r (refLoss d a) (a i) (f i) := by
    by_cases ha : a ∈ s
    · obtain ⟨i,j,k,p,e,g,w⟩ := assign h r (a I) (a O) (a S) (mn a ha)
      refine ⟨frame i j k, fun _ => ⟨?_,?_⟩⟩
      · intro u v
        cases u <;> cases v <;> simp [frame, p.1, p.2.1, p.2.2, p.1.symm, p.2.1.symm, p.2.2.symm]
      · intro u
        cases u
        · exact e
        · exact g
        · exact w
    · exact ⟨id,fun inS => (ha inS).elim⟩
  let c := fun a => Classical.choose (ready a)
  have hc := fun a => Classical.choose_spec (ready a)
  refine ⟨c,fun a ha => (hc a ha).1,?_⟩
  rintro a ha b hb ⟨_,i,j,eq,ne⟩
  have ax := (hc a ha).2 i
  rw [eq] at ax
  exact conflict ax ((hc b hb).2 j) ne

omit [Fintype X] in
private theorem reference (s : Finset (Frame X)) (n : 0 < s.card) (d : X → X → ℝ) :
    ∃ r ∈ s, ∀ a ∈ s, refLoss d r ≤ refLoss d a :=
  Finset.exists_min_image s (refLoss d) (Finset.card_pos.mp n)

private theorem convert_bound (s : Finset (Frame X)) (x : ℝ)
    (b : ∀ d : X → X → ℝ, Admissible d → x ≤ ∑ a ∈ s, refLoss d a) :
    partitionKappa s ≤ 9 * (s.card:ℝ) / 4 - x := by
  apply csSup_le
  · have z : Admissible (fun (_ _ : X) => (0 : ℝ)) := by
      constructor
      · intros; exact le_rfl
      · intros; rfl
      · intros; rfl
      · intros; simp
      · intros; simp
      · intro w _; simpa [form] using sq_nonneg (∑ i, w i)
    exact ⟨_,_,z,rfl⟩
  rintro _ ⟨d,h,rfl⟩
  have e (a : Frame X) : refLoss d a = 9/4 - (d (a O) (a I) + d (a O) (a S) + d (a I) (a S)) := by
    rw [refLoss, loss, h.sym (a I) (a O)]
    ring
  have v := b d h
  simp only [e, Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul] at v
  unfold partitionScore
  linarith only [v]

theorem uniformLarge (s : Finset (Frame X)) (hs : TrianglePartition s)
    (bad : ¬ThreeColourable s) (n : 7 ≤ s.card) :
    partitionKappa s ≤ 9*(s.card:ℝ)/4 - 3/10 := by
  apply convert_bound
  intro d hd
  obtain ⟨r,_,mn⟩ := reference s (by omega) d
  obtain ⟨c,inj,prices⟩ := labelled hd s r mn
  obtain ⟨a,ha,b,hb,ab⟩ := clashExists hs bad c inj
  have sub : ({a,b}:Finset _) ⊆ s :=
    Finset.insert_subset ha (Finset.singleton_subset_iff.mpr hb)
  have u := Finset.sum_le_sum_of_subset_of_nonneg (f := fun t => refLoss d t - refLoss d r)
    sub (fun t ht _ => sub_nonneg.mpr (mn t ht))
  rw [Finset.sum_insert (by simpa using ab.1), Finset.sum_singleton, Finset.sum_sub_distrib,
      Finset.sum_const, nsmul_eq_mul] at u
  have hp : 0 ≤ refLoss d r := loss_nonneg hd _ _ _
  have ge : (7:ℝ) ≤ s.card := by exact_mod_cast n
  linarith only [u, (prices a ha b hb ab).2, mul_le_mul_of_nonneg_right ge hp]

theorem twoPairBound (s : Finset (Frame X)) (pairs : TwoConflicts s) (n : 10 ≤ s.card) :
    partitionKappa s ≤ 9*(s.card:ℝ)/4 - min (((s.card:ℝ)+10)/40) (3/5) := by
  apply convert_bound
  intro d hd
  obtain ⟨r,_,mn⟩ := reference s (by omega) d
  obtain ⟨c,inj,prices⟩ := labelled hd s r mn
  obtain ⟨a,ha,b,hb,u,hu,v,hv,ab,uv,au,av,bu,bv⟩ := pairs c inj
  have sub : ({a,b,u,v}:Finset _) ⊆ s :=
    Finset.insert_subset ha (Finset.insert_subset hb (Finset.insert_subset hu
      (Finset.singleton_subset_iff.mpr hv)))
  have w := Finset.sum_le_sum_of_subset_of_nonneg (f := fun t => refLoss d t - refLoss d r)
    sub (fun t ht _ => sub_nonneg.mpr (mn t ht))
  rw [Finset.sum_insert (by simp [ab.1,au,av]), Finset.sum_insert (by simp [bu,bv]),
      Finset.sum_insert (by simpa using uv.1), Finset.sum_singleton,
      Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul] at w
  have hp : 0 ≤ refLoss d r := loss_nonneg hd _ _ _
  have ge : (10:ℝ) ≤ s.card := by exact_mod_cast n
  obtain ⟨l1,l2⟩ := prices a ha b hb ab
  obtain ⟨r1,r2⟩ := prices u hu v hv uv
  rcases le_total (14:ℝ) (s.card:ℝ) with big|small
  · apply le_trans (min_le_right _ _)
    linarith only [w,l2,r2,mul_le_mul_of_nonneg_right big hp]
  · apply le_trans (min_le_left _ _)
    rcases le_total (refLoss d r) (1/40) with low|high
    · linarith only [w,l2,r2,mul_nonneg (sub_nonneg.mpr small) (sub_nonneg.mpr low)]
    · linarith only [w,l1,r1,mul_nonneg (sub_nonneg.mpr ge) (sub_nonneg.mpr high)]

end QuantumNetwork.Labels
