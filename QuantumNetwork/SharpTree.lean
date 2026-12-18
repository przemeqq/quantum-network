import QuantumNetwork.SharpSlacks
import QuantumNetwork.SharpExpansion

/-! Soundness of certificate trees with signed affine splits. -/
namespace QuantumNetwork.Sharp

open Polynomial

variable {X : Type} [Fintype X] {d : X → X → ℝ}

/-- A leaf uses base tests, quadratic root constraints, or products of affine
slacks from the base tests, affine root constraints, and earlier splits. -/
inductive LeafTerm where
  | base (a : BaseTest)
  | root (i : ℕ)
  | product (a b : Margin.Atom)

def LeafTerm.poly (roots : List Quad) (ctx : Margin.Assumptions) : LeafTerm → Quad
  | .base a => a.poly
  | .root i => roots.getD i []
  | .product a b => prod (a.lin ctx) (b.lin ctx)

theorem LeafTerm.valid (hd : Admissible d) (f : ℕ → X) {roots : List Quad}
    (good : ∀ p ∈ roots, 0 ≤ eval (pair (val d f)) p) {ctx : Margin.Assumptions}
    (hs : Margin.Holds (val d f) ctx) (a : LeafTerm) :
    0 ≤ eval (pair (val d f)) (a.poly roots ctx) := by
  cases a with
  | base a => exact a.valid hd f
  | root i =>
    rw [poly, List.getD_eq_getElem?_getD]
    cases hi : roots[i]? with
    | none => simp
    | some p => exact good p (List.mem_of_getElem? hi)
  | product a b =>
    rw [poly, eval_prod]
    exact mul_nonneg (Margin.Atom.valid hd f hs a) (Margin.Atom.valid hd f hs b)

abbrev LeafCertificate := List (ℕ × LeafTerm)

def LeafCertificate.poly (roots : List Quad) (ctx : Margin.Assumptions)
    (s : LeafCertificate) : Quad :=
  s.flatMap fun a => smul a.1 (a.2.poly roots ctx)

theorem LeafCertificate.valid (hd : Admissible d) (f : ℕ → X) {roots : List Quad}
    (good : ∀ p ∈ roots, 0 ≤ eval (pair (val d f)) p) {ctx : Margin.Assumptions}
    (hs : Margin.Holds (val d f) ctx) (s : LeafCertificate) :
    0 ≤ eval (pair (val d f)) (s.poly roots ctx) := by
  rw [poly, eval_flat]
  apply List.sum_nonneg
  intro x hx
  obtain ⟨a, _, rfl⟩ := List.mem_map.mp hx
  rw [eval_smul, Int.cast_natCast]
  exact mul_nonneg (Nat.cast_nonneg _) (a.2.valid hd f good hs)

inductive CertificateTree where
  | leaf (s : LeafCertificate)
  | split (l : Lin) (nonneg nonpos : CertificateTree)

/-- The context is indexed newest first. Each child receives its signed split at index zero. -/
def CertificateTree.LeafChecks (v : Edge → ℝ) (roots : List Quad) (ctx : Margin.Assumptions) :
    CertificateTree → Prop
  | .leaf s => eval (pair v) (s.poly roots ctx) < 0
  | .split l nonneg nonpos =>
    nonneg.LeafChecks v roots (l :: ctx) ∧ nonpos.LeafChecks v roots (smul (-1) l :: ctx)

theorem CertificateTree.excludes (hd : Admissible d) (f : ℕ → X)
    {roots : List Quad} {ctx : Margin.Assumptions} (t : CertificateTree)
    (ok : t.LeafChecks (val d f) roots ctx) :
    ¬ ((∀ p ∈ roots, 0 ≤ eval (pair (val d f)) p) ∧ Margin.Holds (val d f) ctx) := by
  induction t generalizing ctx with
  | leaf s =>
    rintro ⟨good, hs⟩
    exact (not_lt_of_ge (s.valid hd f good hs)) ok
  | split l nonneg nonpos ihNonneg ihNonpos =>
    rintro ⟨good, hs⟩
    change nonneg.LeafChecks _ _ _ ∧ nonpos.LeafChecks _ _ _ at ok
    rcases le_total 0 (eval (val d f) l) with hl | hl
    · exact ihNonneg ok.1 ⟨good, hl, hs⟩
    · apply ihNonpos ok.2
      refine ⟨good, ?_, hs⟩
      simpa [eval_smul] using neg_nonneg.mpr hl

/-- A matrix witness for each leaf, in the same branch order as the certificate tree. -/
inductive MatrixTree where
  | leaf (m : SharpMatrix)
  | split (nonneg nonpos : MatrixTree)

private def checkLeaf (es : List Edge) (p : Quad) (m : SharpMatrix) : Bool :=
  let coordinates := unit :: es
  (decide (coordinates.length = m.length) && checkPositive m) &&
    Bins.closed (smul 2 p ++ expansion coordinates m)

/-- Check matrix dimensions, positivity, and polynomial cancellation in every leaf.
The constant coordinate is added before the edge labels in `es`. -/
def CertificateTree.check (es : List Edge) (roots : List Quad) (ctx : Margin.Assumptions) :
    CertificateTree → MatrixTree → Bool
  | .leaf s, .leaf m => checkLeaf es (s.poly roots ctx) m
  | .split l nonneg nonpos, .split mNonneg mNonpos =>
    nonneg.check es roots (l :: ctx) mNonneg &&
      nonpos.check es roots (smul (-1) l :: ctx) mNonpos
  | _, _ => false

omit [Fintype X] in
theorem CertificateTree.check_leafChecks {es : List Edge} {roots : List Quad}
    {ctx : Margin.Assumptions} {t : CertificateTree} {m : MatrixTree}
    (f : ℕ → X) (ok : t.check es roots ctx m = true) :
    t.LeafChecks (val d f) roots ctx := by
  induction t generalizing ctx m with
  | leaf s =>
    cases m with
    | leaf m =>
      simp only [check, checkLeaf, Bool.and_eq_true, decide_eq_true_eq] at ok
      exact eval_neg_of_expansion f ok.1.1 ok.1.2 (by decide : (0 : ℤ) < 2) ok.2
    | split => simp [check] at ok
  | split l nonneg nonpos ihNonneg ihNonpos =>
    cases m with
    | leaf => simp [check] at ok
    | split mNonneg mNonpos =>
      simp only [check, Bool.and_eq_true] at ok
      exact ⟨ihNonneg ok.1, ihNonpos ok.2⟩

theorem CertificateTree.check_excludes (hd : Admissible d) (f : ℕ → X)
    {es : List Edge} {roots : List Quad} {ctx : Margin.Assumptions}
    {t : CertificateTree} {m : MatrixTree} (ok : t.check es roots ctx m = true) :
    ¬ ((∀ p ∈ roots, 0 ≤ eval (pair (val d f)) p) ∧ Margin.Holds (val d f) ctx) :=
  t.excludes hd f (check_leafChecks f ok)

private def exampleTree : CertificateTree :=
  .split [(unit, 1)] (.leaf [(1, .root 0)])
    (.leaf [(1, .product (.basic .one) (.given 0))])

private def exampleRoots : List Quad := [[(mon unit unit, -1)]]

example : exampleTree.check [] exampleRoots [] (.split (.leaf [[2]]) (.leaf [[2]])) =
    true := by decide

example : exampleTree.check [] exampleRoots [] (.split (.leaf [[2]]) (.leaf [[1]])) =
    false := by decide

end QuantumNetwork.Sharp
