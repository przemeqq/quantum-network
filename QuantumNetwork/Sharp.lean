import QuantumNetwork.SharpLayers
import QuantumNetwork.SharpLocal
import QuantumNetwork.SharpClique
import QuantumNetwork.Attainment
import QuantumNetwork.Seven

/-! The global reduction for the sharp gap. Every uninstantiated finite
input is an explicit hypothesis. No graph connectivity theorem is assumed. -/

namespace QuantumNetwork.Sharp
open Labels Potential
open scoped Classical

variable {X : Type} [Fintype X] {d : X → X → ℝ} {s : Finset (Frame X)}

/-- The coefficient of the minimum loss furnished by the layer count. -/
def half (n : ℕ) : ℕ := (n + 1) / 2 - 4

/-- Only minimal families without a four-clique remain in the finite base. -/
def SmallInput (d : X → X → ℝ) : Prop :=
  ∀ u : Finset (Frame X), TrianglePartition u → MinimalBad u → u.card ≤ 6 →
    ¬ HasClique u → 11 / 20 ≤ ∑ T ∈ u, refLoss d T

/-- The two inequalities from the appendix. The minimizing frame need not
belong to any proper subfamily considered later. -/
def AppendixInput (d : X → X → ℝ) (s : Finset (Frame X)) : Prop :=
  ∀ r ∈ s, (∀ Q ∈ s, refLoss d r ≤ refLoss d Q) →
    LocalBounds s d r (potential11 d r) 2 4 (11 / 20)

private theorem loss_ge_zero (hd : Admissible d) (r : Frame X) : 0 ≤ refLoss d r :=
  Labels.loss_nonneg hd _ _ _

omit [Fintype X] in
private theorem surplus {u : Finset (Frame X)} (sub : u ⊆ s)
    {q : Frame X → ℝ} {a : ℝ} (mn : ∀ Q ∈ s, a ≤ q Q) :
    (∑ T ∈ u, q T) + ((s.card : ℝ) - u.card) * a ≤ ∑ T ∈ s, q T := by
  have cmp := Finset.sum_le_sum_of_subset_of_nonneg
    (f := fun Q => q Q - a) sub (fun Q hQ _ => sub_nonneg.mpr (mn Q hQ))
  simp only [Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul] at cmp
  linarith only [cmp]

/-- For a minimal family the charge comes from the layers reaching the
three conflict triangles. No finite-base or appendix premise is used. -/
theorem minimal_pointwise (hd : Admissible d) (hs : TrianglePartition s)
    (bad : MinimalBad s) (n : 7 ≤ s.card) (path : TransportCertificates d)
    (conflict : EndpointCertificates d) {r : Frame X} (hr : r ∈ s)
    (mn : ∀ Q ∈ s, refLoss d r ≤ refLoss d Q) :
    11/20 + (half s.card : ℝ) * refLoss d r < ∑ T ∈ s, refLoss d T := by
  by_contra! low
  have pos := loss_ge_zero hd r
  have hsize : half s.card + 7 ≤ s.card := by unfold half; omega
  have slack : ((half s.card : ℝ) + 7) * refLoss d r ≤ (s.card : ℝ) * refLoss d r :=
    mul_le_mul_of_nonneg_right (by exact_mod_cast hsize) pos
  have tot := Finset.sum_le_sum (s := s) (f := fun _ => refLoss d r)
    (g := refLoss d) mn
  rw [Finset.sum_const, nsmul_eq_mul] at tot
  have small : refLoss d r ≤ 79/1000 := by linarith only [low, slack, tot]
  have budget (Q : Frame X) (hQ : Q ∈ s) : refLoss d Q + 6 * refLoss d r ≤ 11/20 := by
    have e := surplus (Finset.singleton_subset_iff.mpr hQ) mn
    simp only [Finset.sum_singleton, Finset.card_singleton, Nat.cast_one] at e
    linarith only [e, low, slack]
  obtain ⟨T, hT, U, hU, V, hV, tu, tv, uv, i, j, k, l, ij, hk, hl, eq⟩ :=
    threeTriangles hs bad.1 (colourOf d r)
  let c : Finset (Frame X) := {T,U,V}
  have sub : c ⊆ s := Finset.insert_subset hT
    (Finset.insert_subset hU (Finset.singleton_subset_iff.mpr hV))
  have card : c.card = 3 := by simp [c, tu, tv, uv]
  obtain ⟨z, hz, m, _, length, charge⟩ :=
    path_cost bad n sub card hr mn pos (base hd r)
      (fun _ h => first path hd small mn h) (fun _ h => step path small mn h pos)
  have size : half s.card + m + 6 ≤ s.card := by unfold half; omega
  have coef := mul_le_mul_of_nonneg_right
    (show (half s.card : ℝ) + m + 6 ≤ s.card by exact_mod_cast size) pos
  have split := Finset.sum_sdiff sub (f := fun Q => refLoss d Q - refLoss d r)
  have sumc : ∑ Q ∈ c, (refLoss d Q - refLoss d r) =
      (refLoss d T - refLoss d r) + ((refLoss d U - refLoss d r) +
        (refLoss d V - refLoss d r)) := by
    simp [c, tu, tv, uv]
    ring
  rw [sumc, Finset.sum_sub_distrib (s := s), Finset.sum_const, nsmul_eq_mul] at split
  have total : refLoss d T + refLoss d U + refLoss d V + 3 * refLoss d r + G d r z ≤
      11 / 20 := by linarith only [charge, split, low, coef]
  have member : (∃ h, T h = z) ∨ (∃ h, U h = z) ∨ (∃ h, V h = z) := by
    simpa [c] using hz
  apply (not_lt_of_ge total)
  exact endpoint conflict small mn hT hU hV ij hk hl eq member
    (budget T hT) (budget U hU) (budget V hV)
    (by linarith only [total, mn U hU, mn V hV])
    (by linarith only [total, mn T hT, mn V hV])
    (by linarith only [total, mn T hT, mn U hU])

omit [Fintype X] in
private theorem restrictTo (hs : TrianglePartition s) {u : Finset (Frame X)}
    (sub : u ⊆ s) : TrianglePartition u where
  inj T hT := hs.inj T (sub hT)
  meet T hT U hU := hs.meet T (sub hT) U (sub hU)

theorem finite_base (hd : Admissible d) (sm : SmallInput d)
    (hs : TrianglePartition s) (bad : MinimalBad s) (n : s.card ≤ 6) :
    11/20 ≤ ∑ T ∈ s, refLoss d T := by
  by_cases cl : HasClique s
  · exact clique_bound hs cl hd
  · exact sm s hs bad n cl

/-- The pointwise estimate, including the case when the minimum loss is zero. -/
theorem pointwise (hd : Admissible d) (hs : TrianglePartition s)
    (bad : ¬ ThreeColourable s) (n : 7 ≤ s.card) (path : TransportCertificates d)
    (conflict : EndpointCertificates d) (sm : SmallInput d) (app : AppendixInput d s)
    {r : Frame X} (hr : r ∈ s) (mn : ∀ Q ∈ s, refLoss d r ≤ refLoss d Q) :
    11/20 + max (half s.card : ℝ) ((s.card : ℝ) - 11) * refLoss d r <
      ∑ T ∈ s, refLoss d T := by
  have h11 := sumLoss_gt11 hs bad mn (app r hr mn)
  rcases max_choice (half s.card : ℝ) ((s.card : ℝ) - 11) with h | h
  · rw [h]
    rcases (loss_ge_zero hd r).eq_or_lt with zero | pos
    · rw [← zero, mul_zero] at h11 ⊢
      exact h11
    obtain ⟨u, sub, minimal⟩ := exists_minimal bad
    have hu := restrictTo hs sub
    have rest := surplus sub mn
    by_cases large : 7 ≤ u.card
    · obtain ⟨a, ha, least⟩ := Finset.exists_min_image u (refLoss d)
        (Finset.card_pos.mp (by omega))
      have hmin := minimal_pointwise hd hu minimal large path conflict ha least
      have m1 := mul_le_mul_of_nonneg_left (mn a (sub ha)) (Nat.cast_nonneg (α := ℝ) (half u.card))
      have cnt := Finset.card_le_card sub
      have coeff : half s.card + u.card ≤ half u.card + s.card := by unfold half; omega
      have m2 := mul_le_mul_of_nonneg_right
        (show (half s.card : ℝ) + u.card ≤ (half u.card : ℝ) + s.card by
          exact_mod_cast coeff) pos.le
      linarith only [rest, hmin, m1, m2]
    · have hbase := finite_base hd sm hu minimal (by omega)
      have coeff : half s.card + u.card < s.card := by unfold half; omega
      have gain := mul_lt_mul_of_pos_right
        (show (half s.card : ℝ) + u.card < s.card by exact_mod_cast coeff) pos
      linarith only [gain, rest, hbase]
  · rw [h]
    exact h11

/-- The remaining finite checks, kept separate from the graph argument. -/
structure Inputs (s : Finset (Frame X)) : Prop where
  transport : ∀ d : X → X → ℝ, Admissible d → TransportCertificates d
  endpoint : ∀ d : X → X → ℝ, Admissible d → EndpointCertificates d
  appendix : ∀ d : X → X → ℝ, Admissible d → AppendixInput d s
  small : ∀ d : X → X → ℝ, Admissible d → SmallInput d

theorem strict_gap (inputs : Inputs s) (hs : TrianglePartition s)
    (bad : ¬ ThreeColourable s) (n : 7 ≤ s.card) :
    partitionKappa s < 9 * (s.card : ℝ) / 4 - 11/20 := by
  apply partitionKappa_lt_of_sumLoss_gt
  intro d hd
  obtain ⟨r, hr, mn⟩ := Finset.exists_min_image s (refLoss d) (Finset.card_pos.mp (by omega))
  have hp := pointwise hd hs bad n (inputs.transport d hd) (inputs.endpoint d hd)
    (inputs.small d hd) (inputs.appendix d hd) hr mn
  have pos := le_trans (Nat.cast_nonneg (α := ℝ) (half s.card))
    (le_max_left _ ((s.card : ℝ) - 11))
  exact lt_of_le_of_lt (le_add_of_nonneg_right (mul_nonneg pos (loss_ge_zero hd r))) hp

theorem uniform_gap (inputs : Inputs s) (hs : TrianglePartition s)
    (bad : ¬ ThreeColourable s) :
    partitionKappa s ≤ 9 * (s.card : ℝ) / 4 - 11/20 := by
  by_cases large : 7 ≤ s.card
  · exact (strict_gap inputs hs bad large).le
  apply partitionKappa_le_of_sumLoss_ge
  intro d hd
  obtain ⟨u, sub, hu⟩ := exists_minimal bad
  have sz := Finset.card_le_card sub
  exact (finite_base hd (inputs.small d hd) (restrictTo hs sub) hu (by omega)).trans
    (Finset.sum_le_sum_of_subset_of_nonneg sub (fun T _ _ => loss_ge_zero hd T))

/-- The tensor implication is conditional on the external comparison with κ_P. -/
theorem tensor_gap (inputs : Inputs s) (hs : TrianglePartition s)
    (bad : ¬ ThreeColourable s) {τ : ℝ} (transfer : τ ≤ partitionKappa s) :
    11/20 ≤ 9 * (s.card : ℝ) / 4 - τ := by
  linarith only [uniform_gap inputs hs bad, transfer]

end QuantumNetwork.Sharp
