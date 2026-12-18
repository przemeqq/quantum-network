import QuantumNetwork.SharpSmall
import QuantumNetwork.Bridge
import QuantumNetwork.Small1
import QuantumNetwork.Small2
import QuantumNetwork.Small3
import QuantumNetwork.Small4

namespace QuantumNetwork.Sharp

open Labels

variable {X : Type} [Fintype X] {d : X → X → ℝ}

theorem small_template_bounds (hd : Admissible d) : SmallTemplateBounds d := by
  intro f k
  have exhaust : ∀ j : Fin 5, j = 0 ∨ j = 1 ∨ j = 2 ∨ j = 3 ∨ j = 4 := by decide
  rcases exhaust k with rfl | rfl | rfl | rfl | rfl <;>
    simp only [smallTemplate, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, loss]
  · linarith only [small0 hd f]
  · linarith only [small1 hd f]
  · linarith only [small2 hd f]
  · linarith only [small3 hd f]
  · linarith only [small4 hd f]

theorem small_link (hd : Admissible d) (classification : CoveredSmall X) : SmallInput d :=
  small_link_of_templates hd classification (small_template_bounds hd)

end QuantumNetwork.Sharp
