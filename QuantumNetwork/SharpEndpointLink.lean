import QuantumNetwork.SharpRoots
import QuantumNetwork.SharpCases

/-! Interpretation of the labelled endpoint roots as the real inequalities
used by the path argument. -/

namespace QuantumNetwork.Sharp

open Slot Labels Polynomial

variable {X : Type} [Fintype X] {d : X → X → ℝ}

private theorem nonneg_of_scaled_neg {f x : ℝ} (h : x ≤ 0)
    (e : f = -1600000 * x) : 0 ≤ f := by
  rw [e]
  linarith only [h]

private theorem pair_mon (v : Edge → ℝ) (a b : Edge) : pair v (mon a b) = v a * v b := by
  unfold mon pair
  split <;> simp [mul_comm]

local macro "closeEndpointPolynomial" hd:ident h:ident : tactic =>
  `(tactic|
    (apply nonneg_of_scaled_neg $h;
     simp only [eval_cons, eval_nil, pair_mon, val_unit, val_edge $hd, six, A, B, C,
       evaluate, otherSlots, quadraticA, quadraticB, quadraticC, pairClaim, sideClaim,
       refLoss, loss, Admissible.sym $hd];
     ring))

local macro "closeEndpointRoot" roots:ident hd:ident h:ident : tactic =>
  `(tactic|
    (unfold $roots;
     simp only [List.forall_mem_cons, List.not_mem_nil, false_implies, implies_true, and_true];
     closeEndpointPolynomial $hd $h))

local macro "closeEndpointRoots" roots:ident hd:ident h1:ident h2:ident : tactic =>
  `(tactic|
    (unfold $roots;
     simp only [List.forall_mem_cons, List.not_mem_nil, false_implies, implies_true, and_true];
     exact ⟨by closeEndpointPolynomial $hd $h1, by closeEndpointPolynomial $hd $h2⟩))

local macro "closeEndpointAffine" ctx:ident hd:ident hs:ident,+ : tactic =>
  `(tactic|
    (simp only [refLoss, loss, Admissible.sym $hd] at *;
     unfold $ctx;
     norm_num [Margin.Holds, val_edge $hd, six, Admissible.sym $hd];
     repeat' apply And.intro;
     all_goals first | trivial | linarith only [$hs,*]))

set_option maxHeartbeats 2000000 in
theorem endpoint_link (hd : Admissible d)
    (h1 : RootExcluded d ctx1U00 roots1U00)
    (h2 : RootExcluded d ctx1T30 roots1T30)
    (h3 : RootExcluded d ctx1T31 roots1T31)
    (h4 : RootExcluded d ctx1T50 roots1T50)
    (h5 : RootExcluded d ctx1T51 roots1T51)
    (h6 : RootExcluded d ctx2U00 roots2U00)
    (h7 : RootExcluded d ctx2V40 roots2V40)
    (h8 : RootExcluded d ctx2V41 roots2V41)
    (h9 : RootExcluded d ctx2T00 roots2T00) : EndpointCertificates d := by
  apply endpoint_of_cases hd
  constructor
  case row1U00 =>
    rintro r Q ⟨minimum, budget, ⟨c1, c2⟩, _⟩ ⟨s1, s2, s3⟩ bad
    apply h1 r Q
    constructor
    · have violation : refLoss d Q - A d r (Q I) I ≤ 0 := sub_nonpos.mpr bad
      closeEndpointRoot roots1U00 hd violation
    · closeEndpointAffine ctx1U00 hd minimum, budget, c1, c2, s1, s2, s3
  case row1T30 =>
    rintro r Q ⟨minimum, budget, ⟨c1, c2⟩, c⟩ ⟨near, sortR, _, slack, bad1, bad2⟩
    obtain ⟨c3, c4⟩ := c rfl
    have sort := sortR rfl
    have n1 := near O
    have n2 := near S
    apply h2 r Q
    constructor
    · closeEndpointRoots roots1T30 hd bad1 bad2
    · closeEndpointAffine ctx1T30 hd minimum, budget, c1, c2, c3, c4, sort, n1, n2, slack
  case row1T31 =>
    rintro r Q ⟨minimum, budget, ⟨c1, c2⟩, c⟩ ⟨near, _, _, slack, bad1, bad2⟩
    obtain ⟨c3, c4⟩ := c rfl
    have n1 := near I
    have n2 := near S
    apply h3 r Q
    constructor
    · closeEndpointRoots roots1T31 hd bad1 bad2
    · closeEndpointAffine ctx1T31 hd minimum, budget, c1, c2, c3, c4, n1, n2, slack
  case row1T50 =>
    rintro r Q ⟨minimum, budget, ⟨c1, c2⟩, c⟩ ⟨near, sortR, sortQ, slack, bad1, bad2⟩
    obtain ⟨c3, c4⟩ := c rfl
    have sort1 := sortR rfl
    have sort2 := sortQ rfl
    have n1 := near O
    have n2 := near S
    apply h4 r Q
    constructor
    · closeEndpointRoots roots1T50 hd bad1 bad2
    · closeEndpointAffine ctx1T50 hd minimum, budget, c1, c2, c3, c4, sort1, sort2, n1, n2, slack
  case row1T51 =>
    rintro r Q ⟨minimum, budget, ⟨c1, c2⟩, c⟩ ⟨near, _, sortQ, slack, bad1, bad2⟩
    obtain ⟨c3, c4⟩ := c rfl
    have sort := sortQ rfl
    have n1 := near I
    have n2 := near S
    apply h5 r Q
    constructor
    · closeEndpointRoots roots1T51 hd bad1 bad2
    · closeEndpointAffine ctx1T51 hd minimum, budget, c1, c2, c3, c4, sort, n1, n2, slack
  case row2U00 =>
    rintro r Q ⟨minimum, budget, ⟨c1, c2⟩, _⟩ ⟨s1, s2, s3⟩ bad
    apply h6 r Q
    constructor
    · have violation : refLoss d Q - B d r (Q I) I ≤ 0 := sub_nonpos.mpr bad
      closeEndpointRoot roots2U00 hd violation
    · closeEndpointAffine ctx2U00 hd minimum, budget, c1, c2, s1, s2, s3
  case row2V40 =>
    rintro r Q ⟨minimum, budget, ⟨c1, c2⟩, _⟩ ⟨near, sortR, _, slack, bad1, bad2⟩
    have sort := sortR rfl
    have n1 := near O
    have n2 := near S
    apply h7 r Q
    constructor
    · closeEndpointRoots roots2V40 hd bad1 bad2
    · closeEndpointAffine ctx2V40 hd minimum, budget, c1, c2, sort, n1, n2, slack
  case row2V41 =>
    rintro r Q ⟨minimum, budget, ⟨c1, c2⟩, _⟩ ⟨near, _, _, slack, bad1, bad2⟩
    have n1 := near I
    have n2 := near S
    apply h8 r Q
    constructor
    · closeEndpointRoots roots2V41 hd bad1 bad2
    · closeEndpointAffine ctx2V41 hd minimum, budget, c1, c2, n1, n2, slack
  case row2T00 =>
    rintro r Q ⟨minimum, budget, ⟨c1, c2⟩, c⟩ sort bad
    obtain ⟨c3, c4⟩ := c rfl
    apply h9 r Q
    constructor
    · have violation : refLoss d Q + 3 * refLoss d r + B d r (Q I) I + C d r (Q O) I -
          11 / 20 ≤ 0 := sub_nonpos.mpr bad
      closeEndpointRoot roots2T00 hd violation
    · closeEndpointAffine ctx2T00 hd minimum, budget, c1, c2, c3, c4, sort

end QuantumNetwork.Sharp
