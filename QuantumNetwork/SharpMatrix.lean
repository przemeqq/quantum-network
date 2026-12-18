import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace QuantumNetwork.Sharp

/-- A symmetric integer matrix stored by its upper triangular rows, including the diagonal. -/
abbrev SharpMatrix := List (List ℤ)

def dot : List ℤ → List ℝ → ℝ
  | c :: cs, x :: xs => (c : ℝ) * x + dot cs xs
  | _, _ => 0

def evalMatrix : SharpMatrix → List ℝ → ℝ
  | (a :: bs) :: m, x :: xs =>
    (a : ℝ) * x ^ 2 + 2 * x * dot bs xs + evalMatrix m xs
  | [] :: m, _ :: xs => evalMatrix m xs
  | _, _ => 0

private def exactDiv (d n : ℤ) : Option ℤ :=
  let q := n / d
  if d * q = n then some q else none

private theorem exactDiv_sound {d n q : ℤ} (h : exactDiv d n = some q) :
    (d : ℝ) * (q : ℝ) = (n : ℝ) := by
  simp only [exactDiv] at h
  split at h
  · rename_i he
    cases h
    exact_mod_cast he
  · contradiction

private def schurRow (d a b : ℤ) : List ℤ → List ℤ → Option (List ℤ)
  | [], [] => some []
  | c :: cs, e :: es => do
    let q ← exactDiv d (a * c - b * e)
    let qs ← schurRow d a b cs es
    return q :: qs
  | _, _ => none

private def schur (d a : ℤ) : SharpMatrix → List ℤ → Option SharpMatrix
  | [], [] => some []
  | (c :: cs) :: m, b :: bs => do
    let q ← exactDiv d (a * c - b * b)
    let qs ← schurRow d a b cs bs
    let next ← schur d a m bs
    return (q :: qs) :: next
  | _, _ => none

private def checkAux : ℕ → ℤ → SharpMatrix → Bool
  | _, _, [] => true
  | fuel + 1, d, (a :: bs) :: m =>
    if 0 < a then
      match schur d a m bs with
      | some next => checkAux fuel a next
      | none => false
    else false
  | _, _, _ => false

/-- Check each positive pivot and the exact divisions of fraction-free Schur elimination. -/
def checkPositive (m : SharpMatrix) : Bool := checkAux m.length 1 m

private theorem schurRow_sound {d a b : ℤ} {cs es qs : List ℤ}
    (h : schurRow d a b cs es = some qs) (v : List ℝ) :
    (d : ℝ) * dot qs v = (a : ℝ) * dot cs v - (b : ℝ) * dot es v := by
  induction cs generalizing es qs v with
  | nil =>
    cases es <;> simp [schurRow] at h
    subst qs
    simp [dot]
  | cons c cs ih =>
    cases es with
    | nil => simp [schurRow] at h
    | cons e es =>
      cases hq : exactDiv d (a * c - b * e) with
      | none => simp [schurRow, hq] at h
      | some q =>
        cases hqs : schurRow d a b cs es with
        | none => simp [schurRow, hq, hqs] at h
        | some rest =>
          have hcast := exactDiv_sound hq
          push_cast at hcast
          simp [schurRow, hq, hqs] at h
          subst qs
          cases v with
          | nil => simp [dot]
          | cons x v =>
            simp only [dot]
            calc
              _ = ((d : ℝ) * q) * x + (d : ℝ) * dot rest v := by ring
              _ = _ := by rw [hcast, ih hqs v]; ring

private theorem schur_sound {d a : ℤ} {m next : SharpMatrix} {bs : List ℤ}
    (h : schur d a m bs = some next) (v : List ℝ) :
    next.length = m.length ∧
    (d : ℝ) * evalMatrix next v = (a : ℝ) * evalMatrix m v - dot bs v ^ 2 := by
  induction m generalizing bs next v with
  | nil =>
    cases bs <;> simp [schur] at h
    subst next
    cases v <;> simp [dot, evalMatrix]
  | cons row m ih =>
    cases row with
    | nil => cases bs <;> simp [schur] at h
    | cons c cs =>
      cases bs with
      | nil => simp [schur] at h
      | cons b bs =>
        cases hq : exactDiv d (a * c - b * b) with
        | none => simp [schur, hq] at h
        | some q =>
          cases hqs : schurRow d a b cs bs with
          | none => simp [schur, hq, hqs] at h
          | some qs =>
            cases hnext : schur d a m bs with
            | none => simp [schur, hq, hqs, hnext] at h
            | some rest =>
              have hcast := exactDiv_sound hq
              push_cast at hcast
              simp [schur, hq, hqs, hnext] at h
              subst next
              refine ⟨by simp [(ih hnext v).1], ?_⟩
              cases v with
              | nil => simp [dot, evalMatrix]
              | cons x v =>
                simp only [dot, evalMatrix]
                calc
                  _ = ((d : ℝ) * q) * x ^ 2 + 2 * x * ((d : ℝ) * dot qs v) +
                      (d : ℝ) * evalMatrix rest v := by ring
                  _ = _ := by rw [hcast, schurRow_sound hqs v, (ih hnext v).2]; ring

private theorem dot_zero_of {v : List ℝ} (h : ∀ x ∈ v, x = 0) (bs : List ℤ) :
    dot bs v = 0 := by
  induction v generalizing bs with
  | nil => cases bs <;> rfl
  | cons x v ih =>
    cases bs with
    | nil => rfl
    | cons b bs =>
      rw [dot, h x (by simp), mul_zero, zero_add]
      exact ih (fun y hy => h y (by simp [hy])) bs

private theorem checkAux_sound {fuel : ℕ} {d : ℤ} {m : SharpMatrix} {v : List ℝ}
    (hd : 0 < d) (h : checkAux fuel d m = true) (hlen : v.length = m.length) :
    0 ≤ evalMatrix m v ∧ (∀ x ∈ v, x ≠ 0 → 0 < evalMatrix m v) := by
  induction fuel generalizing d m v with
  | zero =>
    cases m with
    | nil => simp at hlen; subst v; simp [evalMatrix]
    | cons row m => simp [checkAux] at h
  | succ fuel ih =>
    cases m with
    | nil => simp at hlen; subst v; simp [evalMatrix]
    | cons row m =>
      cases row with
      | nil => simp [checkAux] at h
      | cons a bs =>
        by_cases ha : 0 < a
        · cases hs : schur d a m bs with
          | none => simp [checkAux, ha, hs] at h
          | some next =>
            simp [checkAux, ha, hs] at h
            cases v with
            | nil => simp at hlen
            | cons x v =>
              simp only [List.length_cons, Nat.succ.injEq] at hlen
              obtain ⟨hshape, hschur⟩ := schur_sound hs v
              obtain ⟨hnon, hpos⟩ := ih ha h (hlen.trans hshape.symm)
              have ha' : 0 < (a : ℝ) := by exact_mod_cast ha
              have hd' : 0 < (d : ℝ) := by exact_mod_cast hd
              have hcomp : (a : ℝ) * evalMatrix ((a :: bs) :: m) (x :: v) =
                  ((a : ℝ) * x + dot bs v)^2 + (d : ℝ) * evalMatrix next v := by
                rw [hschur]
                simp only [evalMatrix]
                ring
              refine ⟨nonneg_of_mul_nonneg_right ?_ ha', ?_⟩
              · rw [hcomp]
                exact add_nonneg (sq_nonneg _) (mul_nonneg hd'.le hnon)
              · intro y hy hynz
                apply pos_of_mul_pos_right _ ha'.le
                rw [hcomp]
                by_cases hz : ∀ z ∈ v, z = 0
                · have hyx : y = x := by
                    rcases List.mem_cons.mp hy with hy | hy
                    · exact hy
                    · exact (hynz (hz y hy)).elim
                  have hx : x ≠ 0 := hyx ▸ hynz
                  rw [dot_zero_of hz bs, add_zero]
                  exact add_pos_of_pos_of_nonneg
                    (sq_pos_of_ne_zero (mul_ne_zero ha'.ne' hx)) (mul_nonneg hd'.le hnon)
                · push_neg at hz
                  obtain ⟨z, hzv, hzne⟩ := hz
                  exact add_pos_of_nonneg_of_pos (sq_nonneg _) (mul_pos hd' (hpos z hzv hzne))
        · simp [checkAux, ha] at h

theorem checkPositive_nonneg {m : SharpMatrix} {v : List ℝ}
    (h : checkPositive m = true) (hlen : v.length = m.length) :
    0 ≤ evalMatrix m v :=
  (checkAux_sound (by decide : (0 : ℤ) < 1) h hlen).1

theorem checkPositive_pos {m : SharpMatrix} {v : List ℝ} {x : ℝ}
    (h : checkPositive m = true) (hlen : v.length = m.length) (hx : x ∈ v) (hnz : x ≠ 0) :
    0 < evalMatrix m v :=
  (checkAux_sound (by decide : (0 : ℤ) < 1) h hlen).2 x hx hnz

end QuantumNetwork.Sharp
