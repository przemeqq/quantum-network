import QuantumNetwork.SharpSuite
import QuantumNetwork.SharpEndpointLink
import QuantumNetwork.SharpTransportLink
import QuantumNetwork.SharpAppendixLink

/-! Connect the seventeen fixed systems to the geometric theorem. -/
namespace QuantumNetwork.Sharp
open Labels

variable {X : Type} [Fintype X] {d : X → X → ℝ} {s : Finset (Frame X)}

theorem Certified.local_bounds (proof : Certified) (hd : Admissible d) :
    TransportCertificates d ∧ EndpointCertificates d ∧ AppendixInput d s := by
  have roots := proof.excludes hd
  simp only [allRoots, List.forall_mem_cons, List.not_mem_nil, false_implies,
    implies_true, and_true] at roots
  obtain ⟨a0, a1, b0, b1, u1, t30, t31, t50, t51, u2, v40, v41, t00, u, a, b, c⟩ := roots
  exact ⟨transport_link hd a0 a1 b0 b1,
    endpoint_link hd u1 t30 t31 t50 t51 u2 v40 v41 t00, appendix_link hd u a b c⟩

theorem Certified.inputs (proof : Certified)
    (small : ∀ d : X → X → ℝ, Admissible d → SmallInput d) : Inputs s where
  transport _ hd := (proof.local_bounds (s := s) hd).1
  endpoint _ hd := (proof.local_bounds (s := s) hd).2.1
  appendix _ hd := (proof.local_bounds (s := s) hd).2.2
  small := small

/-- On a minimal obstruction with at least seven triangles, the small
classification is unnecessary. The same holds for the appendix if we
only want the first of the two coefficients. -/
theorem Certified.minimal_gap (proof : Certified) (hs : TrianglePartition s)
    (bad : MinimalBad s) (n : 7 ≤ s.card) :
    partitionKappa s < 9 * (s.card : ℝ) / 4 - 11/20 := by
  apply partitionKappa_lt_of_sumLoss_gt
  intro d hd
  obtain ⟨r, hr, mn⟩ := Finset.exists_min_image s (refLoss d) (Finset.card_pos.mp (by omega))
  obtain ⟨path, conflict, _⟩ := proof.local_bounds (s := s) hd
  have hp := minimal_pointwise hd hs bad n path conflict hr mn
  exact lt_of_le_of_lt (le_add_of_nonneg_right
    (mul_nonneg (Nat.cast_nonneg _) (show 0 ≤ refLoss d r from loss_nonneg hd _ _ _))) hp

end QuantumNetwork.Sharp
