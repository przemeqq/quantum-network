import QuantumNetwork.SharpRoots

/-! A single executable statement for the complete collection of roots.
The search procedure supplying the trees and matrices is immaterial. -/
namespace QuantumNetwork.Sharp
open Polynomial

abbrev Root := String × Margin.Assumptions × List Quad
abbrev Witness := CertificateTree × MatrixTree

def verifySuite : List Root → List Witness → Bool
  | [], [] => true
  | (_, ctx, roots) :: rs, (t, m) :: ts =>
    t.check sixEdges roots ctx m && verifySuite rs ts
  | _, _ => false

/-- All 17 fixed constraint lists have certificates. The witnesses have
no dependence on a graph, a metric or an ordering of its vertices. -/
def Certified : Prop := ∃ ts, verifySuite allRoots ts = true

private theorem suite_sound {X : Type} [Fintype X] {d : X → X → ℝ} (hd : Admissible d)
    {rs : List Root} {ts : List Witness} (ok : verifySuite rs ts = true) :
    ∀ row ∈ rs, RootExcluded d row.2.1 row.2.2 := by
  induction rs generalizing ts with
  | nil => simp
  | cons row rest ih =>
    obtain ⟨name, ctx, roots⟩ := row
    cases ts with
    | nil => simp [verifySuite] at ok
    | cons w tail =>
      obtain ⟨t, m⟩ := w
      rw [verifySuite, Bool.and_eq_true] at ok
      intro entry mem
      rcases List.mem_cons.mp mem with rfl | later
      · intro r Q
        exact CertificateTree.check_excludes hd (six r Q) ok.1
      · exact ih ok.2 entry later

theorem Certified.excludes {X : Type} [Fintype X] {d : X → X → ℝ}
    (proof : Certified) (hd : Admissible d) :
    ∀ row ∈ allRoots, RootExcluded d row.2.1 row.2.2 := by
  obtain ⟨ts, ok⟩ := proof
  exact suite_sound hd ok

end QuantumNetwork.Sharp
