import QuantumNetwork.SharpSuite
import QuantumNetwork.Bins
import Lean.Data.Json

/-! Replay the actual signed trees against the fixed constraints in SharpRoots.
Input parsing and matrix construction only supply witnesses. The verified
CertificateTree.check re-expands every leaf and checks both sides of each split. -/
namespace QuantumNetwork.Sharp
open Polynomial Lean

private def subsets (n : Nat) : List Nat → List (List Nat)
  | [] => if n == 0 then [[]] else []
  | a :: xs => if n == 0 then [[]] else
    ((subsets (n - 1) xs).map (a :: ·)) ++ subsets n xs

private def sets (n : Nat) := subsets n (List.range 6)

private def triples : List (Nat × Nat × Nat) :=
  (sets 3).flatMap fun
    | [a,b,c] => [(a,b,c), (b,a,c), (c,a,b)]
    | _ => []

private def basicForms : Array Factor := Id.run do
  let mut fs : Array Factor := #[.one]
  for cap in [false, true] do
    for p in sets 2 do
      if let [a,b] := p then fs := fs.push (if cap then .cap a b else .dist a b)
  for n in [3:7] do
    for p in sets n do
      fs := fs.push (.mass (p.map (·,1)))
      if let [a,b,c] := p then
        fs := fs.push (.tri b a c) |>.push (.tri a b c) |>.push (.tri a c b)
  return fs

private def basicTests : Array BaseTest := Id.run do
  let mut ts : Array BaseTest := #[]
  for (a,b,c) in triples do
    ts := ts.push (.spread a b c) |>.push (.height a b c)
  for p in sets 4 do
    if let [a,b,c,e] := p then
      ts := ts.push (.quadratic (.pt a b c e)) |>.push (.quadratic (.pt a c b e))
        |>.push (.quadratic (.pt a e b c))
  return ts

private def atomAt (ctxLen depth : Nat) (mass : Array Factor) (i : Nat) :
    Except String Margin.Atom := do
  if let some a := basicForms[i]? then return .basic a
  let j := i - basicForms.size
  if j < ctxLen then return .given (depth + j)
  if j < ctxLen + depth then return .given (ctxLen + depth - j - 1)
  if let some a := mass[j - ctxLen - depth]? then return .basic a
  throw s!"unknown affine index {i}"

private def leafData (ctxLen depth rootCount : Nat) (data : Json) :
    Except String LeafCertificate := do
  let [rows, masses] ← fromJson? (α := List (List (List Nat))) data
    | throw "expected a leaf"
  let mass ← masses.mapM fun w => do
    unless w.length == 6 do throw "expected six masses"
    return Factor.mass (w.zipIdx.filterMap fun (n,i) => if n == 0 then none else some (i,n))
  let atom := atomAt ctxLen depth mass.toArray
  rows.mapM fun row => do
    match row with
    | [i, w] =>
      if let some a := basicTests[i]? then return (w, .base a)
      if i < basicTests.size + rootCount then return (w, .root (i - basicTests.size))
      throw s!"unknown quadratic index {i}"
    | [i, j, w] => return (w, .product (← atom i) (← atom j))
    | _ => throw "malformed coefficient"

private def splitForm (data : Json) : Except String Lin := do
  let xs ← fromJson? (α := List Int) data
  match xs with
  | [i,j,a,b] =>
    unless 0 ≤ i && i < j && j < 6 && b != 0 do throw "invalid edge split"
    return [(edge i.toNat j.toNat,b),(unit,-a)]
  | _ =>
    unless xs.length == 16 do throw "expected 16 coefficients"
    return ((unit :: sixEdges).zip xs).filter (·.2 != 0)

private def keyOf (m : Mono) := 16 * Bins.idx m.1 + Bins.idx m.2

private def candidate (p : Quad) : SharpMatrix := Id.run do
  let mut a := Array.replicate 256 (0 : Int)
  for (m, k) in p do
    a := a.modify (keyOf m) (· - k)
  let es := unit :: sixEdges
  let mut rows := #[]
  for (e,i) in es.zipIdx do
    let mut row := #[]
    for f in es.drop i do
      let k := a[keyOf (mon e f)]?.getD 0
      row := row.push (if e == f then 2 * k else k)
    rows := rows.push row.toList
  return rows.toList

private def readTree (ctxLen : Nat) (roots : List Quad)
    (ctx : Margin.Assumptions) (depth : Nat) :
    Nat → List String → Except String (CertificateTree × MatrixTree × Nat × List String)
  | 0, _ => throw "unexpected tree depth"
  | _ + 1, [] => throw "unexpected end of stream"
  | fuel + 1, line :: remaining => do
    let data ← Json.parse line
    if (← data.getArr?).size == 2 then
      let s ← leafData ctxLen depth roots.length data
      return (.leaf s, .leaf (candidate (s.poly roots ctx)), 1, remaining)
    let l ← splitForm data
    let (a, m, x, tail) ← readTree ctxLen roots (l :: ctx) (depth+1) fuel remaining
    let (b, n, y, rest) ← readTree ctxLen roots (smul (-1) l :: ctx) (depth+1) fuel tail
    return (.split l a b, .split m n, x+y, rest)

/-- Decode the preorder stream. Correctness of the proof does not depend
on the decoder. Any accepted output must pass the checked verifier. -/
def decode (input : String) : Except String (List Witness) := do
  unless basicForms.size == 133 && basicTests.size == 165 do throw "base table"
  let mut count := 0
  let mut witnesses : Array Witness := #[]
  let mut lines := input.splitOn "\n"
  for (name, ctx, roots) in allRoots do
    let label :: rest := lines | throw s!"missing {name}"
    unless label.trim == name do throw s!"expected {name}"
    let (t, m, leaves, tail) ← readTree ctx.length roots ctx 0 128 rest
    witnesses := witnesses.push (t, m)
    count := count + leaves
    lines := tail
  unless count == 2939 && (lines == [] || lines == [""]) do throw "unexpected tree data"
  return witnesses.toList

def replay (input : String) : Bool :=
  match decode input with
  | .error _ => false
  | .ok ts => verifySuite allRoots ts

theorem certified_of_replay {input : String} (pass : replay input = true) : Certified := by
  unfold replay at pass
  cases h : decode input with
  | error e => simp [h] at pass
  | ok ts =>
    rw [h] at pass
    exact ⟨ts, pass⟩

end QuantumNetwork.Sharp
