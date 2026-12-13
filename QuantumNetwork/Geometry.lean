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

/-- The cheaper matching has cost h and the alternative has cost t.
S is the sum of the two opposite sides. The last condition is the mass
test with weights (2+2u,1,1,1,1) at the centre and the four other points. -/
def Cheap (C D h : ℝ) : Prop :=
  ∃ S t : ℝ, 0 ≤ D ∧ h ≤ t ∧ S ≤ h+t ∧ S^2 ≤ h^2+t^2+(3/2*D)^2 ∧
    (D ≤ 7/50*C → S^2 ≤ h^2+t^2+(32/25*D)^2) ∧
    ∀ u : ℝ, 0 ≤ u → h+t-S ≤ 2*D + 2*u*(S+D-3/2*C) + u^2*C

/-- If h exceeds kD, each bound on the excess h+t-S gives a new
strict upper bound on S. No division by D is needed, even for D = 0. -/
private theorem squeeze {D h S t k b : ℝ}
    (nd : 0 ≤ D) (ht : h ≤ t)
    (quad : S^2 ≤ h^2+t^2+(b*D)^2)
    (too : k*D < h) (nk : 0 ≤ k) (r F : ℝ) (kr : r ≤ k)
    (fact : k^2 + (r-k)^2 + b^2 ≤ 2*(k-r)*F)
    (cap : h+t-S ≤ r*D) : S < F*D := by
  by_contra! lower
  have p := mul_pos (sub_pos.mpr too) (sub_pos.mpr (lt_of_lt_of_le too ht))
  have q := mul_nonneg (show 0 ≤ S+r*D-(h+t) by linarith only [cap])
    (show 0 ≤ S+r*D-k*D+(h+t-k*D) by linarith only [cap, ht, too, mul_nonneg nk nd])
  have v := mul_nonneg (sub_nonneg.mpr kr) (mul_nonneg nd (sub_nonneg.mpr lower))
  have f := mul_nonneg (sub_nonneg.mpr fact) (sq_nonneg D)
  linarith only [p, q, quad, v, f]

/- The decimal suffixes denote thousandths of the scale C. Each certificate
alternates squeeze with a mass test. scripts/sharpened.py independently
reconstructs the rational thresholds rounded outwards to hundredths. -/
set_option maxHeartbeats 800000 in
theorem Cheap.at125 {C D h : ℝ} (p : Cheap C D h) (small : D ≤ 1/8*C) :
    h ≤ 12/5*D := by
  obtain ⟨S, t, nd, ht, hs, quad, _, mass⟩ := p
  by_contra! too
  have step := squeeze nd ht quad too (by norm_num)
  have s0 := step 2 (511/50) (by norm_num) (by norm_num)
    (by linarith only [mass 0 (by norm_num)])
  have r0 : h+t-S ≤ (193/100)*D := by
    linarith only [mass (1/10) (by norm_num), s0, small, nd]
  have s1 := step (193/100) (219/25) (by norm_num) (by norm_num)
    (by linarith only [r0])
  have r1 : h+t-S ≤ (69/50)*D := by
    linarith only [mass (7/25) (by norm_num), s1, small, nd]
  have s2 := step (69/50) (111/25) (by norm_num) (by norm_num)
    (by linarith only [r1])
  linarith only [hs, mass (41/50) (by norm_num), s2, small, nd]

set_option maxHeartbeats 800000 in
theorem Cheap.at144 {C D h : ℝ} (p : Cheap C D h) (small : D ≤ 18/125*C) :
    h ≤ 5/2*D := by
  obtain ⟨S, t, nd, ht, hs, quad, _, mass⟩ := p
  by_contra! too
  have step := squeeze nd ht quad too (by norm_num)
  have s0 := step 2 (35/4) (by norm_num) (by norm_num)
    (by linarith only [mass 0 (by norm_num)])
  have r0 : h+t-S ≤ (97/50)*D := by
    linarith only [mass (1/10) (by norm_num), s0, small, nd]
  have s1 := step (97/50) (787/100) (by norm_num) (by norm_num)
    (by linarith only [r0])
  have r1 : h+t-S ≤ (83/50)*D := by
    linarith only [mass (11/50) (by norm_num), s1, small, nd]
  have s2 := step (83/50) (137/25) (by norm_num) (by norm_num)
    (by linarith only [r1])
  linarith only [hs, mass (57/100) (by norm_num), s2, small, nd]

set_option maxHeartbeats 800000 in
theorem Cheap.atTwoElevenths {C D h : ℝ} (p : Cheap C D h) (small : D ≤ 2/11*C) :
    h ≤ 14/5*D := by
  obtain ⟨S, t, nd, ht, hs, quad, _, mass⟩ := p
  by_contra! too
  have step := squeeze nd ht quad too (by norm_num)
  have s0 := step 2 (671/100) (by norm_num) (by norm_num)
    (by linarith only [mass 0 (by norm_num)])
  have r0 : h+t-S ≤ (39/20)*D := by
    linarith only [mass (1/10) (by norm_num), s0, small, nd]
  have s1 := step (39/20) (637/100) (by norm_num) (by norm_num)
    (by linarith only [r0])
  have r1 : h+t-S ≤ (93/50)*D := by
    linarith only [mass (4/25) (by norm_num), s1, small, nd]
  have s2 := step (93/50) (146/25) (by norm_num) (by norm_num)
    (by linarith only [r1])
  have r2 : h+t-S ≤ (41/25)*D := by
    linarith only [mass (13/50) (by norm_num), s2, small, nd]
  have s3 := step (41/25) (493/100) (by norm_num) (by norm_num)
    (by linarith only [r2])
  have r3 : h+t-S ≤ (103/100)*D := by
    linarith only [mass (21/50) (by norm_num), s3, small, nd]
  have s4 := step (103/100) (187/50) (by norm_num) (by norm_num)
    (by linarith only [r3])
  linarith only [s4, ht, too, r3, nd]

set_option maxHeartbeats 800000 in
theorem Cheap.at190 {C D h : ℝ} (p : Cheap C D h) (small : D ≤ 19/100*C) :
    h ≤ 29/10*D := by
  obtain ⟨S, t, nd, ht, hs, quad, _, mass⟩ := p
  by_contra! too
  have step := squeeze nd ht quad too (by norm_num)
  have s0 := step 2 (319/50) (by norm_num) (by norm_num)
    (by linarith only [mass 0 (by norm_num)])
  have r0 : h+t-S ≤ (39/20)*D := by
    linarith only [mass (1/10) (by norm_num), s0, small, nd]
  have s1 := step (39/20) (609/100) (by norm_num) (by norm_num)
    (by linarith only [r0])
  have r1 : h+t-S ≤ (47/25)*D := by
    linarith only [mass (3/20) (by norm_num), s1, small, nd]
  have s2 := step (47/25) (287/50) (by norm_num) (by norm_num)
    (by linarith only [r1])
  have r2 : h+t-S ≤ (7/4)*D := by
    linarith only [mass (11/50) (by norm_num), s2, small, nd]
  have s3 := step (7/4) (521/100) (by norm_num) (by norm_num)
    (by linarith only [r2])
  have r3 : h+t-S ≤ (147/100)*D := by
    linarith only [mass (8/25) (by norm_num), s3, small, nd]
  have s4 := step (147/100) (89/20) (by norm_num) (by norm_num)
    (by linarith only [r3])
  have r4 : h+t-S ≤ (87/100)*D := by
    linarith only [mass (23/50) (by norm_num), s4, small, nd]
  have s5 := step (87/100) (73/20) (by norm_num) (by norm_num)
    (by linarith only [r4])
  linarith only [s5, ht, too, r4, nd]

set_option maxHeartbeats 800000 in
theorem Cheap.at205 {C D h : ℝ} (p : Cheap C D h) (small : D ≤ 41/200*C) :
    h ≤ 16/5*D := by
  obtain ⟨S, t, nd, ht, hs, quad, _, mass⟩ := p
  by_contra! too
  have step := squeeze nd ht quad too (by norm_num)
  have s0 := step 2 (581/100) (by norm_num) (by norm_num)
    (by linarith only [mass 0 (by norm_num)])
  have r0 : h+t-S ≤ (39/20)*D := by
    linarith only [mass (1/10) (by norm_num), s0, small, nd]
  have s1 := step (39/20) (563/100) (by norm_num) (by norm_num)
    (by linarith only [r0])
  have r1 : h+t-S ≤ (191/100)*D := by
    linarith only [mass (7/50) (by norm_num), s1, small, nd]
  have s2 := step (191/100) (549/100) (by norm_num) (by norm_num)
    (by linarith only [r1])
  have r2 : h+t-S ≤ (93/50)*D := by
    linarith only [mass (17/100) (by norm_num), s2, small, nd]
  have s3 := step (93/50) (267/50) (by norm_num) (by norm_num)
    (by linarith only [r2])
  have r3 : h+t-S ≤ (181/100)*D := by
    linarith only [mass (1/5) (by norm_num), s3, small, nd]
  have s4 := step (181/100) (519/100) (by norm_num) (by norm_num)
    (by linarith only [r3])
  have r4 : h+t-S ≤ (87/50)*D := by
    linarith only [mass (23/100) (by norm_num), s4, small, nd]
  have s5 := step (87/50) (501/100) (by norm_num) (by norm_num)
    (by linarith only [r4])
  have r5 : h+t-S ≤ (33/20)*D := by
    linarith only [mass (27/100) (by norm_num), s5, small, nd]
  have s6 := step (33/20) (481/100) (by norm_num) (by norm_num)
    (by linarith only [r5])
  have r6 : h+t-S ≤ (77/50)*D := by
    linarith only [mass (31/100) (by norm_num), s6, small, nd]
  have s7 := step (77/50) (23/5) (by norm_num) (by norm_num)
    (by linarith only [r6])
  linarith only [s7, ht, too, r6, nd]

/- Additional thresholds for the 3/16 theorem. -/
set_option maxHeartbeats 1200000 in
theorem Cheap.at161 {C D h : ℝ} (p : Cheap C D h) (small : D ≤ 161/1000*C) :
    h ≤ 53/20*D := by
  obtain ⟨S, t, nd, ht, hs, quad, _, mass⟩ := p
  by_contra! too
  have step := squeeze nd ht quad too (by norm_num)
  have s0 := step 2 (3729/500) (by norm_num) (by norm_num)
    (by linarith only [mass 0 (by norm_num)])
  have r0 : h+t-S ≤ (941/500)*D := by
    linarith only [mass (69/500) (by norm_num), s0, small, nd]
  have s1 := step (941/500) (6421/1000) (by norm_num) (by norm_num)
    (by linarith only [r0])
  have r1 : h+t-S ≤ (711/500)*D := by
    linarith only [mass (61/200) (by norm_num), s1, small, nd]
  have s2 := step (711/500) (439/100) (by norm_num) (by norm_num)
    (by linarith only [r1])
  linarith only [hs, mass (79/125) (by norm_num), s2, small, nd]

set_option maxHeartbeats 1200000 in
theorem Cheap.at145 {C D h : ℝ} (p : Cheap C D h) (small : D ≤ 29/200*C) :
    h ≤ 5/2*D := by
  obtain ⟨S, t, nd, ht, hs, quad, _, mass⟩ := p
  by_contra! too
  have step := squeeze nd ht quad too (by norm_num)
  have s0 := step 2 (35/4) (by norm_num) (by norm_num)
    (by linarith only [mass 0 (by norm_num)])
  have r0 : h+t-S ≤ (1949/1000)*D := by
    linarith only [mass (43/500) (by norm_num), s0, small, nd]
  have s1 := step (1949/1000) (7989/1000) (by norm_num) (by norm_num)
    (by linarith only [r0])
  have r1 : h+t-S ≤ (867/500)*D := by
    linarith only [mass (197/1000) (by norm_num), s1, small, nd]
  have s2 := step (867/500) (1483/250) (by norm_num) (by norm_num)
    (by linarith only [r1])
  have r2 : h+t-S ≤ (39/125)*D := by
    linarith only [mass (99/200) (by norm_num), s2, small, nd]
  have s3 := step (39/125) (3037/1000) (by norm_num) (by norm_num)
    (by linarith only [r2])
  linarith only [s3, ht, too, r2, nd]

set_option maxHeartbeats 1200000 in
theorem Cheap.at136 {C D h : ℝ} (p : Cheap C D h) (small : D ≤ 17/125*C) :
    h ≤ 12/5*D := by
  obtain ⟨S, t, nd, ht, hs, _, stronger, mass⟩ := p
  have quad := stronger (by linarith only [small, nd])
  by_contra! too
  have step := squeeze nd ht quad too (by norm_num)
  have s0 := step 2 (1181/125) (by norm_num) (by norm_num)
    (by linarith only [mass 0 (by norm_num)])
  have r0 : h+t-S ≤ (391/200)*D := by
    linarith only [mass (79/1000) (by norm_num), s0, small, nd]
  have s1 := step (391/200) (1067/125) (by norm_num) (by norm_num)
    (by linarith only [r0])
  have r1 : h+t-S ≤ (1697/1000)*D := by
    linarith only [mass (203/1000) (by norm_num), s1, small, nd]
  have s2 := step (1697/1000) (2807/500) (by norm_num) (by norm_num)
    (by linarith only [r1])
  linarith only [hs, mass (3/5) (by norm_num), s2, small, nd]

set_option maxHeartbeats 1200000 in
theorem Cheap.at130 {C D h : ℝ} (p : Cheap C D h) (small : D ≤ 13/100*C) :
    h ≤ 47/20*D := by
  obtain ⟨S, t, nd, ht, hs, _, stronger, mass⟩ := p
  have quad := stronger (by linarith only [small, nd])
  by_contra! too
  have step := squeeze nd ht quad too (by norm_num)
  have s0 := step 2 (2081/200) (by norm_num) (by norm_num)
    (by linarith only [mass 0 (by norm_num)])
  have r0 : h+t-S ≤ (999/500)*D := by
    linarith only [mass (17/1000) (by norm_num), s0, small, nd]
  have s1 := step (999/500) (2587/250) (by norm_num) (by norm_num)
    (by linarith only [r0])
  have r1 : h+t-S ≤ (499/250)*D := by
    linarith only [mass (1/40) (by norm_num), s1, small, nd]
  have s2 := step (499/250) (2573/250) (by norm_num) (by norm_num)
    (by linarith only [r1])
  have r2 : h+t-S ≤ (1993/1000)*D := by
    linarith only [mass (4/125) (by norm_num), s2, small, nd]
  have s3 := step (1993/1000) (1276/125) (by norm_num) (by norm_num)
    (by linarith only [r2])
  have r3 : h+t-S ≤ (993/500)*D := by
    linarith only [mass (43/1000) (by norm_num), s3, small, nd]
  have s4 := step (993/500) (10019/1000) (by norm_num) (by norm_num)
    (by linarith only [r3])
  have r4 : h+t-S ≤ (393/200)*D := by
    linarith only [mass (17/250) (by norm_num), s4, small, nd]
  have s5 := step (393/200) (9493/1000) (by norm_num) (by norm_num)
    (by linarith only [r4])
  have r5 : h+t-S ≤ (929/500)*D := by
    linarith only [mass (17/125) (by norm_num), s5, small, nd]
  have s6 := step (929/500) (1881/250) (by norm_num) (by norm_num)
    (by linarith only [r5])
  have r6 : h+t-S ≤ (819/1000)*D := by
    linarith only [mass (49/125) (by norm_num), s6, small, nd]
  have s7 := step (819/1000) (621/200) (by norm_num) (by norm_num)
    (by linarith only [r6])
  linarith only [s7, ht, too, r6, nd]

set_option maxHeartbeats 1200000 in
theorem Cheap.atFinal {C D h : ℝ} (p : Cheap C D h) (small : D ≤ 121/960*C) :
    h ≤ 7/3*D := by
  obtain ⟨S, t, nd, ht, hs, _, stronger, mass⟩ := p
  have quad := stronger (by linarith only [small, nd])
  by_contra! too
  have step := squeeze nd ht quad too (by norm_num)
  have s0 := step 2 (10791/1000) (by norm_num) (by norm_num)
    (by linarith only [mass 0 (by norm_num)])
  have r0 : h+t-S ≤ (1999/1000)*D := by
    linarith only [mass (7/500) (by norm_num), s0, small, nd]
  have s1 := step (1999/1000) (269/25) (by norm_num) (by norm_num)
    (by linarith only [r0])
  have r1 : h+t-S ≤ (999/500)*D := by
    linarith only [mass (9/500) (by norm_num), s1, small, nd]
  have s2 := step (999/500) (10729/1000) (by norm_num) (by norm_num)
    (by linarith only [r1])
  have r2 : h+t-S ≤ (1997/1000)*D := by
    linarith only [mass (11/500) (by norm_num), s2, small, nd]
  have s3 := step (1997/1000) (5349/500) (by norm_num) (by norm_num)
    (by linarith only [r2])
  have r3 : h+t-S ≤ (399/200)*D := by
    linarith only [mass (13/500) (by norm_num), s3, small, nd]
  have s4 := step (399/200) (10637/1000) (by norm_num) (by norm_num)
    (by linarith only [r3])
  have r4 : h+t-S ≤ (249/125)*D := by
    linarith only [mass (33/1000) (by norm_num), s4, small, nd]
  have s5 := step (249/125) (5273/500) (by norm_num) (by norm_num)
    (by linarith only [r4])
  have r5 : h+t-S ≤ (397/200)*D := by
    linarith only [mass (9/200) (by norm_num), s5, small, nd]
  have s6 := step (397/200) (10341/1000) (by norm_num) (by norm_num)
    (by linarith only [r5])
  have r6 : h+t-S ≤ (1961/1000)*D := by
    linarith only [mass (71/1000) (by norm_num), s6, small, nd]
  have s7 := step (1961/1000) (4849/500) (by norm_num) (by norm_num)
    (by linarith only [r6])
  have r7 : h+t-S ≤ (909/500)*D := by
    linarith only [mass (19/125) (by norm_num), s7, small, nd]
  have s8 := step (909/500) (713/100) (by norm_num) (by norm_num)
    (by linarith only [r7])
  have r8 : h+t-S ≤ (26/125)*D := by
    linarith only [mass (19/40) (by norm_num), s8, small, nd]
  have s9 := step (26/125) (2729/1000) (by norm_num) (by norm_num)
    (by linarith only [r8])
  linarith only [s9, ht, too, r8, nd]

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

theorem sideUniform (x a b : X) : 5/8*g.C - 3*g.gap x a b ≤ g.d a b := by
  have h := g.mass x a b x x 3 2 2 0 0 (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num)
  unfold gap
  linarith only [h]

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

/- If the first opposite side is long, Ptolemy on the two quadruples
containing x forces a cost in the two imbalances. -/
set_option maxHeartbeats 800000 in
private theorem imbalance (x a b c e : X)
    (big : 3/2*(g.gap x a b + g.gap x c e) ≤ g.d a b - g.d c e) :
    (g.d a b - g.d c e)^2 ≤ (3/2*(g.gap x a b + g.gap x c e))^2 +
      (g.d a c - g.d b e)^2 + (g.d a e - g.d b c)^2 := by
  let A := g.d a b
  let B := g.d c e
  let D := g.gap x a b + g.gap x c e
  let R := g.d a c + g.d b e + g.d a e + g.d b c - A - B
  let T := g.d x a + g.d x b
  let L := g.d a c - g.d b e + (g.d a e - g.d b c)
  change 3/2*D ≤ A-B at big
  have nA : 0 ≤ A := g.pos _ _
  have nB : 0 ≤ B := g.pos _ _
  have nD : 0 ≤ D := add_nonneg (g.nonneg _ _ _) (g.nonneg _ _ _)
  have low : A-B ≤ R := by
    unfold R A B
    linarith only [g.tri a c b, g.tri a e b, g.sym b c, g.sym b e]
  have r₂ : R ≤ 2*D := by
    unfold R A B D gap
    linarith only [g.mass x a b c e 2 1 1 1 1 (by norm_num) (by norm_num)
      (by norm_num) (by norm_num) (by norm_num)]
  have r₃ : R ≤ 3/2*D + 3/2*g.gap x a b := by
    unfold R A B D gap
    linarith only [g.mass x a b c e 3 2 2 1 1 (by norm_num) (by norm_num)
      (by norm_num) (by norm_num) (by norm_num)]
  have centre : R ≤ 2*D + (A+B+D-3/2*g.C) + 1/4*g.C := by
    unfold R A B D gap
    linarith only [g.mass x a b c e 3 1 1 1 1 (by norm_num) (by norm_num)
      (by norm_num) (by norm_num) (by norm_num)]
  have ta : T ≤ 3*A := by
    have size : 5/8*g.C ≤ A := by linarith only [centre, big, low]
    have per : T + A ≤ 9/4*g.C := by
      have n := g.nonneg x a b
      unfold T A
      unfold gap at n
      linarith only [n]
    linarith only [size, per, nA]
  have lpos : 0 ≤ 2*A+L := by
    unfold L A
    linarith only [g.tri b a c, g.tri b a e, g.sym b a]
  have lneg : 0 ≤ 2*A-L := by
    unfold L A
    linarith only [g.tri a b c, g.tri a b e]
  have skew : -(g.d x a - g.d x b)*L ≤ 2*A*g.gap x a b + L^2/2 := by
    by_cases zero : A = 0
    · have eq : L = 0 := by linarith only [lpos, lneg, zero]
      rw [eq, zero]
      norm_num
    have test := g.mass x a b c e (2*A) (2*A-L) (2*A+L) 0 0
      (by linarith only [nA]) lneg lpos le_rfl le_rfl
    apply le_of_mul_le_mul_left _ (lt_of_le_of_ne nA (Ne.symm zero))
    unfold gap
    unfold A at test ⊢
    linarith only [test]
  have pt : 2*A*(A-B-D+2*g.gap x a b) ≤
      (R-(A-B))*T - (g.d x a-g.d x b)*L := by
    unfold D R T L A B gap
    have p := g.pt a b x c
    have q := g.pt a b x e
    rw [g.sym a x, g.sym b x] at p q
    linarith only [p, q]
  have lin : 3*(R-(A-B)) ≤ D + 2*g.gap x a b := by
    linarith only [big, r₂, r₃, nD]
  have prod := mul_le_mul_of_nonneg_left ta (sub_nonneg.mpr low)
  have prod' := mul_le_mul_of_nonneg_left lin nA
  have diff := mul_nonneg (sub_nonneg.mpr big)
    (show 0 ≤ 2*A - (A-B+3/2*D) by linarith only [big, nB])
  have sq : L^2/2 ≤ (g.d a c - g.d b e)^2 + (g.d a e - g.d b c)^2 := by
    unfold L
    linarith only [sq_nonneg ((g.d a c - g.d b e) - (g.d a e - g.d b c))]
  change (A-B)^2 ≤ (3/2*D)^2 + _ + _
  linarith only [pt, prod, prod', skew, diff, sq]

/- The second symmetric estimate uses the mass test with centre weight
3C+D. The loss restriction keeps the larger opposite side above 59C/100. -/
set_option maxHeartbeats 1600000 in
private theorem tightImbalance (x a b c e : X)
    (small : g.gap x a b + g.gap x c e ≤ 7/50*g.C)
    (big : 32/25*(g.gap x a b + g.gap x c e) ≤ g.d a b - g.d c e) :
    (g.d a b - g.d c e)^2 ≤ (32/25*(g.gap x a b + g.gap x c e))^2 +
      (g.d a c - g.d b e)^2 + (g.d a e - g.d b c)^2 := by
  let A := g.d a b
  let B := g.d c e
  let D := g.gap x a b + g.gap x c e
  let R := g.d a c + g.d b e + g.d a e + g.d b c - A - B
  let T := g.d x a + g.d x b
  let L := g.d a c - g.d b e + (g.d a e - g.d b c)
  change 32/25*D ≤ A-B at big
  change D ≤ 7/50*g.C at small
  have nA : 0 ≤ A := g.pos _ _
  have nD : 0 ≤ D := add_nonneg (g.nonneg _ _ _) (g.nonneg _ _ _)
  have low : A-B ≤ R := by
    unfold R A B
    linarith only [g.tri a c b, g.tri a e b, g.sym b c, g.sym b e]
  have r₂ : R ≤ 2*D := by
    unfold R A B D gap
    linarith only [g.mass x a b c e 2 1 1 1 1 (by norm_num) (by norm_num)
      (by norm_num) (by norm_num) (by norm_num)]
  have disj : g.C ≤ 0 ∨ 0 < g.C := le_or_gt _ _
  rcases disj with h | scale
  ·
    change (A-B)^2 ≤ (32/25*D)^2 + _ + _
    have eq : A-B = 0 := by linarith only [low, r₂, small, big, nD, h]
    rw [eq]
    linarith only [sq_nonneg (32/25*D), sq_nonneg (g.d a c - g.d b e),
      sq_nonneg (g.d a e - g.d b c)]
  have centre : R ≤ 2*D + (A+B+D-3/2*g.C) + 1/4*g.C := by
    unfold R A B D gap
    linarith only [g.mass x a b c e 3 1 1 1 1 (by norm_num) (by norm_num)
      (by norm_num) (by norm_num) (by norm_num)]
  have size : 59/100*g.C ≤ A := by linarith only [centre, big, low, small, nD]
  have cap : (R-(A-B))*T ≤ A*(14/25*D+3*g.gap x a b) := by
    have r₃ : R ≤ 3/2*D + 3/2*g.gap x a b := by
      unfold R A B D gap
      linarith only [g.mass x a b c e 3 2 2 1 1 (by norm_num) (by norm_num)
        (by norm_num) (by norm_num) (by norm_num)]
    rcases le_total T (2*A) with ta | ta
    · linarith only [mul_le_mul_of_nonneg_left ta (sub_nonneg.mpr low),
        mul_le_mul_of_nonneg_left (show 2*(R-(A-B)) ≤ 14/25*D+3*g.gap x a b by
          linarith only [r₃, big, nD]) nA]
    have per : T + A ≤ 9/4*g.C := by
      have n := g.nonneg x a b
      unfold T A
      unfold gap at n
      linarith only [n]
    have mid : g.C*(R-(A-B)) ≤ g.C*(11/50*D+3/2*g.gap x a b) - D/2*(T-2*A) := by
      have test := g.mass x a b c e (3*g.C+D) (2*g.C) (2*g.C) g.C g.C
        (by linarith only [nD, scale]) (by linarith only [scale]) (by linarith only [scale])
        scale.le scale.le
      have v := mul_le_mul_of_nonneg_left big scale.le
      have w := mul_le_mul_of_nonneg_left big nD
      have d2 := sq_nonneg D
      apply le_of_mul_le_mul_left _ scale
      have z := mul_le_mul_of_nonneg_left v scale.le
      have y := mul_le_mul_of_nonneg_left w scale.le
      have u := mul_nonneg scale.le d2
      simp only [R, T, D, A, B, gap] at test z y u ⊢
      linarith only [test, z, y, u]
    have u1 := mul_le_mul_of_nonneg_left
      (show R-(A-B) ≤ 18/25*D by linarith only [r₂, big]) (sub_nonneg.mpr ta)
    have u2 := mul_le_mul_of_nonneg_right size (sub_nonneg.mpr ta)
    have u3 := mul_le_mul_of_nonneg_left
      (show T-2*A ≤ 12/25*g.C by linarith only [per, size]) scale.le
    have u4 := mul_le_mul_of_nonneg_left size scale.le
    have k : (18/25*g.C-A)*(T-2*A) ≤ 3/25*g.C*A := by
      linarith only [u2, u3, u4, sq_nonneg g.C]
    apply le_of_mul_le_mul_left _ scale
    linarith only [mul_le_mul_of_nonneg_left mid nA,
      mul_le_mul_of_nonneg_left u1 scale.le, mul_le_mul_of_nonneg_left k nD]
  have sq : L^2/2 ≤ (g.d a c - g.d b e)^2 + (g.d a e - g.d b c)^2 := by
    unfold L
    linarith only [sq_nonneg ((g.d a c - g.d b e) - (g.d a e - g.d b c))]
  have size' : 2*(A-B) ≤ A := by linarith only [size, small, low, r₂, nA]
  change (A-B)^2 ≤ (32/25*D)^2 + _ + _
  by_cases close : -A ≤ L ∧ L ≤ A
  · have skew : -(g.d x a - g.d x b)*L ≤ A*g.gap x a b + L^2 := by
      have test := g.mass x a b c e A (A-L) (A+L) 0 0
        nA (by linarith only [close.2]) (by linarith only [close.1]) le_rfl le_rfl
      apply le_of_mul_le_mul_left _ (show 0 < A by linarith only [size, scale])
      unfold gap
      unfold A at test ⊢
      linarith only [test]
    have pt : 2*A*(A-B-D+2*g.gap x a b) ≤
        (R-(A-B))*T - (g.d x a-g.d x b)*L := by
      unfold D R T L A B gap
      have p := g.pt a b x c
      have q := g.pt a b x e
      rw [g.sym a x, g.sym b x] at p q
      linarith only [p, q]
    have diff := mul_nonneg (sub_nonneg.mpr big)
      (show 0 ≤ A - (A-B+32/25*D) by linarith only [big, size'])
    linarith only [pt, cap, skew, diff, sq]
  · have large : A^2 ≤ L^2 := by
      rcases le_total L 0 with l | l
      · have d : L ≤ -A := by
          by_contra! q
          exact close ⟨q.le, l.trans nA⟩
        linarith only [mul_nonneg (show 0 ≤ -L-A by linarith only [d])
          (show 0 ≤ -L+A by linarith only [nA, l])]
      · have d : A ≤ L := by
          by_contra! q
          exact close ⟨(neg_nonpos.mpr nA).trans l, q.le⟩
        linarith only [mul_nonneg (sub_nonneg.mpr d) (add_nonneg l nA)]
    have aux := mul_nonneg (sub_nonneg.mpr size')
      (show 0 ≤ A+2*(A-B) by linarith only [big,nD,nA])
    linarith only [large, aux, sq, sq_nonneg (32/25*D), sq_nonneg (A-B)]

private theorem straight (x a b c e : X)
    (h : g.d a c + g.d b e ≤ g.d a e + g.d b c) :
    g.link x a b c e true := by
  simp only [link, if_true]
  have ha : 2*g.d a b ≤ (g.d a c + g.d b e) + (g.d a e + g.d b c) := by
    linarith only [g.tri a c b, g.tri a e b, g.sym b c, g.sym b e]
  have hb : 2*g.d c e ≤ (g.d a c + g.d b e) + (g.d a e + g.d b c) := by
    linarith only [g.tri c a e, g.tri c b e, g.sym a c, g.sym b c]
  refine ⟨g.d a b + g.d c e, g.d a e + g.d b c,
    add_nonneg (g.nonneg x a b) (g.nonneg x c e), h, ?_, ?_, ?_, ?_⟩
  · linarith only [ha, hb]
  · let D := g.gap x a b + g.gap x c e
    have est : (g.d a b - g.d c e)^2 ≤ (3/2*D)^2 +
        (g.d a c - g.d b e)^2 + (g.d a e - g.d b c)^2 := by
      by_cases large : 3/2*D ≤ g.d a b - g.d c e
      · exact g.imbalance x a b c e large
      by_cases rev : 3/2*D ≤ g.d c e - g.d a b
      · rw [show D = g.gap x c e + g.gap x a b from add_comm _ _] at rev
        have u := g.imbalance x c e a b rev
        rw [g.sym c a, g.sym e b, g.sym c b, g.sym e a] at u
        unfold D
        linarith only [u]
      · linarith only [mul_nonneg (sub_nonneg.mpr (le_of_not_ge large))
          (sub_nonneg.mpr (le_of_not_ge rev)), sq_nonneg (g.d a c - g.d b e),
          sq_nonneg (g.d a e - g.d b c)]
    unfold D at est
    linarith only [g.pt a b c e, est]
  · intro limit
    let D := g.gap x a b + g.gap x c e
    have est : (g.d a b - g.d c e)^2 ≤ (32/25*D)^2 +
        (g.d a c - g.d b e)^2 + (g.d a e - g.d b c)^2 := by
      by_cases large : 32/25*D ≤ g.d a b - g.d c e
      · exact g.tightImbalance x a b c e limit large
      by_cases rev : 32/25*D ≤ g.d c e - g.d a b
      · rw [show D = g.gap x c e + g.gap x a b from add_comm _ _] at rev
        have u := g.tightImbalance x c e a b (by rw [add_comm]; exact limit) rev
        rw [g.sym c a, g.sym e b, g.sym c b, g.sym e a] at u
        unfold D
        linarith only [u]
      · linarith only [mul_nonneg (sub_nonneg.mpr (le_of_not_ge large))
          (sub_nonneg.mpr (le_of_not_ge rev)), sq_nonneg (g.d a c - g.d b e),
          sq_nonneg (g.d a e - g.d b c)]
    unfold D at est
    linarith only [g.pt a b c e, est]
  · intro u hu
    have v := g.mass x a b c e (2+2*u) 1 1 1 1 (by linarith) (by norm_num)
      (by norm_num) (by norm_num) (by norm_num)
    unfold gap
    linarith only [v]

theorem chooseLink (x a b c e : X) : ∃ z, g.link x a b c e z := by
  rcases le_total (g.d a c + g.d b e) (g.d a e + g.d b c) with h | h
  · exact ⟨true, g.straight x a b c e h⟩
  · exact ⟨false, g.linkRight (g.straight x a b e c h)⟩

end Space
end QuantumNetwork
