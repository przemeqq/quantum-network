import QuantumNetwork.Petersen

/-! Identify the explicit score with the line graph of the generalized
Petersen graph G(5,2). An unordered edge is stored smaller endpoint first. -/
namespace QuantumNetwork

def ends (i : Fin 15) : Nat × Nat :=
  let v := i.val / 3
  match i.val % 3 with
  | 0 => (v, (v+1) % 5)
  | 1 => (5+v, 5+(v+2) % 5)
  | _ => (v, 5+v)

def touches (i j : Fin 15) : Bool :=
  let u := ends i
  let v := ends j
  u.1 == v.1 || u.1 == v.2 || u.2 == v.1 || u.2 == v.2

def edges : List (Fin 15 × Fin 15) :=
  [(0,2), (0,12), (2,12), (0,3), (0,5), (3,5),
   (3,6), (3,8), (6,8), (6,9), (6,11), (9,11),
   (9,12), (9,14), (12,14), (1,2), (1,10), (2,10),
   (4,5), (4,13), (5,13), (1,7), (1,8), (7,8),
   (4,10), (4,11), (10,11), (7,13), (7,14), (13,14)]

set_option maxHeartbeats 1000000 in
theorem lineGraph : edges.length = 30 ∧ edges.Nodup ∧
    ∀ i j : Fin 15, (i,j) ∈ edges ↔ i < j ∧ touches i j = true := by
  decide +kernel

theorem score_eq_sum {X : Type} (d : X → X → ℝ) (f : Fin 15 → X) :
    score d f = (edges.map (fun p => d (f p.1) (f p.2))).sum := by
  simp only [score, edges, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil,
    add_zero, add_assoc]

end QuantumNetwork
