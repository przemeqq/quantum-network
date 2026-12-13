import QuantumNetwork.Conflict

/-! Cubic stars in incidence form. Frames are the vertices of the cubic
graph and elements of X are its edges. A triangle partition excludes loops
and multiple edges. Each edge occurs in exactly two distinct stars. -/
namespace QuantumNetwork.Labels
open Slot Classical
variable {X : Type} {s : Finset (Frame X)}

def CubicStars (s : Finset (Frame X)) : Prop :=
  ∀ x : X, (s.filter fun a => ∃ i, a i = x).card = 2

private theorem other (h : CubicStars s) {a b d : Frame X}
    (ha : a ∈ s) (hb : b ∈ s) (hd : d ∈ s) (ab : a ≠ b) (ad : a ≠ d)
    {i j k : Slot} (e : a i = b j) (g : a i = d k) : b = d := by
  by_contra bd
  have sub : ({a,b,d} : Finset _) ⊆ s.filter (fun t => ∃ u, t u = a i) := by
    intro t ht
    simp only [Finset.mem_insert, Finset.mem_singleton] at ht
    rcases ht with rfl | rfl | rfl
    · exact Finset.mem_filter.mpr ⟨ha, i, rfl⟩
    · exact Finset.mem_filter.mpr ⟨hb, j, e.symm⟩
    · exact Finset.mem_filter.mpr ⟨hd, k, g.symm⟩
  have u := Finset.card_le_card sub
  rw [h] at u
  simp [ab, ad, bd] at u

private def count (k i j l : Slot) : ℕ :=
  (if i = k then 1 else 0) + (if j = k then 1 else 0) + (if l = k then 1 else 0)

private theorem once {f : Frame Slot} (hf : Function.Injective f) (k : Slot) :
    count k (f I) (f O) (f S) = 1 := by
  have h : ∀ i j l k, rainbow i j l → count k i j l = 1 := by
    intro i j l u
    cases i <;> cases j <;> cases l <;> cases u <;> decide
  exact h _ _ _ _ ⟨hf.ne (by decide),hf.ne (by decide),hf.ne (by decide)⟩

private theorem full {f : Frame Slot} (h : ∀ k, count k (f I) (f O) (f S) ≠ 0) :
    Function.Injective f := by
  have t : ∀ i j l, count I i j l ≠ 0 → count O i j l ≠ 0 →
      count S i j l ≠ 0 → rainbow i j l := by
    intro i j l
    cases i <;> cases j <;> cases l <;> decide
  obtain ⟨u,v,w⟩ := t _ _ _ (h I) (h O) (h S)
  intro i j
  cases i <;> cases j <;> simp [u,v,w,u.symm,v.symm,w.symm]

variable [Fintype X]

private theorem incidence (hs : TrianglePartition s) (hc : CubicStars s) (w : X → ℕ) :
    ∑ a ∈ s, (w (a I) + w (a O) + w (a S)) = 2 * ∑ x, w x := by
  let value (a : Frame X) (x : X) := if ∃ i, a i = x then w x else 0
  have row (a : Frame X) (ha : a ∈ s) :
      w (a I) + w (a O) + w (a S) = ∑ x, value a x := by
    have entry (x : X) : value a x =
        (if a I = x then w x else 0) + (if a O = x then w x else 0) +
        (if a S = x then w x else 0) := by
      unfold value
      split
      · next h =>
          obtain ⟨i,rfl⟩ := h
          cases i <;> simp [(hs.inj a ha).eq_iff]
      · next h =>
          push_neg at h
          simp [h]
    simp_rw [entry, Finset.sum_add_distrib]
    simp
  rw [Finset.sum_congr rfl row, Finset.sum_comm, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro x _
  unfold value
  rw [← Finset.sum_filter, Finset.sum_const, hc, smul_eq_mul]

/-- The parity lemma makes a proper colouring outside one star extend
over that star. Every colour has even total incidence count. -/
theorem deleteStar (hs : TrianglePartition s) (hc : CubicStars s)
    (bad : ¬ ThreeColourable s) {a : Frame X} (ha : a ∈ s) :
    ¬ ThreeColourable (s.erase a) := by
  rintro ⟨f,hf⟩
  apply bad
  refine ⟨f, fun b hb => ?_⟩
  by_cases e : b = a
  · subst b
    apply full
    intro k zero
    have even := incidence hs hc (fun _ => 1)
    simp at even
    let w (x : X) : ℕ := if f x = k then 1 else 0
    have total := incidence hs hc w
    have inside : ∑ b ∈ s.erase a, (w (b I) + w (b O) + w (b S)) = (s.erase a).card := by
      rw [Finset.sum_congr rfl (f := fun b : Frame X => w (b I) + w (b O) + w (b S))
        (g := fun _ => 1) (fun b hb => once (hf b hb) k)]
      simp
    rw [← Finset.sum_erase_add _ _ ha, inside,
        show w (a I) + w (a O) + w (a S) = 0 from zero, Finset.card_erase_of_mem ha] at total
    have pos := Finset.card_pos.mpr ⟨a,ha⟩
    omega
  · exact hf b (Finset.mem_erase.mpr ⟨e,hb⟩)

private theorem common {i j k l : Slot} (a : i ≠ j) (b : k ≠ l) :
    ∃ z, (z = i ∨ z = j) ∧ (z = k ∨ z = l) := by
  by_cases u : i = k ∨ i = l
  · exact ⟨i, Or.inl rfl, u⟩
  refine ⟨j, Or.inr rfl, ?_⟩
  revert a b u
  cases i <;> cases j <;> cases k <;> cases l <;> decide

private theorem adjust (f : Frame Slot) (inj : Function.Injective f)
    (i j z : Slot) (hz : z = f i ∨ z = f j) :
    ∃ g : Frame Slot, Function.Injective g ∧ g j = z ∧ ∀ k, k ≠ i → k ≠ j → g k = f k := by
  rcases hz with rfl | rfl
  · refine ⟨f ∘ Equiv.swap i j, inj.comp (Equiv.swap i j).injective, ?_, ?_⟩
    · simp
    · intro k a b
      exact congrArg f (Equiv.swap_apply_of_ne_of_ne a b)
  · exact ⟨f,inj,rfl,fun _ _ _ => rfl⟩

omit [Fintype X] in
private theorem restricted (hs : TrianglePartition s) (a : Frame X) :
    TrianglePartition (s.erase a) :=
  ⟨fun q hq => hs.inj q (Finset.mem_of_mem_erase hq),
    fun q hq r hr => hs.meet q (Finset.mem_of_mem_erase hq) r (Finset.mem_of_mem_erase hr)⟩

omit [Fintype X] in
private theorem Clash.rev {c : Frame X → Frame Slot} {a b : Frame X}
    (h : Clash c a b) : Clash c b a := by
  obtain ⟨ne,i,j,e,g⟩ := h
  exact ⟨ne.symm,j,i,e.symm,g.symm⟩

private theorem afterErase (hs : TrianglePartition s) (hc : CubicStars s)
    (bad : ¬ ThreeColourable s) (c : Frame X → Frame Slot)
    (inj : ∀ a ∈ s, Function.Injective (c a)) {a b : Frame X} (ha : a ∈ s)
    (meet : ∀ u ∈ s, ∀ v ∈ s, Clash c u v →
        a = u ∨ a = v ∨ b = u ∨ b = v) :
    ∃ d ∈ s, d ≠ a ∧ Clash c b d := by
  obtain ⟨u,hu,v,hv,t⟩ := clashExists (restricted hs a) (deleteStar hs hc bad ha) c
    (fun q hq => inj q (Finset.mem_of_mem_erase hq))
  obtain ⟨ua,us⟩ := Finset.mem_erase.mp hu
  obtain ⟨va,vs⟩ := Finset.mem_erase.mp hv
  rcases meet u us v vs t with e|e|e|e
  · exact absurd e ua.symm
  · exact absurd e va.symm
  · subst u; exact ⟨v,vs,va,t⟩
  · subst v; exact ⟨u,us,ua,t.rev⟩


/-- Suppose the three edges of a triangle carry all conflicts. After
erasing a, each of b and d can exchange the colour on its free end with
that of their common edge. Two sets of two colours necessarily meet. -/
private theorem repair (hs : TrianglePartition s) (hc : CubicStars s)
    (bad : ¬ ThreeColourable s) (c : Frame X → Frame Slot)
    (inj : ∀ a ∈ s, Function.Injective (c a)) {a b d : Frame X}
    (ha : a ∈ s) (hb : b ∈ s) (hd : d ∈ s)
    (ab : Clash c a b) (ad : Clash c a d) (bd : Clash c b d)
    (onlyBD : ∀ u ∈ s, ∀ v ∈ s, u ≠ a → v ≠ a → Clash c u v →
        (u = b ∧ v = d) ∨ (u = d ∧ v = b)) : False := by
  obtain ⟨nab,i,j,e,_⟩ := ab
  obtain ⟨nad,k,l,f,_⟩ := ad
  obtain ⟨nbd,p,q,r,_⟩ := bd
  have jp : j ≠ p := by
    rintro rfl
    exact nad (other hc hb ha hd nab.symm nbd e.symm r)
  have lq : l ≠ q := by
    rintro rfl
    exact nab (other hc hd ha hb nad.symm nbd.symm f.symm r.symm)
  obtain ⟨z,zb,zd⟩ := common ((inj b hb).ne jp) ((inj d hd).ne lq)
  obtain ⟨B,hB,Bp,fixB⟩ := adjust (c b) (inj b hb) j p z zb
  obtain ⟨D,hD,Dq,fixD⟩ := adjust (c d) (inj d hd) l q z zd
  let g (u : Frame X) := if u = b then B else if u = d then D else c u
  have gb : g b = B := by simp [g]
  have gd : g d = D := by simp [g,nbd.symm]
  have gi (u) (hu : u ∈ s.erase a) : Function.Injective (g u) := by
    unfold g
    split
    · exact hB
    split
    · exact hD
    exact inj u (Finset.mem_of_mem_erase hu)
  have agree : ¬ Clash g b d := by
    rintro ⟨_,u,v,t,w⟩
    have up := hs.meet b hb d hd nbd u v p q t r
    have vq := hs.meet d hd b hb nbd.symm v u q p t.symm r.symm
    exact w (by rw [up,vq,gb,gd,Bp,Dq])
  have fixed (u v) (hu : u ∈ s) (hv : v ∈ s) (va : v ≠ a) (uv : u ≠ v)
      (notBD : ¬ (u = b ∧ v = d)) (notDB : ¬ (u = d ∧ v = b))
      (x y) (t : u x = v y) : g u x = c u x := by
    by_cases ub : u = b
    · subst u
      rw [gb]
      apply fixB
      · rintro rfl
        exact va (other hc hu hv ha uv nab.symm t e.symm)
      · rintro rfl
        exact notBD ⟨rfl,other hc hu hv hd uv nbd t r⟩
    by_cases ud : u = d
    · subst u
      rw [gd]
      apply fixD
      · rintro rfl
        exact va (other hc hu hv ha uv nad.symm t f.symm)
      · rintro rfl
        exact notDB ⟨rfl,other hc hu hv hb uv nbd.symm t r.symm⟩
    simp [g,ub,ud]
  obtain ⟨u,hu,v,hv,t⟩ := clashExists (restricted hs a) (deleteStar hs hc bad ha) g gi
  obtain ⟨ua,us⟩ := Finset.mem_erase.mp hu
  obtain ⟨va,vs⟩ := Finset.mem_erase.mp hv
  have h₁ : ¬ (u = b ∧ v = d) := by rintro ⟨rfl,rfl⟩; exact agree t
  have h₂ : ¬ (u = d ∧ v = b) := by rintro ⟨rfl,rfl⟩; exact agree t.rev
  obtain ⟨uv,x,y,h,ne⟩ := t
  rw [fixed u v us vs va uv h₁ h₂ x y h,
      fixed v u vs us ua uv.symm (fun e => h₂ e.symm) (fun e => h₁ e.symm) y x h.symm] at ne
  exact (onlyBD u us v vs ua va ⟨uv,x,y,h,ne⟩).elim h₁ h₂

/-- Two disjoint conflicts in every local labelling of a class-two
simple cubic graph, represented by its family of incident triples. -/
theorem parity (hs : TrianglePartition s) (hc : CubicStars s)
    (bad : ¬ ThreeColourable s) : TwoConflicts s := by
  intro c inj
  by_contra no
  have touched (a) (ha : a ∈ s) (b) (hb : b ∈ s) (ab : Clash c a b)
      (u) (hu : u ∈ s) (v) (hv : v ∈ s) (uv : Clash c u v) :
      a = u ∨ a = v ∨ b = u ∨ b = v := by
    by_contra! h
    exact no ⟨a,ha,b,hb,u,hu,v,hv,ab,uv,h⟩
  obtain ⟨a,ha,b,hb,ab⟩ := clashExists hs bad c inj
  obtain ⟨d,hd,da,bd⟩ := afterErase hs hc bad c inj ha (touched a ha b hb ab)
  obtain ⟨e,he,eb,ae⟩ := afterErase hs hc bad c inj hb (touched b hb a ha ab.rev)
  have de : d = e := by
    have v := touched b hb d hd bd a ha e he ae
    exact (v.resolve_left ab.1.symm |>.resolve_left eb.symm).resolve_left da
  subst e
  apply repair hs hc bad c inj ha hb hd ab ae bd
  intro u hu v hv ua va uv
  have x := touched a ha b hb ab u hu v hv uv
  have y := touched a ha d hd ae u hu v hv uv
  rcases (x.resolve_left ua.symm).resolve_left va.symm with bu | bv <;>
    rcases (y.resolve_left ua.symm).resolve_left va.symm with du | dv
  · exact absurd (bu.trans du.symm) bd.1
  · exact Or.inl ⟨bu.symm, dv.symm⟩
  · exact Or.inr ⟨du.symm, bv.symm⟩
  · exact absurd (bv.trans dv.symm) bd.1

/-- Geometric bound in star coordinates. The order hypothesis is explicit. -/
theorem cubicBound (hs : TrianglePartition s) (hc : CubicStars s)
    (bad : ¬ ThreeColourable s) (n : 10 ≤ s.card) :
    partitionKappa s ≤ 9*(s.card:ℝ)/4 - min (((s.card:ℝ)+34)/80) (3/5) :=
  twoPairBound s (parity hs hc bad) n

end QuantumNetwork.Labels
