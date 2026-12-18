import QuantumNetwork.SharpSmall
import Lean.Elab.Tactic.Omega

/-! Enumeration of bounded-degree mask families and completeness of the scan. -/

open scoped List

namespace QuantumNetwork.Sharp

abbrev Mask := Nat

def singletonOrEmpty (mask : Mask) : Bool := (mask &&& (mask - 1)) == 0

def choices : List Mask := (List.range 64).filter (! singletonOrEmpty ·)

def rows := List.range 6

def bit (i : Nat) : Mask := 1 <<< i

def insertMask (key : Nat) (mask : Mask) : Nat := key ||| bit mask

def encode (masks : List Mask) : Nat := masks.foldl insertMask 0

def activeRows (masks : List Mask) : Mask := masks.foldl (· ||| ·) 0

def removeRow (row : Nat) (masks : List Mask) : List Mask :=
  (masks.map (· &&& (63 - bit row))).filter (! singletonOrEmpty ·)

def colour (a b c : Mask) : List Mask → Bool
  | [] => true
  | mask :: rest =>
    ((mask &&& a) == 0 && colour (a ||| mask) b c rest) ||
    ((mask &&& b) == 0 && colour a (b ||| mask) c rest) ||
    ((mask &&& c) == 0 && colour a b (c ||| mask) rest)

def adjacent (a b : Mask) : Bool := (a &&& b) != 0

def cliqueOf (remaining : Nat) (placed : List Mask) (choices : List Mask) : Bool :=
  match remaining, choices with
  | 0, _ => true
  | _, [] => false
  | n + 1, mask :: rest =>
    (placed.all (adjacent mask) && cliqueOf n (mask :: placed) rest) ||
    cliqueOf (n + 1) placed rest
termination_by choices.length

def slots (triple : Nat × Nat × Nat) : List Nat :=
  [triple.1, triple.2.1, triple.2.2]

def linearTriangles : List (Nat × Nat × Nat) → Bool
  | [] => true
  | triple :: rest =>
    (slots triple).eraseDups.length == 3 &&
    rest.all (fun other => ((slots triple).filter ((slots other).contains ·)).length ≤ 1) &&
    linearTriangles rest

def sharedMasks (triangles : List (Nat × Nat × Nat)) (placement : List Nat) : List Mask :=
  let placed := triangles.zip placement
  let vertices := (triangles.flatMap slots).eraseDups
  (vertices.map fun v => placed.foldl
    (fun mask (triple, row) => if (slots triple).contains v then mask ||| bit row else mask) 0
  ).filter (! singletonOrEmpty ·)

def placements : Nat → List Nat → List (List Nat)
  | 0, _ => [[]]
  | n + 1, free => free.flatMap fun row =>
    (placements n (free.erase row)).map (row :: ·)

structure MaskWitness where
  template : Fin 5
  placement : List Nat
  deriving Repr

def witnessMasks (w : MaskWitness) : List Mask :=
  sharedMasks (smallTemplate w.template) w.placement

def witnessValid (masks : List Mask) (w : MaskWitness) : Bool :=
  let expected := witnessMasks w
  w.placement.length == (smallTemplate w.template).length &&
  w.placement.eraseDups.length == w.placement.length &&
  w.placement.all (· < 6) &&
  (w.placement.foldl (fun support row => support ||| bit row) 0) == activeRows masks &&
  expected.length == masks.length &&
  expected.all (masks.contains ·) && masks.all (expected.contains ·)

def witnessBank : Std.HashMap Nat MaskWitness := Id.run do
  let mut bank := {}
  for template in List.ofFn (fun k : Fin 5 => k) do
    for placement in placements (smallTemplate template).length rows do
      let witness := { template, placement }
      bank := bank.insert (encode (witnessMasks witness)) witness
  return bank

structure Degrees where
  one : Mask := 0
  two : Mask := 0
  three : Mask := 0

def Degrees.insert (degrees : Degrees) (mask : Mask) : Degrees :=
  ⟨degrees.one ||| mask, degrees.two ||| (degrees.one &&& mask),
    degrees.three ||| (degrees.two &&& mask)⟩

def scan {α ε : Type} (outOfFuel : ε) (grade : List Mask → α → Except ε α) :
    Nat → List Mask → List Mask → Degrees → α → Except ε α
  | _, [], placed, _, counts => grade placed counts
  | 0, _ :: _, _, _, _ => .error outOfFuel
  | fuel + 1, mask :: rest, placed, degrees, counts => do
    let counts ← scan outOfFuel grade fuel rest placed degrees counts
    if mask &&& degrees.three != 0 then return counts
    let compatible := rest.filter (fun other => singletonOrEmpty (other &&& mask))
    scan outOfFuel grade fuel compatible (mask :: placed) (degrees.insert mask) counts

def degree (i : Nat) (masks : List Mask) : Nat := masks.countP (·.testBit i)

theorem degree_cons (i mask : Nat) (masks : List Mask) :
    degree i (mask :: masks) = degree i masks + if mask.testBit i then 1 else 0 := by
  simp [degree, List.countP_cons]

def Degrees.Exact (ds : Degrees) (placed : List Mask) : Prop :=
  ∀ i, ds.one.testBit i = decide (1 ≤ degree i placed) ∧
    ds.two.testBit i = decide (2 ≤ degree i placed) ∧
    ds.three.testBit i = decide (3 ≤ degree i placed)

theorem Degrees.empty_exact : Degrees.Exact {} [] := by
  intro i
  simp [degree]

theorem Degrees.insert_exact {ds : Degrees} {placed : List Mask}
    (exact : ds.Exact placed) (mask : Mask) : (ds.insert mask).Exact (mask :: placed) := by
  intro i
  obtain ⟨h₁, h₂, h₃⟩ := exact i
  cases h : mask.testBit i
  · simp [Degrees.insert, degree_cons, h, h₁, h₂, h₃]
  · have one : 1 ≤ degree i placed + 1 := by omega
    have two : (2 ≤ degree i placed + 1) = (1 ≤ degree i placed) := by apply propext; omega
    have three : (3 ≤ degree i placed + 1) = (2 ≤ degree i placed) := by apply propext; omega
    simp [Degrees.insert, degree_cons, h, h₁, h₂, h₃, one, two, three]
    constructor <;> intro major <;> omega

private theorem compatible_counter {mask : Mask} {ds : Degrees} {rest placed : List Mask}
    (hexact : ds.Exact placed) (cap : ∀ i, degree i (mask :: rest ++ placed) ≤ 3) :
    mask &&& ds.three = 0 := by
  apply Nat.eq_of_testBit_eq
  intro i
  have count := cap i
  have h₃ := (hexact i).2.2
  cases h : mask.testBit i
  · simp [h]
  · have low : ¬ 3 ≤ degree i placed := by
      simp only [degree, List.countP_cons, List.countP_append, h, if_true] at count
      unfold degree
      omega
    simp [h, h₃, low]

private theorem cap_insert {mask : Mask} {rest placed : List Mask}
    (cap : ∀ i, degree i (mask :: rest ++ placed) ≤ 3) :
    ∀ i, degree i (rest ++ mask :: placed) ≤ 3 := by
  intro i
  have h := cap i
  simp only [degree, List.countP_append, List.countP_cons] at h ⊢
  omega

/-- If the scan succeeds, every feasible subsequence reaches a successful
grading call. The sorted selection appears in reverse order before the prefix. -/
theorem scan_covers {α ε : Type} {outOfFuel : ε} {grade : List Mask → α → Except ε α}
    {P : List Mask → Prop}
    (graded : ∀ {masks a b}, grade masks a = .ok b → P masks)
    {fuel : Nat} {available placed picked : List Mask} {ds : Degrees} {start result : α}
    (budget : available.length ≤ fuel)
    (sub : picked <+ available)
    (pair : picked.Pairwise (fun a b => singletonOrEmpty (b &&& a) = true))
    (cap : ∀ i, degree i (picked ++ placed) ≤ 3)
    (hexact : ds.Exact placed)
    (success : scan outOfFuel grade fuel available placed ds start = .ok result) :
    P (picked.reverse ++ placed) := by
  induction fuel generalizing available placed picked ds start result with
  | zero =>
    have empty : available = [] := List.length_eq_zero_iff.mp (by omega)
    subst available
    have eq := List.sublist_nil.mp sub
    subst picked
    exact graded success
  | succ fuel ih =>
    cases available with
    | nil =>
      have eq := List.sublist_nil.mp sub
      subst picked
      exact graded success
    | cons mask rest =>
      have shorter : rest.length ≤ fuel := by simp at budget; omega
      cases stage : scan outOfFuel grade fuel rest placed ds start with
      | error e => simp [scan, stage, Bind.bind, Except.bind] at success
      | ok middle =>
        cases sub with
        | cons _ tail =>
          exact ih shorter tail pair cap hexact stage
        | cons₂ _ tail =>
          rename_i selected
          have accepted := compatible_counter hexact cap
          have done : scan outOfFuel grade fuel (rest.filter fun m => singletonOrEmpty (m &&& mask))
              (mask :: placed) (ds.insert mask) middle = .ok result := by
            simpa [scan, stage, accepted, Bind.bind, Except.bind] using success
          rw [List.pairwise_cons] at pair
          have filtered : selected <+ rest.filter (fun m => singletonOrEmpty (m &&& mask)) :=
            List.sublist_filter_iff.mpr ⟨selected, tail, (List.filter_eq_self.mpr pair.1).symm⟩
          have enough := (List.length_filter_le (fun m => singletonOrEmpty (m &&& mask)) rest).trans shorter
          simpa using ih enough filtered pair.2 (cap_insert cap) (Degrees.insert_exact hexact mask) done

/-- The scan from the empty prefix grades every ordered legal mask family. -/
theorem legal_mask_family_graded {α ε : Type} {outOfFuel : ε}
    {grade : List Mask → α → Except ε α} {P : List Mask → Prop} {start result : α}
    (graded : ∀ {masks a b}, grade masks a = .ok b → P masks)
    (success : scan outOfFuel grade choices.length choices [] {} start = .ok result)
    {masks : List Mask} (sub : masks <+ choices)
    (pair : masks.Pairwise (fun a b => singletonOrEmpty (b &&& a) = true))
    (cap : ∀ i, degree i masks ≤ 3) : P masks.reverse := by
  rw [← List.append_nil masks.reverse]
  exact @scan_covers α ε outOfFuel grade P graded choices.length choices [] masks {} start result
    (Nat.le_refl choices.length) sub pair
    (fun i => by rw [List.append_nil]; exact cap i) Degrees.empty_exact success

end QuantumNetwork.Sharp
