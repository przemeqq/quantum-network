import QuantumNetwork.Sharp
import QuantumNetwork.SharpCases

/-! Interpret the five certified templates. Their coverage is a separate
combinatorial assertion. -/
namespace QuantumNetwork.Sharp

open Slot Labels

def smallTemplate : Fin 5 → List (ℕ × ℕ × ℕ)
  | 0 => [(3, 4, 5), (2, 4, 6), (1, 2, 5), (0, 3, 6), (0, 1, 7)]
  | 1 => [(0, 3, 6), (2, 3, 4), (1, 3, 5), (0, 4, 7), (0, 1, 8), (2, 5, 9)]
  | 2 => [(2, 3, 6), (2, 5, 7), (0, 2, 8), (1, 3, 5), (0, 4, 6), (1, 4, 9)]
  | 3 => [(3, 4, 6), (1, 3, 7), (3, 5, 8), (0, 2, 4), (0, 6, 9), (1, 2, 5)]
  | 4 => [(3, 4, 7), (1, 3, 8), (3, 6, 9), (0, 2, 4), (0, 1, 5), (2, 5, 6)]

variable {X : Type}

def Matches (f : ℕ → X) (T : Frame X) (p : ℕ × ℕ × ℕ) : Prop :=
  ∃ e : Equiv.Perm Slot, T ∘ e = frame (f p.1) (f p.2.1) (f p.2.2)

theorem Matches.map {Y : Type} {f : ℕ → X} {T : Frame X} {p : ℕ × ℕ × ℕ}
    (h : Matches f T p) (g : X → Y) : Matches (g ∘ f) (g ∘ T) p := by
  obtain ⟨e, he⟩ := h
  refine ⟨e, ?_⟩
  funext j
  have eq := congrFun he j
  cases j <;> exact congrArg g eq

/-- Every small minimal family without a four-clique admits a template
labelling. Each triangle is used once, with its slots in any order. -/
def CoveredSmall (X : Type) : Prop :=
  ∀ u : Finset (Frame X), TrianglePartition u → MinimalBad u → u.card ≤ 6 → ¬ HasClique u →
    ∃ (k : Fin 5) (f : ℕ → X) (qs : List (Frame X)),
      qs.Nodup ∧ (∀ T, T ∈ qs ↔ T ∈ u) ∧ List.Forall₂ (Matches f) qs (smallTemplate k)

variable [Fintype X] {d : X → X → ℝ}

private theorem loss_eq_template (hd : Admissible d) {f : ℕ → X} {T : Frame X}
    {p : ℕ × ℕ × ℕ} (m : Matches f T p) :
    refLoss d T = loss d (f p.1) (f p.2.1) (f p.2.2) := by
  obtain ⟨e, he⟩ := m
  have hr : rainbow (e I) (e O) (e S) :=
    ⟨e.injective.ne (by decide), e.injective.ne (by decide), e.injective.ne (by decide)⟩
  have eq : reorder T (e I) (e O) (e S) = T ∘ e := by
    funext j
    cases j <;> rfl
  rw [← loss_reorder hd T hr, eq, he]
  rfl

private theorem sum_eq_template (hd : Admissible d) {f : ℕ → X}
    {qs : List (Frame X)} {ps : List (ℕ × ℕ × ℕ)} (m : List.Forall₂ (Matches f) qs ps) :
    (qs.map (refLoss d)).sum = (ps.map (fun p => loss d (f p.1) (f p.2.1) (f p.2.2))).sum := by
  induction m with
  | nil => rfl
  | cons h _ ih =>
    simp only [List.map_cons, List.sum_cons, loss_eq_template hd h, ih]

def SmallTemplateBounds (d : X → X → ℝ) : Prop :=
  ∀ (f : ℕ → X) (k : Fin 5),
    11/20 ≤ ((smallTemplate k).map (fun p => loss d (f p.1) (f p.2.1) (f p.2.2))).sum

theorem subset_template_bound (hd : Admissible d) (certificates : SmallTemplateBounds d)
    {u : Finset (Frame X)} {k : Fin 5} {f : ℕ → X} {qs : List (Frame X)}
    (nodup : qs.Nodup) (sub : ∀ T ∈ qs, T ∈ u)
    (matched : List.Forall₂ (Matches f) qs (smallTemplate k)) :
    11/20 ≤ ∑ T ∈ u, refLoss d T := by
  classical
  have so : qs.toFinset ⊆ u := by
    intro T h
    exact sub T (List.mem_toFinset.mp h)
  have bound : 11/20 ≤ ∑ T ∈ qs.toFinset, refLoss d T := by
    rw [List.sum_toFinset _ nodup, sum_eq_template hd matched]
    exact certificates f k
  exact bound.trans (Finset.sum_le_sum_of_subset_of_nonneg so
    (fun T _ _ => Labels.loss_nonneg hd (T I) (T O) (T S)))

theorem small_link_of_templates (hd : Admissible d) (classification : CoveredSmall X)
    (certificates : SmallTemplateBounds d) : SmallInput d := by
  intro u hs bad n cliqueFree
  obtain ⟨k, f, qs, nodup, mem, matched⟩ := classification u hs bad n cliqueFree
  exact subset_template_bound hd certificates nodup (fun T => (mem T).mp) matched

end QuantumNetwork.Sharp
