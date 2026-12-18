import QuantumNetwork.SharpScan
import QuantumNetwork.SharpPlacementCheck

/-! Any hint from the table has to pass the entire placement test on the
original masks. The table, the search order, and the encoding used as a
key can therefore only affect the success of the check. -/
namespace QuantumNetwork.Sharp

/-- Look up a template on all six rows or on five of them. -/
def lookupPlacement (bank : Std.HashMap ℕ MaskWitness) (bs : List Mask) :
    Option MaskWitness :=
  bank[encode bs]? <|> rows.findSome? (fun i => bank[encode (removeRow i bs)]?)

/-- Assign a shared template vertex its mask in the containing family,
which may have more bits than the mask restricted to the template. -/
def labelCode (bs : List Mask) (w : MaskWitness) (v : ℕ) : ℕ :=
  let target := ((smallTemplate w.template).zip w.placement).foldl
    (fun m (p, i) => if (slots p).contains v then m ||| bit i else m) 0
  if singletonOrEmpty target then 0
  else (bs.find? (fun b => b &&& target == target)).getD 0

def checkHint (bs : List Mask) : Option MaskWitness → Bool
  | none => false
  | some w =>
    checkPlacement bs (smallTemplate w.template) w.placement (labelCode bs w)

def gradeMasks (bank : Std.HashMap ℕ MaskWitness) (bs : List Mask) (_ : Unit) :
    Except Unit Unit :=
  if colour 0 0 0 bs || cliqueOf 4 [] bs || checkHint bs (lookupPlacement bank bs)
  then .ok () else .error ()

/-- A finite computation with no variable graph, metric or real parameters. -/
def scanPass : Bool :=
  match scan () (gradeMasks witnessBank) choices.length choices [] {} () with
  | .ok _ => true
  | .error _ => false

theorem scanPass_iff : scanPass = true ↔
    scan () (gradeMasks witnessBank) choices.length choices [] {} () = .ok () := by
  unfold scanPass
  cases scan () (gradeMasks witnessBank) choices.length choices [] {} () with
  | ok r => cases r; simp
  | error e => simp

end QuantumNetwork.Sharp
