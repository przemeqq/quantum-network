import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
Only five-point tests of the homogeneous quadratic mass inequality are needed.
The scale C is arbitrary, so the zero pseudometric causes no exception.
-/
namespace QuantumNetwork

structure Space (X : Type) where
  d : X → X → ℝ
  C : ℝ
  pos : ∀ a b, 0 ≤ d a b
  diag : ∀ a, d a a = 0
  sym : ∀ a b, d a b = d b a
  tri : ∀ a b c, d a c ≤ d a b + d b c
  pt : ∀ a b c e, d a b * d c e ≤ d a c * d b e + d a e * d b c
  mass : ∀ (x a b c e : X) (i j k l m : ℝ),
    0 ≤ i → 0 ≤ j → 0 ≤ k → 0 ≤ l → 0 ≤ m →
    4 * (i*j*d x a + i*k*d x b + i*l*d x c + i*m*d x e +
         j*k*d a b + j*l*d a c + j*m*d a e +
         k*l*d b c + k*m*d b e + l*m*d c e) ≤ (i+j+k+l+m)^2 * C

/-- A cost certificate for one transport, with adjacent deficit D. -/
def Cheap (C D h : ℝ) : Prop :=
  h ≤ 4*D ∧ (D ≤ 19/224*C → h ≤ 5/2*D)

private theorem compareCosts {h t A B D : ℝ} (nh : 0 ≤ h) (ht : h ≤ t)
    (hts : h+t ≤ A+B+2*D)
    (pt : 4*A*B ≤ h^2+t^2)
    {k : ℝ} (too : k*D < h) :
    4*A*B < (k*D)^2+(A+B+2*D-k*D)^2 := by
  have p := mul_pos (sub_pos.mpr too) (sub_pos.mpr (lt_of_lt_of_le too ht))
  have q := mul_nonneg (sub_nonneg.mpr hts) (sub_nonneg.mpr (le_trans too.le ht))
  linarith only [p, q, mul_nonneg (sub_nonneg.mpr hts) nh, pt, sq_nonneg (A+B+2*D-(h+t))]

private theorem cheapOf {h t A B D C : ℝ} (nh : 0 ≤ h) (ht : h ≤ t)
    (hts : h+t ≤ A+B+2*D) (nD : 0 ≤ D)
    (ha : 2*A ≤ h+t) (hb : 2*B ≤ h+t)
    (lo : 19/14*C - 9/2*D ≤ A+B) (pt : 4*A*B ≤ h^2+t^2) :
    Cheap C D h := by
  have diff : (A-B)^2 ≤ 4*D^2 := by
    nlinarith only [mul_nonneg (show 0 ≤ 2*D-(A-B) by linarith)
      (show 0 ≤ 2*D+(A-B) by linarith)]
  constructor
  · by_contra! h4
    have q := compareCosts nh ht hts pt (k := 4) h4
    have m := mul_nonneg nD (show 0 ≤ A+B-6*D by linarith)
    nlinarith only [diff, q, m]
  · intro small
    by_contra! h25
    have q := compareCosts nh ht hts pt (k := 5/2) h25
    have m := mul_nonneg nD (show 0 ≤ A+B-21/2*D by linarith)
    nlinarith only [diff, q, m]

namespace Space
variable {X : Type} (g : Space X)

noncomputable def gap (x a b : X) : ℝ := 9/4*g.C - (g.d x a + g.d x b + g.d a b)

theorem swap (x a b : X) : g.gap x a b = g.gap x b a := by
  unfold gap
  rw [g.sym a b]
  ring

theorem turn (x a b : X) : g.gap x a b = g.gap a b x := by
  unfold gap
  rw [g.sym x a, g.sym x b]
  ring

theorem nonneg (x a b : X) : 0 ≤ g.gap x a b := by
  have u := g.mass x a b x x 1 1 1 0 0 (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num)
  unfold gap
  linarith only [u]

theorem side (x a b : X) :
    19/28*g.C - 9/2*g.gap x a b ≤ g.d a b := by
  have u := g.mass x a b x x 9 7 7 0 0 (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num)
  unfold gap
  linarith only [u]

def link (x a b c e : X) (z : Bool) : Prop :=
  Cheap g.C (g.gap x a b + g.gap x c e)
    (if z then g.d a c + g.d b e else g.d a e + g.d b c)

theorem linkReverse {x a b c e : X} {z : Bool} (h : g.link x a b c e z) :
    g.link x c e a b z := by
  unfold link at *
  rw [add_comm (g.gap x c e), g.sym c a, g.sym e b, g.sym c b, g.sym e a,
    add_comm (g.d b c) (g.d a e)]
  exact h

theorem linkLeft {x a b c e : X} {z : Bool} (h : g.link x a b c e z) :
    g.link x b a c e (!z) := by
  unfold link at *
  rw [g.swap x b a, add_comm (g.d b c) (g.d a e), add_comm (g.d b e) (g.d a c)]
  cases z <;> exact h

theorem linkRight {x a b c e : X} {z : Bool} (h : g.link x a b c e z) :
    g.link x a b e c (!z) := by
  unfold link at *
  rw [g.swap x e c]
  cases z <;> exact h

theorem linkBoth {x a b c e : X} {z : Bool} (h : g.link x a b c e z) :
    g.link x b a e c z := by
  simpa only [Bool.not_not] using g.linkRight (g.linkLeft h)

private theorem straight (x a b c e : X)
    (h : g.d a c + g.d b e ≤ g.d a e + g.d b c) :
    g.link x a b c e true := by
  have u := g.mass x a b c e 2 1 1 1 1 (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num)
  apply cheapOf (A := g.d a b) (B := g.d c e) (add_nonneg (g.pos a c) (g.pos b e)) h
  · unfold gap
    linarith only [u]
  · exact add_nonneg (g.nonneg x a b) (g.nonneg x c e)
  · linarith only [g.tri a c b, g.tri a e b, g.sym b c, g.sym b e]
  · linarith only [g.tri c a e, g.tri c b e, g.sym a c, g.sym b c]
  · linarith only [g.side x a b, g.side x c e]
  · nlinarith only [g.pt a b c e, sq_nonneg (g.d a c - g.d b e),
      sq_nonneg (g.d a e - g.d b c)]

theorem chooseLink (x a b c e : X) : ∃ z, g.link x a b c e z := by
  rcases le_total (g.d a c + g.d b e) (g.d a e + g.d b c) with h | h
  · exact ⟨true, g.straight x a b c e h⟩
  · exact ⟨false, g.linkRight (g.straight x a b e c h)⟩

end Space
end QuantumNetwork
