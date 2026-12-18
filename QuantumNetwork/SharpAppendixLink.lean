import QuantumNetwork.SharpAppendix
import QuantumNetwork.SharpRoots

/-! Interpret the raw linear tests used by the four potential-11 trees. -/
namespace QuantumNetwork.Sharp

open Slot Labels Polynomial

variable {X : Type} [Fintype X] {d : X → X → ℝ}

theorem appendix_cases_link (hd : Admissible d)
    (u : RootExcluded d ctxU rootsU) (a : RootExcluded d ctxA rootsA)
    (b : RootExcluded d ctxB rootsB) (c : RootExcluded d ctxC rootsC) : AppendixCases d := by
  constructor
  · intro r Q base order pQ pP
    rcases base with ⟨mn, ⟨c1, c2⟩, _⟩
    rcases order with ⟨o1, o2, o3⟩
    apply u r Q
    refine ⟨by simp [rootsU], ?_⟩
    simp only [ctxU, Margin.Holds, eval_cons, eval_nil, val_unit, val_edge hd, six]
    push_cast
    simp only [refLoss, loss, appendixSingleSlack, appendixQ, appendixP] at mn pQ pP
    simp only [hd.sym (Q I) (r I), hd.sym (Q I) (r O), hd.sym (Q I) (r S)] at c1 c2
    exact ⟨by linarith only [mn], by linarith only [c1], by linarith only [c2],
      by linarith only [pQ], by linarith only [pP], by linarith only [o1],
      by linarith only [o2], by linarith only [o3], trivial⟩
  · intro r Q base p
    rcases base with ⟨mn, ⟨c1, c2⟩, col⟩
    obtain ⟨c3, c4⟩ := col rfl
    apply a r Q
    refine ⟨by simp [rootsA], ?_⟩
    simp only [ctxA, Margin.Holds, eval_cons, eval_nil, val_unit, val_edge hd, six]
    push_cast
    simp only [refLoss, loss, appendixPairSlack, appendixP] at mn p
    simp only [hd.sym (Q I) (r I), hd.sym (Q I) (r O), hd.sym (Q I) (r S)] at c1 c2
    simp only [hd.sym (Q O) (r I), hd.sym (Q O) (r O), hd.sym (Q O) (r S)] at c3 c4
    exact ⟨by linarith only [mn], by linarith only [c1], by linarith only [c2],
      by linarith only [c3], by linarith only [c4], by linarith only [p], trivial⟩
  · intro r Q base p
    rcases base with ⟨mn, ⟨c1, c2⟩, col⟩
    obtain ⟨c3, c4⟩ := col rfl
    apply b r Q
    refine ⟨by simp [rootsB], ?_⟩
    simp only [ctxB, Margin.Holds, eval_cons, eval_nil, val_unit, val_edge hd, six]
    push_cast
    simp only [refLoss, loss, appendixPairSlack, appendixP, appendixQ] at mn p
    simp only [hd.sym (Q I) (r I), hd.sym (Q I) (r O), hd.sym (Q I) (r S)] at c1 c2
    simp only [hd.sym (Q O) (r I), hd.sym (Q O) (r O), hd.sym (Q O) (r S)] at c3 c4
    exact ⟨by linarith only [mn], by linarith only [c1], by linarith only [c2],
      by linarith only [c3], by linarith only [c4], by linarith only [p], trivial⟩
  · intro r Q base p
    rcases base with ⟨mn, ⟨c1, c2⟩, col⟩
    obtain ⟨c3, c4⟩ := col rfl
    apply c r Q
    refine ⟨by simp [rootsC], ?_⟩
    simp only [ctxC, Margin.Holds, eval_cons, eval_nil, val_unit, val_edge hd, six]
    push_cast
    simp only [refLoss, loss, appendixPairSlack, appendixQ] at mn p
    simp only [hd.sym (Q I) (r I), hd.sym (Q I) (r O), hd.sym (Q I) (r S)] at c1 c2
    simp only [hd.sym (Q O) (r I), hd.sym (Q O) (r O), hd.sym (Q O) (r S)] at c3 c4
    exact ⟨by linarith only [mn], by linarith only [c1], by linarith only [c2],
      by linarith only [c3], by linarith only [c4], by linarith only [p], trivial⟩

theorem appendix_link {s : Finset (Frame X)} (hd : Admissible d)
    (u : RootExcluded d ctxU rootsU) (a : RootExcluded d ctxA rootsA)
    (b : RootExcluded d ctxB rootsB) (c : RootExcluded d ctxC rootsC) : AppendixInput d s :=
  appendix_of_cases hd (appendix_cases_link hd u a b c)

end QuantumNetwork.Sharp
