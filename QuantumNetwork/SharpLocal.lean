import QuantumNetwork.Potential

/-! Local reductions for the transport and endpoint certificates in Section 3
of the v3.0 uniform-gap paper. The six-point tests are explicit hypotheses. -/

namespace QuantumNetwork.Sharp

open Slot Labels Potential

variable {X : Type}

noncomputable def rho (d : X → X → ℝ) (r : Frame X) (x : X) : ℝ :=
  min (d x (r I)) (min (d x (r O)) (d x (r S)))

noncomputable def G (d : X → X → ℝ) (r : Frame X) (x : X) : ℝ :=
  max (refLoss d r) (rho d r x / 2 - refLoss d r - 1 / 10000)

theorem rho_le (d : X → X → ℝ) (r : Frame X) (x : X) (i : Slot) :
    rho d r x ≤ d x (r i) := by
  cases i
  · exact min_le_left _ _
  · exact (min_le_right _ _).trans (min_le_left _ _)
  · exact (min_le_right _ _).trans (min_le_right _ _)

theorem rho_eq_dist (d : X → X → ℝ) (r : Frame X) (x : X) :
    ∃ i, rho d r x = d x (r i) := by
  unfold rho
  rcases min_choice (d x (r I)) (min (d x (r O)) (d x (r S))) with h | h
  · exact ⟨I, h⟩
  · rcases min_choice (d x (r O)) (d x (r S)) with h' | h'
    · exact ⟨O, h.trans h'⟩
    · exact ⟨S, h.trans h'⟩

/-- The two affine budget tests for the two branches of the path potential. -/
theorem chargeBudget_iff (d : X → X → ℝ) (r Q : Frame X) (x : X) :
    refLoss d Q + 5 * refLoss d r + G d r x ≤ 11 / 20 ↔
      refLoss d Q + 6 * refLoss d r ≤ 11 / 20 ∧
      refLoss d Q + 4 * refLoss d r + rho d r x / 2 ≤ 5501 / 10000 := by
  unfold G
  constructor
  · intro h
    constructor
    · have hleft := le_max_left (refLoss d r) (rho d r x / 2 - refLoss d r - 1 / 10000)
      linarith only [h, hleft]
    · have hright := le_max_right (refLoss d r) (rho d r x / 2 - refLoss d r - 1 / 10000)
      linarith only [h, hright]
  · rintro ⟨hleft, hright⟩
    rcases max_choice (refLoss d r) (rho d r x / 2 - refLoss d r - 1 / 10000) with h | h
    · rw [h]
      linarith only [hleft]
    · rw [h]
      linarith only [hright]

theorem rho_base {d : X → X → ℝ} [Fintype X] (hd : Admissible d)
    (r : Frame X) (i : Slot) : rho d r (r i) = 0 := by
  refine le_antisymm ((rho_le d r (r i) i).trans_eq (hd.diag _)) ?_
  exact le_min (hd.pos _ _) (le_min (hd.pos _ _) (hd.pos _ _))

theorem base {d : X → X → ℝ} [Fintype X] (hd : Admissible d)
    (r : Frame X) (i : Slot) : G d r (r i) = refLoss d r := by
  have h := Labels.loss_nonneg hd (r I) (r O) (r S)
  change 0 ≤ refLoss d r at h
  unfold G
  rw [rho_base hd]
  exact max_eq_left (by linarith)

/-- The two exclusion systems, with either nearest-reference slot represented
by its minimum distance. The fields range over all labellings of both triples. -/
structure TransportCertificates (d : X → X → ℝ) : Prop where
  a : ∀ (r Q : Frame X) (i j : Slot), i ≠ j →
    refLoss d r ≤ 79 / 1000 → refLoss d r ≤ refLoss d Q →
    rho d r (Q j) = 0 →
    refLoss d Q ≤ rho d r (Q i) / 2 - refLoss d r - 1 / 10000 →
    refLoss d Q ≤ (rho d r (Q i) - rho d r (Q j)) / 2 - 1 / 10000 → False
  b : ∀ (r Q : Frame X) (i j : Slot), i ≠ j →
    refLoss d r ≤ 79 / 1000 → refLoss d r ≤ refLoss d Q →
    refLoss d Q ≤ rho d r (Q i) / 2 - 2 * refLoss d r - 1 / 10000 →
    refLoss d Q ≤ (rho d r (Q i) - rho d r (Q j)) / 2 → False

variable {d : X → X → ℝ} {r T U V : Frame X} {s : Finset (Frame X)}

theorem first [Fintype X] (cert : TransportCertificates d) (hd : Admissible d)
    (small : refLoss d r ≤ 79 / 1000)
    (mn : ∀ Q ∈ s, refLoss d r ≤ refLoss d Q) (hT : T ∈ s)
    (touch : ∃ k j, r k = T j) (i : Slot) : G d r (T i) ≤ refLoss d T := by
  obtain ⟨k, j, hj⟩ := touch
  by_cases same : i = j
  · rw [same, ← hj, base hd]
    exact mn T hT
  · have zero : rho d r (T j) = 0 := hj ▸ rho_base hd r k
    have nonneg : 0 ≤ refLoss d r := Labels.loss_nonneg hd (r I) (r O) (r S)
    unfold G
    refine max_le (mn T hT) (le_of_not_gt fun h => ?_)
    exact cert.a r T i j same small (mn T hT) zero h.le (by
      rw [zero]
      linarith only [h, nonneg])

theorem step (cert : TransportCertificates d) (small : refLoss d r ≤ 79 / 1000)
    (mn : ∀ Q ∈ s, refLoss d r ≤ refLoss d Q) (hT : T ∈ s)
    (nonneg : 0 ≤ refLoss d r) (i j : Slot) :
    G d r (T i) ≤ refLoss d T + G d r (T j) := by
  have qnonneg := nonneg.trans (mn T hT)
  by_cases same : i = j
  · rw [same]
    linarith only [qnonneg]
  · have lower : refLoss d r ≤ G d r (T j) := le_max_left _ _
    have upper : rho d r (T j) / 2 - refLoss d r - 1 / 10000 ≤ G d r (T j) :=
      le_max_right _ _
    unfold G at ⊢
    refine max_le (by change refLoss d r ≤ refLoss d T + G d r (T j); linarith only [lower, qnonneg])
      (le_of_not_gt fun h => ?_)
    change refLoss d T + G d r (T j) < _ at h
    exact cert.b r T i j same small (mn T hT) (by linarith only [h, lower])
      (by linarith only [h, upper])

def otherSlots : Slot → Slot × Slot
  | I => (O, S)
  | O => (I, S)
  | S => (I, O)

noncomputable def quadraticA (s v m e f g : ℝ) : ℝ :=
  (-720 - 77437*s + 15156*v - 186793*m - 96927*e
    - 113055*s^2 - 207932*s*v + 111647*s*e
    + 51554*v^2 + 320112*v*m + 174738*v*e - 170075*m^2
    + 39185*f^2 - 27365*f*g + 16130*g^2) / 100000

noncomputable def quadraticB (s v m e f g : ℝ) : ℝ :=
  (-538 - 127941*s + 28695*v - 149360*m - 80659*e
    + 412878*s^2 - 145477*s*v
    + 41098*v^2 + 358760*v*m + 127597*v*e
    + 39790*f^2 - 30291*f*g + 24946*g^2) / 100000

noncomputable def quadraticC (s v m e f g : ℝ) : ℝ :=
  (-248 + 45300*s + 25660*v - 120061*m - 61100*e
    + 256424*s^2 - 347440*s*v
    + 15420*v^2 + 89549*v*e - 242139*m^2 - 45992*e^2
    + 7413*f^2 + 22244*f*g - 2842*g^2) / 100000

noncomputable def evaluate
    (quadratic : ℝ → ℝ → ℝ → ℝ → ℝ → ℝ → ℝ)
    (d : X → X → ℝ) (r : Frame X) (x : X) (i j k : Slot) : ℝ :=
  quadratic (refLoss d r) (d x (r i)) ((d x (r j) + d x (r k)) / 2 - 3 / 4)
    (d (r j) (r k) - 3 / 4) (d x (r j) - d x (r k))
    (d (r i) (r j) - d (r i) (r k))

noncomputable def A (d : X → X → ℝ) (r : Frame X) (x : X) (colour : Slot) : ℝ :=
  evaluate quadraticA d r x colour (otherSlots colour).1 (otherSlots colour).2

noncomputable def B (d : X → X → ℝ) (r : Frame X) (x : X) (colour : Slot) : ℝ :=
  evaluate quadraticB d r x colour (otherSlots colour).1 (otherSlots colour).2

noncomputable def C (d : X → X → ℝ) (r : Frame X) (x : X) (colour : Slot) : ℝ :=
  evaluate quadraticC d r x colour (otherSlots colour).1 (otherSlots colour).2

/-- All three quadratics are unchanged by reversal of the two remaining slots. -/
private theorem swapQuadratics [Fintype X] (hd : Admissible d) (r : Frame X)
    (x : X) (i j k : Slot) :
    evaluate quadraticA d r x i j k = evaluate quadraticA d r x i k j ∧
    evaluate quadraticB d r x i j k = evaluate quadraticB d r x i k j ∧
    evaluate quadraticC d r x i j k = evaluate quadraticC d r x i k j := by
  simp only [evaluate, hd.sym (r k) (r j), quadraticA, quadraticB, quadraticC]
  exact ⟨by ring, by ring, by ring⟩

theorem quadratics_relabel [Fintype X] (hd : Admissible d) (r R : Frame X)
    (x : X) {i j k : Slot} (p : rainbow i j k)
    (hi : R I = r i) (hj : R O = r j) (hk : R S = r k)
    (hloss : refLoss d R = refLoss d r) :
    A d R x I = A d r x i ∧ B d R x I = B d r x i ∧ C d R x I = C d r x i := by
  have ha : A d R x I = evaluate quadraticA d r x i j k := by
    simp only [A, otherSlots, evaluate, hi, hj, hk, hloss]
  have hb : B d R x I = evaluate quadraticB d r x i j k := by
    simp only [B, otherSlots, evaluate, hi, hj, hk, hloss]
  have hc : C d R x I = evaluate quadraticC d r x i j k := by
    simp only [C, otherSlots, evaluate, hi, hj, hk, hloss]
  rw [ha, hb, hc]
  have swap := swapQuadratics hd r x i j k
  cases i <;> cases j <;> cases k <;> first
  | exact absurd p (by decide)
  | exact ⟨rfl, rfl, rfl⟩
  | exact swap

/-- Colour-optimality is stated as inequalities so ties allow every relabelling. -/
def HasColour (d : X → X → ℝ) (r : Frame X) (x : X) (c : Slot) : Prop :=
  ∀ j, colourCost d r x c ≤ colourCost d r x j

/-- Each comparison with a competing colour is the linear test in Section 3. -/
theorem hasColour_test [Fintype X] (hd : Admissible d) (r : Frame X) (x : X)
    {i j k : Slot} (p : rainbow i j k) (hc : HasColour d r x i) :
    0 ≤ 2 * (d x (r j) - d x (r i)) + d (r j) (r k) - d (r i) (r k) := by
  have compare := hc j
  have cI : colourCost d r x I = 2 * d x (r I) + d (r I) (r O) + d (r I) (r S) := rfl
  have cO : colourCost d r x O = 2 * d x (r O) + d (r O) (r I) + d (r O) (r S) := rfl
  have cS : colourCost d r x S = 2 * d x (r S) + d (r S) (r I) + d (r S) (r O) := rfl
  cases i <;> cases j <;> cases k <;>
    first
    | exact absurd p (by decide)
    | simp only [cI, cO, cS, hd.sym] at compare ⊢
      linarith only [compare]

/-- The five types of endpoint tests for a reference triple and a test triple.
Slot indices range over all labellings, including ties in the nearest distance. -/
structure EndpointCertificates (d : X → X → ℝ) : Prop where
  singleA : ∀ (r Q : Frame X) (i c : Slot), HasColour d r (Q i) c →
    refLoss d r ≤ 79 / 1000 → refLoss d r ≤ refLoss d Q →
    refLoss d Q + 6 * refLoss d r ≤ 11 / 20 → A d r (Q i) c < refLoss d Q
  pairA : ∀ (r Q : Frame X) (i j k c : Slot), i ≠ j →
    HasColour d r (Q i) c → HasColour d r (Q j) c →
    refLoss d r ≤ 79 / 1000 → refLoss d r ≤ refLoss d Q →
    refLoss d Q + 6 * refLoss d r ≤ 11 / 20 →
    refLoss d Q + 5 * refLoss d r + G d r (Q k) ≤ 11 / 20 →
    11 / 20 < refLoss d Q + 3 * refLoss d r + G d r (Q k) +
      A d r (Q i) c + A d r (Q j) c
  singleB : ∀ (r Q : Frame X) (i c : Slot), HasColour d r (Q i) c →
    refLoss d r ≤ 79 / 1000 → refLoss d r ≤ refLoss d Q →
    refLoss d Q + 6 * refLoss d r ≤ 11 / 20 → B d r (Q i) c < refLoss d Q
  singleC : ∀ (r Q : Frame X) (i k c : Slot), i ≠ k →
    HasColour d r (Q i) c →
    refLoss d r ≤ 79 / 1000 → refLoss d r ≤ refLoss d Q →
    refLoss d Q + 6 * refLoss d r ≤ 11 / 20 →
    refLoss d Q + 5 * refLoss d r + G d r (Q k) ≤ 11 / 20 →
    C d r (Q i) c < refLoss d Q + G d r (Q k)
  pairBC : ∀ (r Q : Frame X) (i j c : Slot), i ≠ j →
    HasColour d r (Q i) c → HasColour d r (Q j) c →
    refLoss d r ≤ 79 / 1000 → refLoss d r ≤ refLoss d Q →
    refLoss d Q + 6 * refLoss d r ≤ 11 / 20 →
    11 / 20 < refLoss d Q + 3 * refLoss d r + B d r (Q i) c + C d r (Q j) c

theorem endpoint (cert : EndpointCertificates d) (small : refLoss d r ≤ 79 / 1000)
    (mn : ∀ Q ∈ s, refLoss d r ≤ refLoss d Q) (hT : T ∈ s) (hU : U ∈ s) (hV : V ∈ s)
    {i j k l : Slot} (ij : i ≠ j) (hk : U k = T i) (hl : V l = T j)
    (eq : colourOf d r (T i) = colourOf d r (T j)) {z : X}
    (hz : (∃ h, T h = z) ∨ (∃ h, U h = z) ∨ (∃ h, V h = z))
    (budgetT : refLoss d T + 6 * refLoss d r ≤ 11 / 20)
    (budgetU : refLoss d U + 6 * refLoss d r ≤ 11 / 20)
    (budgetV : refLoss d V + 6 * refLoss d r ≤ 11 / 20)
    (chargeT : refLoss d T + 5 * refLoss d r + G d r z ≤ 11 / 20)
    (chargeU : refLoss d U + 5 * refLoss d r + G d r z ≤ 11 / 20)
    (chargeV : refLoss d V + 5 * refLoss d r + G d r z ≤ 11 / 20) :
    11 / 20 < refLoss d T + refLoss d U + refLoss d V + 3 * refLoss d r + G d r z := by
  let c := colourOf d r (T i)
  have hc : HasColour d r (T i) c := colourOf_min d r (T i)
  have hc' : HasColour d r (T j) c := by
    change HasColour d r (T j) (colourOf d r (T i))
    rw [eq]
    exact colourOf_min d r (T j)
  have cu : HasColour d r (U k) c := hk.symm ▸ hc
  have cv : HasColour d r (V l) c := hl.symm ▸ hc'
  by_cases hzT : ∃ h, T h = z
  · obtain ⟨h, rfl⟩ := hzT
    have hu := cert.singleA r U k c cu small (mn U hU) budgetU
    have hv := cert.singleA r V l c cv small (mn V hV) budgetV
    rw [hk] at hu
    rw [hl] at hv
    have ht := cert.pairA r T i j h c ij hc hc' small (mn T hT) budgetT chargeT
    linarith only [hu, hv, ht]
  · rcases hz.resolve_left hzT with ⟨h, rfl⟩ | ⟨h, rfl⟩
    · have kh : k ≠ h := fun e => hzT ⟨i, hk.symm.trans (congrArg U e)⟩
      have hu := cert.singleC r U k h c kh cu small (mn U hU) budgetU chargeU
      have hv := cert.singleB r V l c cv small (mn V hV) budgetV
      rw [hk] at hu
      rw [hl] at hv
      have ht := cert.pairBC r T j i c ij.symm hc' hc small (mn T hT) budgetT
      linarith only [hu, hv, ht]
    · have lh : l ≠ h := fun e => hzT ⟨j, hl.symm.trans (congrArg V e)⟩
      have hu := cert.singleB r U k c cu small (mn U hU) budgetU
      have hv := cert.singleC r V l h c lh cv small (mn V hV) budgetV chargeV
      rw [hk] at hu
      rw [hl] at hv
      have ht := cert.pairBC r T i j c ij hc hc' small (mn T hT) budgetT
      linarith only [hu, hv, ht]

end QuantumNetwork.Sharp
