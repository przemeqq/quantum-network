import QuantumNetwork.SharpRoots
import QuantumNetwork.SharpCases

/-! Match the four labelled transport systems to their certificate constraints. -/
namespace QuantumNetwork.Sharp

open Slot Labels Polynomial

variable {X : Type} [Fintype X] {d : X → X → ℝ}

theorem transport_link (hd : Admissible d)
    (a0 : RootExcluded d ctx0a roots0a) (a1 : RootExcluded d ctx1a roots1a)
    (b0 : RootExcluded d ctx0b roots0b) (b1 : RootExcluded d ctx1b roots1b) :
    TransportCertificates d := by
  apply transport_of_cases hd
  constructor
  all_goals
    rintro r Q ⟨minimum, small, nearX, nearY, order, zero, firstBound, secondBound⟩
  case' row0a => apply a0 r Q
  case' row1a => apply a1 r Q
  case' row0b => apply b0 r Q
  case' row1b => apply b1 r Q
  all_goals
    constructor
    · simp [roots0a, roots1a, roots0b, roots1b]
    have xO := nearX O
    have xS := nearX S
    have yI := nearY I
    have yO := nearY O
    have yS := nearY S
    have sorted := order
    have starts := zero
    simp only [refLoss, loss] at minimum small firstBound secondBound
    simp only [hd.sym (Q I) (r I), hd.sym (Q I) (r O), hd.sym (Q I) (r S),
      hd.sym (Q O) (r I), hd.sym (Q O) (r O), hd.sym (Q O) (r S)]
      at firstBound secondBound starts xO xS yI yO yS
    norm_num at firstBound secondBound starts sorted
    norm_num [ctx0a, ctx1a, ctx0b, ctx1b, Margin.Holds, val_edge hd, six]
    repeat' apply And.intro
    all_goals
      first
      | trivial
      | linarith only [minimum, small, xO, xS, yI, yO, yS, firstBound, secondBound]
      | linarith only [starts]

end QuantumNetwork.Sharp
