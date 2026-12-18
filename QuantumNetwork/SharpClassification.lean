import QuantumNetwork.SharpEncoding
import QuantumNetwork.SharpColour
import QuantumNetwork.SharpEmbed
import QuantumNetwork.SharpGrade

/-! Connect the finite six-row enumeration to arbitrary triangle partitions.
The proof checks each positive answer against the family that was encoded. -/
namespace QuantumNetwork.Sharp

variable {X : Type} [Fintype X] {d : X → X → ℝ}

theorem small_of_scan (hd : Admissible d) (certificates : SmallTemplateBounds d)
    (ok : scanPass = true) : SmallInput d := by
  intro u hs bad n noclique
  obtain ⟨masks, sub, pair, cap, ⟨e⟩⟩ := incidence_of_small hs bad n
  have accepted : gradeMasks witnessBank masks.reverse () = .ok () := by
    refine legal_mask_family_graded (P := fun bs => gradeMasks witnessBank bs () = .ok ())
      ?_ (scanPass_iff.mp ok) sub pair cap
    intro ms a b h
    cases a
    cases b
    exact h
  unfold gradeMasks at accepted
  split at accepted
  · rename_i good
    simp only [Bool.or_eq_true] at good
    rcases good with (c | cl) | hint
    · exact (bad.1 (colour_sound hs e c)).elim
    · exact (noclique (cliqueOf_sound e cl)).elim
    · cases hw : lookupPlacement witnessBank masks.reverse with
      | none => simp [hw, checkHint] at hint
      | some w =>
        rw [hw, checkHint] at hint
        obtain ⟨f, qs, nodup, sub', matched⟩ := (checkPlacement_sound hint).realize hs bad e
        exact subset_template_bound hd certificates (k := w.template) nodup sub' matched
  · contradiction

end QuantumNetwork.Sharp
