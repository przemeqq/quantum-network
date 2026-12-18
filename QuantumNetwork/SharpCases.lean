import QuantumNetwork.SharpLocal

/-! Reduction to the labelled six-position systems used by the certificate files. -/

namespace QuantumNetwork.Sharp

open Slot Labels Potential

variable {X : Type} {d : X → X → ℝ}

def reorder (r : Frame X) (i j k : Slot) : Frame X
  | I => r i
  | O => r j
  | S => r k

theorem slot_cases {P : Slot → Slot → Slot → Prop} {i j k : Slot}
    (p : rainbow i j k)
    (a : P I O S) (b : P I S O) (c : P O I S) (e : P O S I)
    (f : P S I O) (g : P S O I) : P i j k := by
  cases i <;> cases j <;> cases k <;> first | exact absurd p (by decide) | assumption

theorem third {i j : Slot} (ne : i ≠ j) : ∃ k, rainbow i j k := by
  cases i <;> cases j <;> first
  | contradiction
  | exact ⟨I, by decide⟩
  | exact ⟨O, by decide⟩
  | exact ⟨S, by decide⟩

theorem loss_reorder [Fintype X] (hd : Admissible d) (r : Frame X)
    {i j k : Slot} (p : rainbow i j k) : refLoss d (reorder r i j k) = refLoss d r := by
  apply slot_cases (P := fun i j k => refLoss d (reorder r i j k) = refLoss d r) p
    <;> simp only [refLoss, loss, reorder, hd.sym] <;> ring

private theorem rho_reorder (d : X → X → ℝ) (r : Frame X) (x : X)
    {i j k : Slot} (p : rainbow i j k) : rho d (reorder r i j k) x = rho d r x := by
  apply slot_cases (P := fun i j k => rho d (reorder r i j k) x = rho d r x) p
    <;> simp only [rho, reorder, min_left_comm, min_comm]

def Nearest (d : X → X → ℝ) (r : Frame X) (x : X) (j : Slot) : Prop :=
  ∀ k, d x (r j) ≤ d x (r k)

theorem nearest_iff (d : X → X → ℝ) (r : Frame X) (x : X) (j : Slot) :
    Nearest d r x j ↔ rho d r x = d x (r j) := by
  constructor
  · intro h
    exact le_antisymm (rho_le d r x j) (le_min (h I) (le_min (h O) (h S)))
  · intro h k
    rw [← h]
    exact rho_le d r x k

/-- Here the reference positions 0,1,2 and test positions 3,4,5 are in slot
order. A row is parameterized by the nearest slot to position 4 and its step. -/
def TransportSystem (d : X → X → ℝ) (r Q : Frame X) (j : Slot) (first : Bool) : Prop :=
  refLoss d r ≤ refLoss d Q ∧
  refLoss d r ≤ 79 / 1000 ∧
  Nearest d r (Q I) I ∧
  Nearest d r (Q O) j ∧
  (j = I → d (r O) (Q S) ≤ d (r S) (Q S)) ∧
  (first = true → d (Q O) (r j) = 0) ∧
  refLoss d Q ≤ d (Q I) (r I) / 2 -
    (if first then refLoss d r else 2 * refLoss d r) - 1 / 10000 ∧
  refLoss d Q ≤ (d (Q I) (r I) - d (Q O) (r j)) / 2 -
    (if first then 1 / 10000 else 0)

structure TransportCases (d : X → X → ℝ) : Prop where
  row0a : ∀ r Q, TransportSystem d r Q I true → False
  row1a : ∀ r Q, TransportSystem d r Q O true → False
  row0b : ∀ r Q, TransportSystem d r Q I false → False
  row1b : ∀ r Q, TransportSystem d r Q O false → False

private theorem transport_rows [Fintype X] (hd : Admissible d)
    (cases : TransportCases d) (r Q : Frame X) (first : Bool)
    {i j : Slot} (ij : i ≠ j) (small : refLoss d r ≤ 79 / 1000)
    (mn : refLoss d r ≤ refLoss d Q)
    (zero : first = true → rho d r (Q j) = 0)
    (one : refLoss d Q ≤ rho d r (Q i) / 2 -
      (if first then refLoss d r else 2 * refLoss d r) - 1 / 10000)
    (two : refLoss d Q ≤ (rho d r (Q i) - rho d r (Q j)) / 2 -
      (if first then 1 / 10000 else 0)) : False := by
  obtain ⟨k, hQ⟩ := third ij
  obtain ⟨a, ha⟩ := rho_eq_dist d r (Q i)
  obtain ⟨b, hb⟩ := rho_eq_dist d r (Q j)
  let W := reorder Q i j k
  have lossW : refLoss d W = refLoss d Q := loss_reorder hd Q hQ
  have run (a' b' : Slot) (hslots : rainbow a a' b') (j' : Slot)
      (hj' : j' = I ∨ j' = O) (hb' : reorder r a a' b' j' = r b)
      (order : j' = I → d (r a') (Q k) ≤ d (r b') (Q k)) : False := by
    let R := reorder r a a' b'
    have lossR : refLoss d R = refLoss d r := loss_reorder hd r hslots
    have rr (x : X) : rho d R x = rho d r x := rho_reorder d r x hslots
    have aa : rho d r (Q i) = d (W I) (R I) := ha
    have bb : rho d r (Q j) = d (W O) (R j') := hb.trans (congrArg (d (Q j)) hb').symm
    have system : TransportSystem d R W j' first := by
      refine ⟨by rwa [lossR, lossW], by rwa [lossR], ?_, ?_, order, ?_, ?_, ?_⟩
      · exact (nearest_iff d R (W I) I).2 ((rr (W I)).trans aa)
      · exact (nearest_iff d R (W O) j').2 ((rr (W O)).trans bb)
      · simpa only [← bb] using zero
      · simpa only [lossW, lossR, ← aa] using one
      · simpa only [lossW, ← aa, ← bb] using two
    rcases hj' with rfl | rfl <;> cases first
    · exact cases.row0b R W system
    · exact cases.row0a R W system
    · exact cases.row1b R W system
    · exact cases.row1a R W system
  by_cases same : a = b
  · subst b
    have ex : ∃ a', a ≠ a' := by
      cases a
      · exact ⟨O, by decide⟩
      · exact ⟨I, by decide⟩
      · exact ⟨I, by decide⟩
    obtain ⟨a', ne⟩ := ex
    obtain ⟨b', hs⟩ := third ne
    rcases le_total (d (r a') (Q k)) (d (r b') (Q k)) with order | order
    · exact run a' b' hs I (Or.inl rfl) rfl (fun _ => order)
    · exact run b' a' hs.swap I (Or.inl rfl) rfl (fun _ => order)
  · obtain ⟨c, hs⟩ := third same
    exact run b c hs O (Or.inr rfl) rfl (fun no => nomatch no)

theorem transport_of_cases [Fintype X] (hd : Admissible d)
    (cases : TransportCases d) : TransportCertificates d := by
  constructor
  · intro r Q i j ij small mn zero one two
    exact transport_rows hd cases r Q true ij small mn (fun _ => zero) one two
  · intro r Q i j ij small mn one two
    exact transport_rows hd cases r Q false ij small mn (fun h => nomatch h)
      one (by simpa using two)

/-- The two affine colour inequalities for reference slot 0. -/
def ColourZero (d : X → X → ℝ) (r : Frame X) (x : X) : Prop :=
  0 ≤ 2 * (d x (r O) - d x (r I)) + d (r O) (r S) - d (r I) (r S) ∧
  0 ≤ 2 * (d x (r S) - d x (r I)) + d (r O) (r S) - d (r I) (r O)

theorem colour_reorder [Fintype X] (hd : Admissible d) (r : Frame X)
    (x : X) {c a b : Slot} (p : rainbow c a b) (h : HasColour d r x c) :
    ColourZero d (reorder r c a b) x := by
  refine ⟨hasColour_test hd r x p h, ?_⟩
  simpa only [hd.sym (r b) (r a)] using hasColour_test hd r x p.swap h

def EndpointBase (d : X → X → ℝ) (r Q : Frame X) (pair : Bool) : Prop :=
  refLoss d r ≤ refLoss d Q ∧
  refLoss d Q + 6 * refLoss d r ≤ 11 / 20 ∧
  ColourZero d r (Q I) ∧ (pair = true → ColourZero d r (Q O))

def SideOrder (d : X → X → ℝ) (r Q : Frame X) : Prop :=
  d (r O) (Q O) ≤ d (r O) (Q S) ∧
  d (r O) (Q O) ≤ d (r S) (Q O) ∧
  d (r O) (Q O) ≤ d (r S) (Q S)

def EndpointPath (d : X → X → ℝ) (r Q : Frame X) (h j : Slot) (claim : ℝ) : Prop :=
  Nearest d r (Q h) j ∧
  (j = I → d (r O) (Q I) ≤ d (r S) (Q I)) ∧
  (h = S → d (r I) (Q I) ≤ d (r I) (Q O)) ∧
  refLoss d Q + 4 * refLoss d r + d (Q h) (r j) / 2 ≤ 5501 / 10000 ∧
  claim + refLoss d r ≤ 0 ∧
  claim + (d (Q h) (r j) / 2 - refLoss d r - 1 / 10000) ≤ 0

noncomputable def pairClaim (d : X → X → ℝ) (r Q : Frame X) : ℝ :=
  refLoss d Q + 3 * refLoss d r + A d r (Q I) I + A d r (Q O) I - 11 / 20

noncomputable def sideClaim (d : X → X → ℝ) (r Q : Frame X) : ℝ :=
  refLoss d Q - C d r (Q I) I

structure EndpointCases (d : X → X → ℝ) : Prop where
  row1U00 : ∀ r Q, EndpointBase d r Q false → SideOrder d r Q →
    refLoss d Q ≤ A d r (Q I) I → False
  row1T30 : ∀ r Q, EndpointBase d r Q true →
    EndpointPath d r Q I I (pairClaim d r Q) → False
  row1T31 : ∀ r Q, EndpointBase d r Q true →
    EndpointPath d r Q I O (pairClaim d r Q) → False
  row1T50 : ∀ r Q, EndpointBase d r Q true →
    EndpointPath d r Q S I (pairClaim d r Q) → False
  row1T51 : ∀ r Q, EndpointBase d r Q true →
    EndpointPath d r Q S O (pairClaim d r Q) → False
  row2U00 : ∀ r Q, EndpointBase d r Q false → SideOrder d r Q →
    refLoss d Q ≤ B d r (Q I) I → False
  row2V40 : ∀ r Q, EndpointBase d r Q false →
    EndpointPath d r Q O I (sideClaim d r Q) → False
  row2V41 : ∀ r Q, EndpointBase d r Q false →
    EndpointPath d r Q O O (sideClaim d r Q) → False
  row2T00 : ∀ r Q, EndpointBase d r Q true →
    d (r O) (Q I) ≤ d (r S) (Q I) →
    refLoss d Q + 3 * refLoss d r + B d r (Q I) I + C d r (Q O) I ≤ 11 / 20 → False

theorem others (c : Slot) : ∃ a b, rainbow c a b := by
  cases c
  · exact ⟨O, S, by decide⟩
  · exact ⟨I, S, by decide⟩
  · exact ⟨I, O, by decide⟩

private theorem order_ref (d : X → X → ℝ) (r : Frame X)
    (x : X) (c : Slot) : ∃ a b, rainbow c a b ∧ d (r a) x ≤ d (r b) x := by
  obtain ⟨a, b, p⟩ := others c
  rcases le_total (d (r a) x) (d (r b) x) with h | h
  · exact ⟨a, b, p, h⟩
  · exact ⟨b, a, p.swap, h⟩

private theorem choose_ref (d : X → X → ℝ) (r : Frame X) (x z : X) (c : Slot) :
    ∃ a b j, rainbow c a b ∧ (j = I ∨ j = O) ∧
      Nearest d (reorder r c a b) z j ∧ (j = I → d (r a) x ≤ d (r b) x) := by
  obtain ⟨near, hnear⟩ := rho_eq_dist d r z
  by_cases same : near = c
  · subst near
    obtain ⟨a, b, p⟩ := others c
    rcases le_total (d (r a) x) (d (r b) x) with h | h
    · exact ⟨a, b, I, p, Or.inl rfl,
        (nearest_iff ..).2 ((rho_reorder d r z p).trans hnear), fun _ => h⟩
    · exact ⟨b, a, I, p.swap, Or.inl rfl,
        (nearest_iff ..).2 ((rho_reorder d r z p.swap).trans hnear), fun _ => h⟩
  · obtain ⟨b, p⟩ := third (Ne.symm same)
    exact ⟨near, b, O, p, Or.inr rfl,
      (nearest_iff ..).2 ((rho_reorder d r z p).trans hnear), fun h => nomatch h⟩

private theorem path_tests (d : X → X → ℝ) (r Q : Frame X) (h j : Slot) (claim : ℝ)
    (near : Nearest d r (Q h) j) (sortR : j = I → d (r O) (Q I) ≤ d (r S) (Q I))
    (sortQ : h = S → d (r I) (Q I) ≤ d (r I) (Q O))
    (budget : refLoss d Q + 5 * refLoss d r + G d r (Q h) ≤ 11 / 20)
    (claimLe : claim + G d r (Q h) ≤ 0) : EndpointPath d r Q h j claim := by
  have nr := (nearest_iff ..).1 near
  have slack := ((chargeBudget_iff d r Q (Q h)).1 budget).2
  rw [nr] at slack
  unfold G at claimLe
  rw [nr] at claimLe
  refine ⟨near, sortR, sortQ, slack, ?_, ?_⟩
  · linarith only [claimLe, le_max_left (refLoss d r)
      (d (Q h) (r j) / 2 - refLoss d r - 1 / 10000)]
  · linarith only [claimLe, le_max_right (refLoss d r)
      (d (Q h) (r j) / 2 - refLoss d r - 1 / 10000)]

private theorem endpoint_base_reorder [Fintype X] (hd : Admissible d)
    (r Q : Frame X) {c a b i j k : Slot} (hr : rainbow c a b) (hq : rainbow i j k)
    (pair : Bool) (hc : HasColour d r (Q i) c)
    (hc' : pair = true → HasColour d r (Q j) c)
    (mn : refLoss d r ≤ refLoss d Q) (budget : refLoss d Q + 6 * refLoss d r ≤ 11 / 20) :
    EndpointBase d (reorder r c a b) (reorder Q i j k) pair := by
  have rr := loss_reorder hd r hr
  have rq := loss_reorder hd Q hq
  exact ⟨by rwa [rr, rq], by rwa [rr, rq], colour_reorder hd r (Q i) hr hc,
    fun h => colour_reorder hd r (Q j) hr (hc' h)⟩

private theorem G_reorder [Fintype X] (hd : Admissible d) (r : Frame X) (x : X)
    {i j k : Slot} (p : rainbow i j k) : G d (reorder r i j k) x = G d r x := by
  simp only [G, loss_reorder hd r p, rho_reorder d r x p]

private theorem quadratics_reorder [Fintype X] (hd : Admissible d) (r : Frame X) (x : X)
    {c a b : Slot} (p : rainbow c a b) :
    A d (reorder r c a b) x I = A d r x c ∧
    B d (reorder r c a b) x I = B d r x c ∧
    C d (reorder r c a b) x I = C d r x c :=
  quadratics_relabel hd r _ x p rfl rfl rfl (loss_reorder hd r p)

theorem order_side (d : X → X → ℝ) (r Q : Frame X) (c i : Slot) :
    ∃ a b j k, rainbow c a b ∧ rainbow i j k ∧ SideOrder d (reorder r c a b) (reorder Q i j k) := by
  obtain ⟨a, b, hr⟩ := others c
  obtain ⟨j, k, hq⟩ := others i
  let f (p : Bool × Bool) := d (r (if p.1 then b else a)) (Q (if p.2 then k else j))
  obtain ⟨⟨u, v⟩, _, hm⟩ := Finset.exists_min_image (Finset.univ : Finset (Bool × Bool))
    f ⟨(false, false), Finset.mem_univ _⟩
  have h00 := hm (false, false) (Finset.mem_univ _)
  have h01 := hm (false, true) (Finset.mem_univ _)
  have h10 := hm (true, false) (Finset.mem_univ _)
  have h11 := hm (true, true) (Finset.mem_univ _)
  cases u <;> cases v
  · exact ⟨a, b, j, k, hr, hq, h01, h10, h11⟩
  · exact ⟨a, b, k, j, hr, hq.swap, h00, h11, h10⟩
  · exact ⟨b, a, j, k, hr.swap, hq, h11, h00, h01⟩
  · exact ⟨b, a, k, j, hr.swap, hq.swap, h10, h01, h00⟩

private theorem endpoint_single [Fintype X] (hd : Admissible d) (cases : EndpointCases d)
    (r Q : Frame X) (i c : Slot) (hc : HasColour d r (Q i) c)
    (mn : refLoss d r ≤ refLoss d Q) (budget : refLoss d Q + 6 * refLoss d r ≤ 11 / 20) :
    A d r (Q i) c < refLoss d Q ∧ B d r (Q i) c < refLoss d Q := by
  obtain ⟨a, b, j, k, hr, hq, order⟩ := order_side d r Q c i
  let R := reorder r c a b
  let W := reorder Q i j k
  have tests : EndpointBase d R W false :=
    endpoint_base_reorder hd r Q hr hq false hc (fun h => nomatch h) mn budget
  have hq' := loss_reorder hd Q hq
  obtain ⟨hA, hB, _⟩ := quadratics_reorder hd r (Q i) hr
  refine ⟨lt_of_not_ge fun h => ?_, lt_of_not_ge fun h => ?_⟩
  · apply cases.row1U00 R W tests order
    change refLoss d (reorder Q i j k) ≤ A d (reorder r c a b) (Q i) I
    rwa [hq', hA]
  · apply cases.row2U00 R W tests order
    change refLoss d (reorder Q i j k) ≤ B d (reorder r c a b) (Q i) I
    rwa [hq', hB]

private theorem endpoint_pairBC [Fintype X] (hd : Admissible d) (cases : EndpointCases d)
    (r Q : Frame X) (i j c : Slot) (ne : i ≠ j)
    (hc : HasColour d r (Q i) c) (hc' : HasColour d r (Q j) c)
    (mn : refLoss d r ≤ refLoss d Q) (budget : refLoss d Q + 6 * refLoss d r ≤ 11 / 20) :
    11 / 20 < refLoss d Q + 3 * refLoss d r + B d r (Q i) c + C d r (Q j) c := by
  obtain ⟨k, hq⟩ := third ne
  obtain ⟨a, b, hr, order⟩ := order_ref d r (Q i) c
  let R := reorder r c a b
  let W := reorder Q i j k
  have tests : EndpointBase d R W true :=
    endpoint_base_reorder hd r Q hr hq true hc (fun _ => hc') mn budget
  refine lt_of_not_ge fun h => cases.row2T00 R W tests order ?_
  change refLoss d (reorder Q i j k) + 3 * refLoss d (reorder r c a b) +
    B d (reorder r c a b) (Q i) I + C d (reorder r c a b) (Q j) I ≤ 11 / 20
  rwa [loss_reorder hd Q hq, loss_reorder hd r hr, (quadratics_reorder hd r (Q i) hr).2.1,
    (quadratics_reorder hd r (Q j) hr).2.2]

private theorem endpoint_singleC [Fintype X] (hd : Admissible d) (cases : EndpointCases d)
    (r Q : Frame X) (i h c : Slot) (ne : i ≠ h)
    (hc : HasColour d r (Q i) c)
    (mn : refLoss d r ≤ refLoss d Q) (budget : refLoss d Q + 6 * refLoss d r ≤ 11 / 20)
    (charge : refLoss d Q + 5 * refLoss d r + G d r (Q h) ≤ 11 / 20) :
    C d r (Q i) c < refLoss d Q + G d r (Q h) := by
  obtain ⟨k, hq⟩ := third ne
  obtain ⟨a, b, j, hr, hj, near, order⟩ := choose_ref d r (Q i) (Q h) c
  let R := reorder r c a b
  let W := reorder Q i h k
  have tests : EndpointBase d R W false :=
    endpoint_base_reorder hd r Q hr hq false hc (fun e => nomatch e) mn budget
  have hcharge : refLoss d W + 5 * refLoss d R + G d R (W O) ≤ 11 / 20 := by
    change refLoss d (reorder Q i h k) + 5 * refLoss d (reorder r c a b) +
      G d (reorder r c a b) (Q h) ≤ 11 / 20
    rwa [loss_reorder hd Q hq, loss_reorder hd r hr, G_reorder hd r (Q h) hr]
  refine lt_of_not_ge fun hle => ?_
  have hclaim : sideClaim d R W + G d R (W O) ≤ 0 := by
    change refLoss d (reorder Q i h k) - C d (reorder r c a b) (Q i) I +
      G d (reorder r c a b) (Q h) ≤ 0
    rw [loss_reorder hd Q hq, (quadratics_reorder hd r (Q i) hr).2.2,
      G_reorder hd r (Q h) hr]
    linarith only [hle]
  have path := path_tests d R W O j _ near order (fun e => nomatch e) hcharge hclaim
  rcases hj with rfl | rfl
  · exact cases.row2V40 R W tests path
  · exact cases.row2V41 R W tests path

private theorem endpoint_pairA [Fintype X] (hd : Admissible d) (cases : EndpointCases d)
    (r Q : Frame X) (i j h c : Slot) (ne : i ≠ j)
    (hc : HasColour d r (Q i) c) (hc' : HasColour d r (Q j) c)
    (mn : refLoss d r ≤ refLoss d Q) (budget : refLoss d Q + 6 * refLoss d r ≤ 11 / 20)
    (charge : refLoss d Q + 5 * refLoss d r + G d r (Q h) ≤ 11 / 20) :
    11 / 20 < refLoss d Q + 3 * refLoss d r + G d r (Q h) +
      A d r (Q i) c + A d r (Q j) c := by
  refine lt_of_not_ge fun hle => ?_
  have run (u v w : Slot) (hq : rainbow u v w) (h' : Slot)
      (hh' : h' = I ∨ h' = S) (hx : reorder Q u v w h' = Q h)
      (cu : HasColour d r (Q u) c) (cv : HasColour d r (Q v) c)
      (orderQ : h' = S → d (r c) (Q u) ≤ d (r c) (Q v))
      (hle' : refLoss d Q + 3 * refLoss d r + G d r (Q h) +
        A d r (Q u) c + A d r (Q v) c ≤ 11 / 20) : False := by
    obtain ⟨a, b, p, hr, hp, near, orderR⟩ := choose_ref d r (Q u) (Q h) c
    let R := reorder r c a b
    let W := reorder Q u v w
    have tests : EndpointBase d R W true :=
      endpoint_base_reorder hd r Q hr hq true cu (fun _ => cv) mn budget
    have hcharge : refLoss d W + 5 * refLoss d R + G d R (W h') ≤ 11 / 20 := by
      change refLoss d (reorder Q u v w) + 5 * refLoss d (reorder r c a b) +
        G d (reorder r c a b) (reorder Q u v w h') ≤ 11 / 20
      rwa [hx, loss_reorder hd Q hq, loss_reorder hd r hr, G_reorder hd r (Q h) hr]
    have hclaim : pairClaim d R W + G d R (W h') ≤ 0 := by
      change refLoss d (reorder Q u v w) + 3 * refLoss d (reorder r c a b) +
        A d (reorder r c a b) (Q u) I + A d (reorder r c a b) (Q v) I - 11 / 20 +
        G d (reorder r c a b) (reorder Q u v w h') ≤ 0
      rw [hx, loss_reorder hd Q hq, loss_reorder hd r hr, G_reorder hd r (Q h) hr,
        (quadratics_reorder hd r (Q u) hr).1, (quadratics_reorder hd r (Q v) hr).1]
      linarith only [hle']
    have nearW : Nearest d R (W h') p := by
      change Nearest d R (reorder Q u v w h') p
      rwa [hx]
    have path := path_tests d R W h' p _ nearW orderR orderQ hcharge hclaim
    rcases hh' with rfl | rfl <;> rcases hp with rfl | rfl
    · exact cases.row1T30 R W tests path
    · exact cases.row1T31 R W tests path
    · exact cases.row1T50 R W tests path
    · exact cases.row1T51 R W tests path
  obtain ⟨k, hq⟩ := third ne
  have flip := hle
  rw [add_right_comm] at flip
  by_cases hi : h = i
  · exact run i j k hq I (Or.inl rfl) (congrArg Q hi.symm) hc hc' (fun e => nomatch e) hle
  by_cases hj : h = j
  · exact run j i k (hq.turn.swap) I (Or.inl rfl) (congrArg Q hj.symm)
      hc' hc (fun e => nomatch e) flip
  have hk : h = k := by
    revert hi hj
    apply slot_cases (P := fun i j k => h ≠ i → h ≠ j → h = k) hq <;>
      cases h <;> simp
  rcases le_total (d (r c) (Q i)) (d (r c) (Q j)) with order | order
  · exact run i j k hq S (Or.inr rfl) (congrArg Q hk.symm) hc hc' (fun _ => order) hle
  · exact run j i k (hq.turn.swap) S (Or.inr rfl) (congrArg Q hk.symm)
      hc' hc (fun _ => order) flip

theorem endpoint_of_cases [Fintype X] (hd : Admissible d)
    (cases : EndpointCases d) : EndpointCertificates d := by
  constructor
  · intro r Q i c hc _ mn budget
    exact (endpoint_single hd cases r Q i c hc mn budget).1
  · intro r Q i j k c ne hc hc' _ mn budget charge
    exact endpoint_pairA hd cases r Q i j k c ne hc hc' mn budget charge
  · intro r Q i c hc _ mn budget
    exact (endpoint_single hd cases r Q i c hc mn budget).2
  · intro r Q i k c ne hc _ mn budget charge
    exact endpoint_singleC hd cases r Q i k c ne hc mn budget charge
  · intro r Q i j c ne hc hc' _ mn budget
    exact endpoint_pairBC hd cases r Q i j c ne hc hc' mn budget

end QuantumNetwork.Sharp
