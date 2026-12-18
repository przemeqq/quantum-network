import QuantumNetwork.SharpScan

/-!
Replay the finite small-family classification.

Number the at most six triangles by distinct elements of `Fin 6`. A shared
vertex gives the six-bit mask of triangles containing it. Within a triangle
there are at most three such vertices. Two distinct masks intersect in at
most one triangle, since two triangles cannot share two vertices. In
particular, two shared vertices cannot have the same mask.

All other slots are private. Their labels are immaterial and a colouring
of the shared vertices can be extended independently in each triangle.
An isolated row can always be coloured, so none occurs in a minimal bad
family. Removing a triangle clears one bit and discards masks of size below
two. These facts apply in particular to families on `Fin 18`.

The checker enumerates every legal mask family. For the noncolourable
families with no four-clique it tests deletion of every active row. Each
minimal family must match one of the actual Lean `smallTemplate` lists.
Each match is checked using an explicit injective row placement and equality
of the full sets of shared masks. Private vertices can then be matched in
each row, giving a vertex relabelling and per-triangle slot permutations.
-/

open QuantumNetwork.Sharp

namespace CheckSmall

structure Counts where
  total : Nat := 0
  colourable : Nat := 0
  clique : Nat := 0
  nonminimal : Nat := 0
  minimalFive : Nat := 0
  minimalSix : Nat := 0
  deriving DecidableEq, Repr

def classify (bank : Std.HashMap Nat MaskWitness) (masks : List Mask) (counts : Counts) :
    Except String Counts := do
  let counts := { counts with total := counts.total + 1 }
  if colour 0 0 0 masks then
    return { counts with colourable := counts.colourable + 1 }
  if cliqueOf 4 [] masks then
    return { counts with clique := counts.clique + 1 }
  let occupied := rows.filter fun row => (activeRows masks).testBit row
  if occupied.any (fun row => ! colour 0 0 0 (removeRow row masks)) then
    return { counts with nonminimal := counts.nonminimal + 1 }
  let some witness := bank[encode masks]?
    | throw s!"No template matches minimal incidence {masks}"
  unless witnessValid masks witness do
    throw s!"Invalid witness {repr witness} for {masks}"
  match occupied.length with
  | 5 => return { counts with minimalFive := counts.minimalFive + 1 }
  | 6 => return { counts with minimalSix := counts.minimalSix + 1 }
  | n => throw s!"Unexpected minimal family with {n} triangles: {masks}"

def run : Except String Counts := do
  unless choices.length == 57 do throw "Expected 57 distinct shared masks"
  for template in List.ofFn (fun k : Fin 5 => k) do
    let triples := smallTemplate template
    let placement := List.range triples.length
    let masks := sharedMasks triples placement
    unless linearTriangles triples && witnessValid masks ⟨template, placement⟩ &&
        ! colour 0 0 0 masks && ! cliqueOf 4 [] masks do
      throw s!"Template {template.val} is invalid, colourable, or has a four-clique"
  let bank := witnessBank
  unless bank.size == 1380 do throw s!"Unexpected number of template placements: {bank.size}"
  let counts ← scan "Incidence search exhausted its recursion bound" (classify bank) choices.length choices [] {} {}
  let expected : Counts := ⟨89105, 63425, 21240, 3060, 180, 1200⟩
  unless counts == expected do
    throw s!"Unexpected classification counts: {repr counts}"
  return counts

end CheckSmall

def main : IO Unit := do
  match CheckSmall.run with
  | .error message => throw (IO.userError message)
  | .ok counts =>
    IO.println s!"Checked {counts.total} incidence families"
    IO.println s!"Three-colourable: {counts.colourable}"
    IO.println s!"Four-clique: {counts.clique}"
    IO.println s!"Nonminimal remainder: {counts.nonminimal}"
    IO.println s!"Minimal with template witness: {counts.minimalFive} on five triangles, {counts.minimalSix} on six triangles"
