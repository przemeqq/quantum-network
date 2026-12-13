import QuantumNetwork.Transport
import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-!
A uniform gap for graphs presented by a partition into triangles.
A frame lists the three vertices of a triangle in any initial order.
The proof builds a consistently labelled component, then removes it.
No assumption on the number of triangles through a vertex is needed.
-/
namespace QuantumNetwork
open Slot Classical
variable {X : Type}

/-- Within each triple the vertices are distinct. Distinct triples meet
in at most one vertex, so each represented edge occurs exactly once. -/
structure TrianglePartition (s : Finset (Frame X)) : Prop where
  inj : ∀ q ∈ s, Function.Injective q
  meet : ∀ q ∈ s, ∀ r ∈ s, q ≠ r → ∀ i j k l, q i = r j → q k = r l → i = k

/-- All three edges of each triangle have differently coloured ends. -/
def ThreeColourable (s : Finset (Frame X)) : Prop :=
  ∃ c : X → Slot, ∀ q ∈ s, Function.Injective (c ∘ q)

private def Agree (u v : Frame X) := ∀ i j, u i = v j → i = j

private theorem agreesSelf {q : Frame X} (h : Function.Injective q) (p : Equiv.Perm Slot) :
    Agree (q ∘ p) (q ∘ p) := fun _ _ e => p.injective (h e)

private theorem shared {s : Finset (Frame X)} (hs : TrianglePartition s)
    {x z : Frame X} (hx : x ∈ s) (hz : z ∈ s) (hne : x ≠ z)
    (a p : Equiv.Perm Slot) (i j : Slot) (h : (x ∘ a) i = z j) (hp : p i = j) :
    Agree (x ∘ a) (z ∘ p) := by
  intro k l e
  have t := a.injective (hs.meet x hx z hz hne (a k) (p l) (a i) j e h)
  subst k
  exact p.injective (hp.trans (hs.inj z hz (h.symm.trans e)))

namespace Space
variable (g : Space X)

/-- A common coefficient for all distinct pairs in a set. -/
private def Fits (s : Finset (Frame X)) (k : ℝ) : Prop :=
  ∀ a ∈ s, ∀ b ∈ s, a ≠ b → ∀ {h}, Cheap g.C (g.loss a + g.loss b) h →
    h ≤ k*(g.loss a + g.loss b)

/-- Keep the same labelling for all valid transport coefficients. -/
private def Good (s : Finset (Frame X)) : Prop :=
  ∃ f : Frame X → Frame X,
    (∀ x ∈ s, ∃ p : Equiv.Perm Slot, f x = x ∘ p) ∧
    ∀ x ∈ s, ∀ y ∈ s, Agree (f x) (f y) ∧
      ∀ k : ℝ, 0 ≤ k → g.Fits s k →
        g.dist3 (f x) (f y) ≤ 2*k*(∑ q ∈ s, g.loss q) - k*g.loss x - k*g.loss y

private theorem monoLoss {s t : Finset (Frame X)} (h : s ⊆ t) :
    ∑ q ∈ s, g.loss q ≤ ∑ q ∈ t, g.loss q :=
  Finset.sum_le_sum_of_subset_of_nonneg h (fun _ _ _ => g.nonneg _ _ _)

/-- A pair misses at least one of the three triangles at a conflict. -/
private theorem spare {s : Finset (Frame X)} {x y z a b : Frame X}
    (hx : x ∈ s) (hy : y ∈ s) (hz : z ∈ s) (xy : x ≠ y) (xz : x ≠ z) (yz : y ≠ z)
    (ha : a ∈ s) (hb : b ∈ s) (ab : a ≠ b) {m : ℝ}
    (mx : m ≤ g.loss x) (my : m ≤ g.loss y) (mz : m ≤ g.loss z) :
    g.loss a + g.loss b + m ≤ ∑ q ∈ s, g.loss q := by
  have third {w : Frame X} (hw : w ∈ s) (mw : m ≤ g.loss w) (h : w ∉ ({a,b} : Finset _)) :
      g.loss a + g.loss b + m ≤ ∑ q ∈ s, g.loss q := by
    have sub : insert w ({a,b} : Finset _) ⊆ s :=
      Finset.insert_subset hw (Finset.insert_subset ha (Finset.singleton_subset_iff.mpr hb))
    have L := g.monoLoss sub
    rw [Finset.sum_insert h, Finset.sum_insert (by simpa using ab), Finset.sum_singleton] at L
    linarith only [L, mw]
  by_cases ax : x ∈ ({a,b} : Finset _)
  · by_cases ay : y ∈ ({a,b} : Finset _)
    · apply third hz mz
      intro az
      simp only [Finset.mem_insert, Finset.mem_singleton] at ax ay az
      rcases ax with rfl | rfl <;> rcases ay with rfl | rfl <;>
        rcases az with rfl | rfl <;> contradiction
    · exact third hy my ay
  · exact third hx mx ax

set_option maxHeartbeats 600000 in
/-- If two alignments of z disagree, the broken path z → x → y → z
gives a nonidentity permutation. Rotate this path to each of its three
starting points. The middle segment may stand for many old triangles. -/
private theorem uniqueOrder (x y z : Frame X) (p r : Equiv.Perm Slot)
    {D : ℝ} (hd : g.loss z + g.loss x + g.loss y ≤ D) (small : D < 3/16*g.C)
    {m : ℝ} (nm : 0 ≤ m) (minLoss : m = g.loss z ∨ m = g.loss x ∨ m = g.loss y)
    (low : ∀ k : ℝ, 0 ≤ k →
      (∀ {P h}, Cheap g.C P h → P+m ≤ D → h ≤ k*P) →
      g.dist3 (z ∘ p) x + g.dist3 x y + g.dist3 y (z ∘ r) ≤ 2*k*D) : p = r := by
  by_contra hn
  let a := r.trans p.symm
  have ha : a ≠ Equiv.refl _ := by
    intro he
    apply hn
    ext i
    have e : p (a i) = p i := by rw [he]; rfl
    simpa [a] using e.symm
  let w := z ∘ p
  have eq : w ∘ a = z ∘ r := by funext i; simp [w, a]
  have hw := g.returnCost w a ha
  have hx := g.returnCost x a ha
  have hy := g.returnCost y a ha
  have e : g.loss w = g.loss z := g.relabelLoss z p
  rw [e] at hw
  rw [← eq] at low
  have wx := g.relabel3 w x a
  have xy := g.relabel3 x y a
  have loop (b c d e : Frame X) :
      g.dist3 b e ≤ g.dist3 b c + g.dist3 c d + g.dist3 d e := by
    linarith only [g.tri3 b c e, g.tri3 c d e]
  have lw := loop w x y (w ∘ a)
  have lx := loop x y (w ∘ a) (x ∘ a)
  have ly := loop y (w ∘ a) (x ∘ a) (y ∘ a)
  rw [wx] at lx
  rw [wx, xy] at ly
  let H := g.dist3 w x + g.dist3 x y + g.dist3 y (w ∘ a)
  have lower : 5/4*g.C - 6*m ≤ H := by
    unfold H
    rcases minLoss with h | h | h
    · linarith only [hw, lw, h]
    · linarith only [hx, lx, h]
    · linarith only [hy, ly, h]
  -- Each upper bound on the loop raises the minimum loss m, which
  -- reduces the available loss P on every pair, even on the old path.
  have h₀ : H ≤ 2*(29/10)*D := low (29/10) (by norm_num)
    (fun cert rem => cert.at190 (by linarith only [rem, nm, small, cert.choose_spec.choose_spec.1]))
  have h₁ : H ≤ 2*(53/20)*D := low (53/20) (by norm_num)
    (fun cert rem => cert.at161 (by linarith only [rem, lower, h₀, small, nm]))
  have h₂ : H ≤ 2*(5/2)*D := low (5/2) (by norm_num)
    (fun cert rem => cert.at145 (by linarith only [rem, lower, h₁, small, nm]))
  have h₃ : H ≤ 2*(12/5)*D := low (12/5) (by norm_num)
    (fun cert rem => cert.at136 (by linarith only [rem, lower, h₂, small, nm]))
  have h₄ : H ≤ 2*(47/20)*D := low (47/20) (by norm_num)
    (fun cert rem => cert.at130 (by linarith only [rem, lower, h₃, small, nm]))
  have h₅ : H ≤ 2*(7/3)*D := low (7/3) (by norm_num)
    (fun cert rem => cert.atFinal (by linarith only [rem, lower, h₄, small, nm]))
  unfold H at h₅
  have nx : 0 ≤ g.loss x := g.nonneg _ _ _
  have ny : 0 ≤ g.loss y := g.nonneg _ _ _
  have nz : 0 ≤ g.loss z := g.nonneg _ _ _
  linarith only [hw, hx, hy, lw, lx, ly, hd, small, h₅, nx, ny, nz]

private theorem singleGood {x : Frame X} (h : Function.Injective x) : g.Good {x} := by
  refine ⟨id, fun _ _ => ⟨Equiv.refl _, rfl⟩, ?_⟩
  simp only [Finset.mem_singleton, Finset.sum_singleton, id_eq]
  rintro _ rfl _ rfl
  refine ⟨fun _ _ e => h e, ?_⟩
  intro k _ _
  rw [g.self3]
  linarith

/-- Extend across one common vertex. At any other contact, compare the
two candidate orders on z using the cost of the old pair x,y. -/
private theorem extend {t s : Finset (Frame X)} (ht : TrianglePartition t)
    (small : ∑ q ∈ t, g.loss q < 3/16*g.C) (sub : s ⊆ t) (good : g.Good s)
    {x z : Frame X} (hx : x ∈ s) (hz : z ∈ t) (out : z ∉ s)
    {i j : Slot} (edge : x i = z j) : g.Good (insert z s) := by
  obtain ⟨f, order, pairs⟩ := good
  obtain ⟨a, ha⟩ := order x hx
  have eq : f x (a.symm i) = z j := by simp [ha, edge]
  obtain ⟨p, hp, cp⟩ := g.align (f x) z _ _ eq
  have norm (y : Frame X) (hy : y ∈ s) : g.loss (f y) = g.loss y := by
    obtain ⟨b, hb⟩ := order y hy
    rw [hb, g.relabelLoss]
  rw [norm x hx] at cp
  have ne (y : Frame X) (hy : y ∈ s) : y ≠ z := by rintro rfl; contradiction
  let D := ∑ q ∈ insert z s, g.loss q
  have sumD : D = g.loss z + ∑ q ∈ s, g.loss q := Finset.sum_insert out
  have dt : D < 3/16*g.C := lt_of_le_of_lt (g.monoLoss (Finset.insert_subset hz sub)) small
  have restrict {k : ℝ} (cap : g.Fits (insert z s) k) : g.Fits s k :=
    fun u hu v hv => cap u (Finset.mem_insert_of_mem hu) v (Finset.mem_insert_of_mem hv)
  have here {k : ℝ} (cap : g.Fits (insert z s) k) (u : Frame X) (hu : u ∈ s)
      {v : ℝ} (p : Cheap g.C (g.loss u + g.loss z) v) : v ≤ k*(g.loss u + g.loss z) :=
    cap u (Finset.mem_insert_of_mem hu) z (Finset.mem_insert_self _ _) (ne u hu) p
  have compat (y : Frame X) (hy : y ∈ s) : Agree (f y) (z ∘ p) := by
    by_cases h : x = y
    · subst y
      rw [ha] at eq ⊢
      exact shared ht (sub hx) hz (ne x hx) a p _ _ eq hp
    intro k l e
    obtain ⟨r, hr, cr⟩ := g.align (f y) z k (p l) e
    rw [norm y hy] at cr
    have budget : g.loss z + g.loss (f x) + g.loss (f y) ≤ D := by
      have sub2 : ({x,y} : Finset (Frame X)) ⊆ s := by
        exact Finset.insert_subset hx (Finset.singleton_subset_iff.mpr hy)
      have bound := g.monoLoss sub2
      rw [Finset.sum_insert (by simpa using h), Finset.sum_singleton] at bound
      rw [sumD, norm x hx, norm y hy, add_assoc]
      exact add_le_add_left bound _
    let m := min (g.loss z) (min (g.loss x) (g.loss y))
    have nm : 0 ≤ m := le_min (g.nonneg _ _ _) (le_min (g.nonneg _ _ _) (g.nonneg _ _ _))
    have mz : m ≤ g.loss z := min_le_left _ _
    have mx : m ≤ g.loss x := le_trans (min_le_right _ _) (min_le_left _ _)
    have my : m ≤ g.loss y := le_trans (min_le_right _ _) (min_le_right _ _)
    have minLoss : m = g.loss z ∨ m = g.loss (f x) ∨ m = g.loss (f y) := by
      rw [norm x hx, norm y hy]
      rcases min_choice (g.loss z) (min (g.loss x) (g.loss y)) with l | l
      · exact Or.inl l
      · right
        change m = min (g.loss x) (g.loss y) at l
        rw [l]
        exact min_choice _ _
    have same := g.uniqueOrder (f x) (f y) z p r budget dt nm minLoss (by
      intro coeff nk cost
      have cap : g.Fits (insert z s) coeff := by
        intro u hu v hv uv val cert
        exact cost cert (g.spare (Finset.mem_insert_of_mem hx) (Finset.mem_insert_of_mem hy)
          (Finset.mem_insert_self _ _) h (ne x hx) (ne y hy) hu hv uv mx my mz)
      rw [g.sym3 (z ∘ p), sumD]
      linarith only [here cap x hx cp, here cap y hy cr, (pairs x hx y hy).2 coeff nk (restrict cap)])
    rw [← same] at hr
    exact p.injective hr
  have cross (y : Frame X) (hy : y ∈ s) (k : ℝ) (nk : 0 ≤ k)
      (cap : g.Fits (insert z s) k) :
      g.dist3 (f y) (z ∘ p) ≤ 2*k*D - k*g.loss y - k*g.loss z := by
    rw [sumD]
    linarith only [here cap x hx cp, g.tri3 (f y) (f x) (z ∘ p),
      (pairs y hy x hx).2 k nk (restrict cap)]
  let F := fun q => if q = z then z ∘ p else f q
  have old (y : Frame X) (hy : y ∈ s) : F y = f y := if_neg (ne y hy)
  have new : F z = z ∘ p := if_pos rfl
  refine ⟨F, ?_, ?_⟩
  · intro y hy
    rcases Finset.mem_insert.mp hy with rfl | hy
    · exact ⟨p, new⟩
    · rw [old y hy]
      exact order y hy
  intro u hu v hv
  change Agree (F u) (F v) ∧ ∀ k : ℝ, 0 ≤ k → g.Fits (insert z s) k →
    g.dist3 (F u) (F v) ≤ 2*k*D - k*g.loss u - k*g.loss v
  rcases Finset.mem_insert.mp hu with eqU | hu <;> rcases Finset.mem_insert.mp hv with eqV | hv
  · subst u; subst v
    rw [new, g.self3]
    refine ⟨agreesSelf (ht.inj z hz) p, ?_⟩
    have sn : 0 ≤ ∑ q ∈ s, g.loss q := Finset.sum_nonneg fun _ _ => g.nonneg _ _ _
    intro k nk _
    rw [sumD]
    linarith only [mul_nonneg nk sn]
  · subst u
    rw [new, old v hv, g.sym3]
    exact ⟨fun k l e => (compat v hv l k e.symm).symm, by
      intro k nk cap
      linarith only [cross v hv k nk cap]⟩
  · subst v
    rw [new, old u hu]
    exact ⟨compat u hu, cross u hu⟩
  · rw [old u hu, old v hv]
    have h0 : 0 ≤ g.loss z := g.nonneg _ _ _
    refine ⟨(pairs u hu v hv).1, ?_⟩
    intro k nk cap
    rw [sumD]
    linarith only [(pairs u hu v hv).2 k nk (restrict cap), mul_nonneg nk h0]

private theorem colourGood {s : Finset (Frame X)} (h : g.Good s) : ThreeColourable s := by
  obtain ⟨f, order, pairs⟩ := h
  let seen (v : X) := ∃ i : Slot, ∃ q ∈ s, f q i = v
  let c (v : X) : Slot := if h : seen v then h.choose else I
  have lab (q : Frame X) (hq : q ∈ s) (i : Slot) : c (f q i) = i := by
    have e : seen (f q i) := ⟨i, q, hq, rfl⟩
    unfold c
    rw [dif_pos e]
    obtain ⟨r, hr, eq⟩ := e.choose_spec
    exact (pairs r hr q hq).1 _ _ eq
  refine ⟨c, ?_⟩
  intro q hq i j eq
  obtain ⟨p, hp⟩ := order q hq
  have l (k : Slot) : c (q k) = p.symm k := by simpa [hp] using lab q hq (p.symm k)
  exact p.symm.injective ((l i).symm.trans (eq.trans (l j)))

/-- Grow a maximal consistently labelled component. Any remaining
triangle must be vertex-disjoint from it, so colours can be combined. -/
theorem colourOfSmall (s : Finset (Frame X)) (hs : TrianglePartition s)
    (small : ∑ q ∈ s, g.loss q < 3/16*g.C) : ThreeColourable s := by
  induction s using Finset.strongInductionOn with
  | _ s ih =>
    by_cases h : s.Nonempty
    · obtain ⟨x, hx⟩ := h
      let sets := s.powerset.filter (fun t => x ∈ t ∧ g.Good t)
      have ne : sets.Nonempty := by
        refine ⟨{x}, Finset.mem_filter.mpr ⟨Finset.mem_powerset.mpr ?_, ?_⟩⟩
        · exact Finset.singleton_subset_iff.mpr hx
        · exact ⟨Finset.mem_singleton_self _, g.singleGood (hs.inj x hx)⟩
      obtain ⟨t, ht, maxT⟩ := Finset.exists_max_image sets Finset.card ne
      obtain ⟨st, xt, good⟩ := Finset.mem_filter.mp ht
      have sub := Finset.mem_powerset.mp st
      let used (v : X) := ∃ q ∈ t, ∃ i, q i = v
      have apart (z : Frame X) (hz : z ∈ s \ t) (j : Slot) : ¬used (z j) := by
        rintro ⟨y, hy, i, eq⟩
        obtain ⟨inS, out⟩ := Finset.mem_sdiff.mp hz
        have ext := g.extend hs small sub good hy inS out eq
        have bigger : insert z t ∈ sets := Finset.mem_filter.mpr
          ⟨Finset.mem_powerset.mpr (Finset.insert_subset inS sub), Finset.mem_insert_of_mem xt, ext⟩
        exact (Finset.card_lt_card (Finset.ssubset_insert out)).not_ge (maxT _ bigger)
      have rest : s \ t ⊆ s := Finset.sdiff_subset
      have hr : TrianglePartition (s \ t) :=
        ⟨fun q hq => hs.inj q (rest hq),
          fun q hq r hr => hs.meet q (rest hq) r (rest hr)⟩
      obtain ⟨c, hc⟩ := g.colourGood good
      obtain ⟨b, hb⟩ := ih (s \ t) (Finset.sdiff_ssubset sub ⟨x, xt⟩) hr
        (lt_of_le_of_lt (g.monoLoss rest) small)
      refine ⟨fun v => if used v then c v else b v, ?_⟩
      intro q hq i j eq
      by_cases qt : q ∈ t
      · have u (k : Slot) : used (q k) := ⟨q, qt, k, rfl⟩
        simp only [Function.comp_apply, if_pos (u _)] at eq
        exact hc q qt eq
      · have qr := Finset.mem_sdiff.mpr ⟨hq, qt⟩
        simp only [Function.comp_apply, if_neg (apart q qr _)] at eq
        exact hb q qr eq
    · exact ⟨fun _ => I, fun q hq => (h ⟨q, hq⟩).elim⟩

theorem uniformGap (s : Finset (Frame X)) (hs : TrianglePartition s)
    (bad : ¬ThreeColourable s) : 3/16*g.C ≤ ∑ q ∈ s, g.loss q :=
  le_of_not_gt (fun h => bad (g.colourOfSmall s hs h))

end Space
end QuantumNetwork
