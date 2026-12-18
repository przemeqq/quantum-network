import QuantumNetwork.SharpCut

namespace QuantumNetwork.Sharp

variable {X : Type}

open scoped Classical

/-- Grow a ball of frames around a minimum-cost frame. Each layer that
avoids the three target frames contains at least two new frames. -/
theorem path_cost {s c : Finset (Frame X)} (bad : MinimalBad s)
    (n : 7 ≤ s.card) (cs : c ⊆ s) (nc : c.card = 3)
    {r : Frame X} (hr : r ∈ s) {q : Frame X → ℝ} {G : X → ℝ}
    (mn : ∀ T ∈ s, q r ≤ q T) (pos : 0 ≤ q r)
    (base : ∀ i, G (r i) = q r)
    (first : ∀ T ∈ s, Touch r T → ∀ i, G (T i) ≤ q T)
    (step : ∀ T ∈ s, ∀ i j, G (T i) ≤ q T + G (T j)) :
    ∃ z : X, (∃ T ∈ c, ∃ i, T i = z) ∧
      ∃ k : ℕ, 1 ≤ k ∧ 2 * k + 4 ≤ s.card ∧
        G z ≤ (k : ℝ) * q r + ∑ T ∈ s \ c, (q T - q r) := by
  classical
  let e (T : Frame X) := q T - q r
  have enonneg (T : Frame X) (hT : T ∈ s) : 0 ≤ e T := sub_nonneg.mpr (mn T hT)
  let d := s \ c
  have ds : d ⊆ s := Finset.sdiff_subset
  have card_d : d.card + 3 = s.card := by
    change (s \ c).card + 3 = s.card
    rw [Finset.card_sdiff_of_subset cs, nc]
    have := Finset.card_le_card cs
    omega
  have cne : c.Nonempty := Finset.card_pos.mp (by omega)
  have sum_mono {a b : Finset (Frame X)} (ab : a ⊆ b) (bs : b ⊆ s) :
      ∑ T ∈ a, e T ≤ ∑ T ∈ b, e T :=
    Finset.sum_le_sum_of_subset_of_nonneg ab (fun T hT _ => enonneg T (bs hT))
  have direct (i : Slot) (hi : ∃ T ∈ c, ∃ j, T j = r i) :
      ∃ z : X, (∃ T ∈ c, ∃ j, T j = z) ∧
        ∃ k : ℕ, 1 ≤ k ∧ 2 * k + 4 ≤ s.card ∧
          G z ≤ (k : ℝ) * q r + ∑ T ∈ d, e T := by
    refine ⟨r i, hi, 1, by decide, by omega, ?_⟩
    have hsum : 0 ≤ ∑ T ∈ d, e T := Finset.sum_nonneg fun T hT => enonneg T (ds hT)
    simpa [base] using hsum
  let boundary (a : Finset (Frame X)) :=
    s.filter fun T => T ∉ a ∧ ∃ P ∈ a, Touch P T
  have grow (a : Finset (Frame X)) (ane : a.Nonempty) (ad : a ⊆ d)
      (avoid : ¬ ∃ P ∈ a, ∃ T ∈ c, Touch P T) :
      a ∪ boundary a ⊆ d ∧ a.card + 2 ≤ (a ∪ boundary a).card ∧
        ∀ T ∈ boundary a, T ∉ a ∧ ∃ P ∈ a, Touch P T := by
    have bs : boundary a ⊆ s := Finset.filter_subset _ _
    have outside {T : Frame X} (hT : T ∈ boundary a) :
        T ∉ a ∧ ∃ P ∈ a, Touch P T := (Finset.mem_filter.mp hT).2
    have bd : boundary a ⊆ d := by
      intro T hT
      obtain ⟨_, P, hP, hPT⟩ := outside hT
      exact Finset.mem_sdiff.mpr ⟨bs hT, fun hc => avoid ⟨P, hP, T, hc, hPT⟩⟩
    obtain ⟨t, ht⟩ := cne
    have out : ∃ t ∈ s, t ∉ a ∧ t ∉ boundary a :=
      ⟨t, cs ht, fun ha => (Finset.mem_sdiff.mp (ad ha)).2 ht,
        fun hb => (Finset.mem_sdiff.mp (bd hb)).2 ht⟩
    have twice := two_neighbors bad ane (ad.trans ds) bs out (by
      intro P hP T hT hPT
      by_cases hTa : T ∈ a
      · exact Or.inl hTa
      · exact Or.inr (Finset.mem_filter.mpr ⟨hT, hTa, P, hP, hPT⟩))
    have hdis : Disjoint a (boundary a) :=
      Finset.disjoint_left.mpr fun _ ha hb => (outside hb).1 ha
    refine ⟨Finset.union_subset ad bd, ?_, fun _ hT => outside hT⟩
    rw [Finset.card_union_of_disjoint hdis]
    omega
  let result := ∃ z : X, (∃ T ∈ c, ∃ i, T i = z) ∧
    ∃ k : ℕ, 1 ≤ k ∧ 2 * k + 4 ≤ s.card ∧
      G z ≤ (k : ℝ) * q r + ∑ T ∈ d, e T
  have go (remaining : ℕ) (a : Finset (Frame X)) (ad : a ⊆ d)
      (rem : d.card - a.card = remaining) (m : ℕ) (hm : 1 ≤ m)
      (count : 2 * m + 1 ≤ a.card)
      (cost : ∀ T ∈ a, ∀ i, G (T i) ≤ (m : ℝ) * q r + ∑ P ∈ a, e P) :
      result := by
    induction remaining using Nat.strong_induction_on generalizing a m with
    | h remaining ih =>
      by_cases reach : ∃ P ∈ a, ∃ T ∈ c, Touch P T
      · obtain ⟨P, hP, T, hT, i, j, eq⟩ := reach
        have hcard := Finset.card_le_card ad
        exact ⟨P i, ⟨T, hT, j, eq.symm⟩, m, hm, by omega,
          (cost P hP i).trans (add_le_add_left (sum_mono ad ds) _)⟩
      · obtain ⟨ud, uc, outside⟩ := grow a
          (Finset.card_pos.mp (by omega)) ad reach
        have ua : a ⊆ a ∪ boundary a := Finset.subset_union_left
        have hcard := Finset.card_le_card ud
        apply ih (d.card - (a ∪ boundary a).card) (by omega)
          (a ∪ boundary a) ud rfl (m + 1) (by omega) (by omega)
        intro T hT i
        rcases Finset.mem_union.mp hT with ha | hb
        · have hs := sum_mono ua (ud.trans ds)
          push_cast
          linarith [cost T ha i]
        · obtain ⟨hna, P, hP, j, k, eq⟩ := outside T hb
          have hin : insert T a ⊆ a ∪ boundary a :=
            Finset.insert_subset_iff.mpr ⟨hT, ua⟩
          have hs := sum_mono hin (ud.trans ds)
          rw [Finset.sum_insert hna] at hs
          change q T - q r + (∑ P ∈ a, e P) ≤ _ at hs
          have ht := step T (ds (ud hT)) i k
          rw [← eq] at ht
          push_cast
          linarith [cost P hP j]
  by_cases rc : r ∈ c
  · exact direct Slot.I ⟨r, rc, Slot.I, rfl⟩
  by_cases reach : ∃ P ∈ ({r} : Finset (Frame X)), ∃ T ∈ c, Touch P T
  · obtain ⟨P, hP, T, hT, i, j, eq⟩ := reach
    have hPr := Finset.mem_singleton.mp hP
    subst P
    exact direct i ⟨T, hT, j, eq.symm⟩
  · have rd : ({r} : Finset (Frame X)) ⊆ d :=
      Finset.singleton_subset_iff.mpr (Finset.mem_sdiff.mpr ⟨hr, rc⟩)
    obtain ⟨ud, uc, outside⟩ := grow {r} (Finset.singleton_nonempty r) rd reach
    simp only [Finset.card_singleton] at uc
    apply go _ _ ud rfl 1 (by decide) uc
    intro T hT i
    have hsum := sum_mono (Finset.singleton_subset_iff.mpr hT) (ud.trans ds)
    rw [Finset.sum_singleton] at hsum
    have bound : G (T i) ≤ q T := by
      rcases Finset.mem_union.mp hT with hTr | hb
      · have eq := Finset.mem_singleton.mp hTr
        subst T
        rw [base]
      · obtain ⟨_, P, hP, touch⟩ := outside T hb
        have eq := Finset.mem_singleton.mp hP
        subst P
        exact first T (ds (ud hT)) touch i
    change q T - q r ≤ _ at hsum
    simp only [Nat.cast_one, one_mul]
    linarith

end QuantumNetwork.Sharp
