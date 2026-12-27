import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
# Dowolne wagi pakowania cykli nieparzystych

Część algebraiczna 072 dla zakresu 3 < W / b < 4.
Dane odległości są w skali średnicy 1, a D oznacza średnicę przed skalowaniem.
Nierówności geometryczne wchodzą jako jawne hipotezy.
-/

namespace OddCycleWeights

open scoped BigOperators

noncomputable def excessLine (z s D : ℝ) : ℝ :=
  ((z + 1) * s ^ 2 + 1 / (4 * z)) / D

noncomputable def mix (q eT eC : ℝ) : ℝ :=
  (1 - q) * eT + q * eC

theorem line_identity {z s D : ℝ} (hz : z ≠ 0) (hD : D = 1 - s ^ 2)
    (hD₀ : D ≠ 0) (hs : s ≠ 1) : D * (excessLine z s D - s / (1 - s)) = (z * s - 1 / 2) ^ 2 / z := by
  unfold excessLine
  field_simp [hz, hD₀, sub_ne_zero.mpr (Ne.symm hs)]
  rw [hD]
  ring

/-- Rozwinięcie testu masy przed i po wydzieleniu trzech zapasów. -/
theorem mass_expansion (l X Y S R gT gC z q : ℝ) :
    let K := 1 + (l - 1) * q
    (1 - q) ^ 2 * X + q ^ 2 * S + q * (1 - q) * R +
        (z - K) * ((1 - q) * (X + 1 + gT) + q * (Y + 1 + gC)) + (z - K) ^ 2 =
      z * (z + 1 + mix q (X - 2) (Y - 2 * l)) +
        q ^ 2 * (S - l * Y + l * (l - 1)) + q * (1 - q) * (R - l * X - Y + l - 1) +
        (z - K) * ((1 - q) * gT + q * gC) := by
  dsimp [mix]
  ring

theorem test_rhs {z s D : ℝ} (hz : z ≠ 0) (hD₀ : D ≠ 0) (hD : D = 1 - s ^ 2) :
    (z + 1 / 2) ^ 2 / D = z * (z + 1 + excessLine z s D) := by
  unfold excessLine
  field_simp [hz, hD₀]
  rw [hD]
  ring

/-- Po wydzieleniu zapasów test przyjmuje postać z artykułu. -/
theorem mass_bound {l X Y S R gT gC z s D q : ℝ}
    (hz : 0 < z) (hD₀ : 0 < D) (hD : D = 1 - s ^ 2)
    (hq₀ : 0 ≤ q) (hq₁ : q ≤ 1) (hK : 1 + (l - 1) * q ≤ z)
    (hPhi : 0 ≤ S - l * Y + l * (l - 1)) (hF : 0 ≤ R - l * X - Y + l - 1)
    (hgT : 0 ≤ gT) (hgC : 0 ≤ gC)
    (hMass :
      let K := 1 + (l - 1) * q
      (1 - q) ^ 2 * X + q ^ 2 * S + q * (1 - q) * R +
        (z - K) * ((1 - q) * (X + 1 + gT) + q * (Y + 1 + gC)) + (z - K) ^ 2
        ≤ (z + 1 / 2) ^ 2 / D) :
    mix q (X - 2) (Y - 2 * l) ≤ excessLine z s D := by
  dsimp only at hMass
  rw [mass_expansion, test_rhs hz.ne' hD₀.ne' hD] at hMass
  have hChords := mul_nonneg (sq_nonneg q) hPhi
  have hCross := mul_nonneg (mul_nonneg hq₀ (sub_nonneg.mpr hq₁)) hF
  have hRows := mul_nonneg (sub_nonneg.mpr hK)
    (add_nonneg (mul_nonneg (sub_nonneg.mpr hq₁) hgT) (mul_nonneg hq₀ hgC))
  apply (mul_le_mul_iff_right₀ hz).1
  nlinarith only [hMass, hChords, hCross, hRows]

/-- Dwa końce przedziału testów wystarczą, także do sztywności. -/
theorem midpoint_bound {r eT eC M : ℝ} (hT : eT ≤ M) (hEnd : mix (2 * r) eT eC ≤ M) :
    mix r eT eC ≤ M ∧ (mix r eT eC = M → eT = M) := by
  have hMid : 2 * mix r eT eC = eT + mix (2 * r) eT eC := by
    unfold mix
    ring
  exact ⟨by linarith only [hMid, hT, hEnd],
    fun hEq => by linarith only [hMid, hT, hEnd, hEq]⟩

/-- Eliminacja kombinacji wypukłej stosuje jedną prostą ograniczającą
nadwyżkę każdego cyklu w zależności od nadmiaru jego długości nad 3. -/
theorem supporting_line {eT eC M cap cost : ℝ} (hcap : 0 < cap)
    (hcost : 0 ≤ cost)
    (hShort : cost = 0 → eC ≤ eT)
    (hLong : 0 < cost → mix (cap / cost) eT eC ≤ M) :
    eC ≤ eT + (cost / cap) * (M - eT) := by
  rcases hcost.eq_or_lt with hzero | hpos
  · simpa [← hzero] using hShort hzero.symm
  · have h := mul_le_mul_of_nonneg_left (hLong hpos) hpos.le
    have hc : cost * (cap / cost) = cap := by
      field_simp [hpos.ne']
    have hmix : cost * mix (cap / cost) eT eC = cost * eT + cap * (eC - eT) := by
      unfold mix
      calc
        _ = cost * eT + (cost * (cap / cost)) * (eC - eT) := by ring
        _ = _ := by rw [hc]
    rw [hmix] at h
    have hscaled : eC * cap ≤ (eT + cost / cap * (M - eT)) * cap := by
      rw [add_mul, mul_right_comm (cost / cap), div_mul_cancel₀ _ hcap.ne']
      nlinarith only [h]
    exact (mul_le_mul_iff_left₀ hcap).1 hscaled

/-- Dyskretna eliminacja kombinacji dla dowolnej skończonej rodziny cykli.
`cost` to nadmiar długości nad 3, a `cap` to z - 1. -/
theorem weighted_average {ι : Type*} (cycles : Finset ι) (a cost e : ι → ℝ)
    {cap eT M : ℝ} (hcap : 0 < cap) (hT : eT ≤ M)
    (ha : ∀ i ∈ cycles, 0 ≤ a i) (hNorm : ∑ i ∈ cycles, a i = 1)
    (hBudget : ∑ i ∈ cycles, a i * cost i ≤ cap)
    (hLine : ∀ i ∈ cycles, e i ≤ eT + cost i * ((M - eT) / cap)) :
    ∑ i ∈ cycles, a i * e i ≤ M := by
  have h := Finset.sum_le_sum (fun i hi => mul_le_mul_of_nonneg_left (hLine i hi) (ha i hi))
  simp_rw [mul_add, ← mul_assoc, Finset.sum_add_distrib, ← Finset.sum_mul, hNorm, one_mul] at h
  have hBudget' := mul_le_mul_of_nonneg_right hBudget (div_nonneg (sub_nonneg.mpr hT) hcap.le)
  rw [mul_comm cap, div_mul_cancel₀ _ hcap.ne'] at hBudget'
  linarith only [h, hBudget']

theorem cap_identity {W b z s D : ℝ} (hb : 0 < b) (hz : 0 < z) (hD₀ : 0 < D)
    (hW : W = b * (z + 2)) (hD : D = 1 - s ^ 2) :
    b * D * (z + 1 + excessLine z s D) = W - b + b ^ 2 / (4 * (W - 2 * b)) := by
  have hWB : W - 2 * b = b * z := by rw [hW]; ring
  rw [hWB, hW]
  unfold excessLine
  field_simp [hb.ne', hz.ne', hD₀.ne']
  rw [hD]
  ring

/-- Granica ważona po ograniczeniu odległości na niewykorzystanej pojemności. -/
theorem total_bound {ι : Type*} (cycles : Finset ι) (a cost e : ι → ℝ)
    {W b z s D eT total : ℝ} (hb : 0 < b) (hz : 1 < z) (hD₀ : 0 < D)
    (hW : W = b * (z + 2)) (hD : D = 1 - s ^ 2)
    (hT : eT ≤ excessLine z s D) (ha : ∀ i ∈ cycles, 0 ≤ a i)
    (hNorm : ∑ i ∈ cycles, a i = 1)
    (hBudget : ∑ i ∈ cycles, a i * cost i ≤ z - 1)
    (hLine : ∀ i ∈ cycles, e i ≤ eT + cost i * ((excessLine z s D - eT) / (z - 1)))
    (hEdges : total ≤ b * D * (z + 1 + ∑ i ∈ cycles, a i * e i)) :
    total ≤ W - b + b ^ 2 / (4 * (W - 2 * b)) := by
  have hMean := weighted_average cycles a cost e (sub_pos.mpr hz) hT ha hNorm hBudget hLine
  rw [← cap_identity hb (by linarith only [hz]) hD₀ hW hD]
  exact hEdges.trans (mul_le_mul_of_nonneg_left
    (add_le_add_left hMean _) (mul_nonneg hb.le hD₀.le))


/-- Z testu mieszanki otrzymujemy nierówność dla przeskalowanego defektu. -/
theorem mixture_deficit {r eT eC z s D : ℝ} (hz : 0 < z) (hD₀ : 0 < D)
    (hD : D = 1 - s ^ 2) (hs : s < 1)
    (hMix : excessLine z s D ≤ mix r eT eC) :
    (1 - r) * (D * (s / (1 - s) - eT)) + (z * s - 1 / 2) ^ 2 / z
      ≤ r * (D * (eC - s / (1 - s))) := by
  have h := mul_le_mul_of_nonneg_left hMix hD₀.le
  have hid := line_identity hz.ne' hD hD₀.ne' hs.ne
  unfold mix at h
  nlinarith only [h, hid]

/-- Dwie granice z §3, ze wzmocnionym testem dla pięciokąta. -/
theorem epsilon_bounds {l z r d Q t c : ℝ} (hz₁ : 1 < z) (hz₂ : z < 2)
    (hl : l = 2 ∨ 3 ≤ l) (hr : 0 ≤ r) (hr₂ : r ≤ 1 / 2)
    (hrl : r * (l - 1) = (z - 1) / 2) (hd : 0 ≤ d) (hQ : 0 ≤ Q)
    (hmain : (1 - r) * d + Q ≤ r * c)
    (hcycle : c ≤ (l - 1) * t ^ 2) (hfive : l = 2 → c ≤ t ^ 2 / 2) :
    d ≤ t ^ 2 ∧ (5 - z) * d ≤ 2 * (z - 1) * t ^ 2 - 4 * Q := by
  have hCycle := mul_le_mul_of_nonneg_left hcycle hr
  rw [← mul_assoc, hrl] at hCycle
  have hHalfD := mul_le_mul_of_nonneg_right (show (1 / 2 : ℝ) ≤ 1 - r by linarith only [hr₂]) hd
  have hHalfT := mul_le_mul_of_nonneg_right
    (show (z - 1) / 2 ≤ 1 / 2 by linarith only [hz₂]) (sq_nonneg t)
  constructor
  · linarith only [hmain, hCycle, hHalfD, hHalfT, hQ]
  · rcases hl with hTwo | hLarge
    · have hR : r = (z - 1) / 2 := by rw [hTwo] at hrl; linarith only [hrl]
      have hFive := mul_le_mul_of_nonneg_left (hfive hTwo) hr
      rw [hR] at hFive hmain
      have hBase : (3 - z) * d + 2 * Q ≤ (z - 1) * t ^ 2 / 2 := by
        nlinarith only [hFive, hmain]
      have hScaled := mul_le_mul_of_nonneg_left hBase
        (show 0 ≤ 5 - z by linarith only [hz₂])
      have hQ' := mul_le_mul_of_nonneg_right
        (show 4 * (3 - z) ≤ 2 * (5 - z) by linarith only [hz₁]) hQ
      have hT := mul_le_mul_of_nonneg_right
        (show (5 - z) / 2 ≤ 2 * (3 - z) by linarith only [hz₂])
        (mul_nonneg (sub_nonneg.mpr hz₁.le) (sq_nonneg t))
      apply (mul_le_mul_iff_right₀ (show 0 < 3 - z by linarith only [hz₂])).1
      nlinarith only [hScaled, hQ', hT]
    · have hR := mul_le_mul_of_nonneg_left
        (show (2 : ℝ) ≤ l - 1 by linarith only [hLarge]) hr
      rw [hrl] at hR
      have hScaled := mul_le_mul_of_nonneg_right
        (show 5 - z ≤ 4 * (1 - r) by linarith only [hR]) hd
      nlinarith only [hScaled, hmain, hCycle]

theorem total_defect_bound {s D eT : ℝ} (hD₀ : 0 < D) (hD : D = 1 - s ^ 2)
    (hs₁ : 1 / 4 < s) (hs₂ : s < 1 / 2)
    (hEps : D * (s / (1 - s) - eT) ≤ (2 * s - 1 / 2) ^ 2) :
    1 - eT < 2 / 3 := by
  have hDen : 1 - s ≠ 0 := by linarith only [hs₂]
  have hid : D * (s / (1 - s) - 1 / 3) - (2 * s - 1 / 2) ^ 2 =
      (4 * s - 1) * (7 - 8 * s) / 12 := by
    rw [hD]
    field_simp [hDen]
    ring
  have hpos := div_pos (mul_pos (show 0 < 4 * s - 1 by linarith only [hs₁])
    (show 0 < 7 - 8 * s by linarith only [hs₂])) (by norm_num : (0 : ℝ) < 12)
  rw [← hid] at hpos
  have ht : D * (1 / 3) < D * eT := by linarith only [hpos, hEps]
  have he := (mul_lt_mul_iff_right₀ hD₀).1 ht
  linarith only [he]

private theorem reciprocal_line {z A C : ℝ} (hz : 0 < z) (hDisc : C ^ 2 ≤ 4 * A) :
    C ≤ A * z + 1 / z := by
  have hh := add_nonneg (sq_nonneg (2 - C * z))
    (mul_nonneg (sub_nonneg.mpr hDisc) (sq_nonneg z))
  have hid : (2 - C * z) ^ 2 + (4 * A - C ^ 2) * z ^ 2 =
      (4 * z) * (A * z + 1 / z - C) := by
    field_simp [hz.ne']
    ring
  rw [hid] at hh
  by_contra! h
  have hneg := mul_neg_of_pos_of_neg (show 0 < 4 * z by linarith only [hz])
    (show A * z + 1 / z - C < 0 by linarith only [h])
  linarith only [hh, hneg]

noncomputable def varianceDefect (t : ℝ) : ℝ := t * (1 - t)

noncomputable def epsCap (t : ℝ) : ℝ :=
  4 * varianceDefect t ^ 2 / (6 + 17 * varianceDefect t)

theorem eps_cap_bound {s t z d : ℝ} (ht : t = 2 * s - 1 / 2)
    (ht₀ : 0 ≤ t) (ht₁ : t ≤ 1 / 2) (hz₁ : 1 < z) (hz₂ : z < 2)
    (hEps : (5 - z) * d ≤ 2 * (z - 1) * t ^ 2 - 4 * (z * s - 1 / 2) ^ 2 / z) :
    d ≤ epsCap t := by
  let v := varianceDefect t
  let B := 6 + 17 * v
  let E := epsCap t
  have hz : 0 < z := by linarith only [hz₁]
  have hv : 0 ≤ v := mul_nonneg ht₀ (by linarith only [ht₁])
  have hv₁ : v ≤ 1 / 4 := by
    dsimp [v, varianceDefect]
    nlinarith only [sq_nonneg (t - 1 / 2)]
  have hB : 0 < B := by dsimp [B]; linarith only [hv]
  have hE : E = 4 * v ^ 2 / B := rfl
  have hDisc : 4 * (1 / 4 + v - E) - (1 + 2 * v - 5 * E) ^ 2 =
      E * v * (18 - 49 * v) / B := by
    rw [hE]
    dsimp [B]
    field_simp
    ring
  have hPos : 0 ≤ E * v * (18 - 49 * v) / B := by
    rw [hE]
    exact div_nonneg
      (mul_nonneg (mul_nonneg (div_nonneg (by positivity) hB.le) hv)
        (by linarith only [hv₁])) hB.le
  have hLine := reciprocal_line hz (show (1 + 2 * v - 5 * E) ^ 2 ≤ 4 * (1 / 4 + v - E)
    by linarith only [hDisc, hPos])
  have hid : 2 * (z - 1) * t ^ 2 - 4 * (z * s - 1 / 2) ^ 2 / z - (5 - z) * E =
      (1 + 2 * v - 5 * E) - ((1 / 4 + v - E) * z + 1 / z) := by
    dsimp [v, varianceDefect]
    rw [ht]
    field_simp [hz.ne']
    ring
  apply (mul_le_mul_iff_right₀ (show 0 < 5 - z by linarith only [hz₂])).1
  linarith only [hEps, hLine, hid]


noncomputable def sideMargin (t : ℝ) : ℝ := (5 + 32 * t + 12 * t ^ 2) / 80

private noncomputable def defectPolynomial (t : ℝ) : ℝ :=
  let v := varianceDefect t
  let B := 6 + 17 * v
  let N := (5 + 32 * t + 12 * t ^ 2) * B - 320 * v ^ 2
  (1 + 2 * t) * N ^ 2 - 51200 * v ^ 2 * B

/-- Współczynniki po podstawieniu z §3, zapisane w postaci jednorodnej
w zmiennych 2t oraz 1 - 2t. -/
private noncomputable def positiveExpansion (t : ℝ) : ℝ :=
  460800 * (1 - 2 * t) ^ 15 +
  11627520 * (2 * t) * (1 - 2 * t) ^ 14 +
  90776192 * (2 * t) ^ 2 * (1 - 2 * t) ^ 13 +
  335341184 * (2 * t) ^ 3 * (1 - 2 * t) ^ 12 +
  635074720 * (2 * t) ^ 4 * (1 - 2 * t) ^ 11 +
  521268224 * (2 * t) ^ 5 * (1 - 2 * t) ^ 10 +
  128941920 * (2 * t) ^ 6 * (1 - 2 * t) ^ 9 +
  1371307840 * (2 * t) ^ 7 * (1 - 2 * t) ^ 8 +
  6064047328 * (2 * t) ^ 8 * (1 - 2 * t) ^ 7 +
  12127128704 * (2 * t) ^ 9 * (1 - 2 * t) ^ 6 +
  14575178528 * (2 * t) ^ 10 * (1 - 2 * t) ^ 5 +
  11475017920 * (2 * t) ^ 11 * (1 - 2 * t) ^ 4 +
  6012002688 * (2 * t) ^ 12 * (1 - 2 * t) ^ 3 +
  2031382784 * (2 * t) ^ 13 * (1 - 2 * t) ^ 2 +
  402100224 * (2 * t) ^ 14 * (1 - 2 * t) +
  35508224 * (2 * t) ^ 15

private theorem defectPolynomial_pos {t : ℝ} (ht₀ : 0 ≤ t) (ht₁ : t < 1 / 2) :
    0 < defectPolynomial t := by
  have ht₂ : 0 < 1 - 2 * t := by linarith only [ht₁]
  have hid : 512 * defectPolynomial t = positiveExpansion t := by
    unfold defectPolynomial positiveExpansion varianceDefect
    ring
  have hp : 0 < positiveExpansion t := by
    unfold positiveExpansion
    positivity
  linarith only [hid, hp]

/-- Ścisła nierówność od której zależy granica pojedynczego boku. -/
theorem side_margin_bound {t : ℝ} (ht₀ : 0 ≤ t) (ht₁ : t < 1 / 2) :
    epsCap t < sideMargin t ∧
      epsCap t < (1 / 2 + t) * (sideMargin t - epsCap t) ^ 2 := by
  let v := varianceDefect t
  let B := 6 + 17 * v
  let E := epsCap t
  let A := sideMargin t
  have hv : 0 ≤ v := mul_nonneg ht₀ (by linarith only [ht₁])
  have hv₁ : v ≤ 1 / 4 := by
    dsimp [v, varianceDefect]
    nlinarith only [sq_nonneg (t - 1 / 2)]
  have hB : 0 < B := by dsimp [B]; linarith only [hv]
  have hE : E = 4 * v ^ 2 / B := rfl
  have hSmallE : E ≤ 1 / 24 := by
    rw [hE]
    apply (div_le_iff₀ hB).2
    have hSq := mul_nonneg (sub_nonneg.mpr hv₁)
      (show 0 ≤ 1 / 4 + v by linarith only [hv])
    dsimp [B]
    nlinarith only [hSq, hv]
  have hA : 1 / 16 ≤ A := by dsimp [A, sideMargin]; nlinarith only [ht₀, sq_nonneg t]
  constructor
  · linarith only [hA, hSmallE]
  · have hid : defectPolynomial t = (12800 * B ^ 2) * ((1 / 2 + t) * (A - E) ^ 2 - E) := by
      change (1 + 2 * t) * ((5 + 32 * t + 12 * t ^ 2) * B - 320 * v ^ 2) ^ 2 -
        51200 * v ^ 2 * B = _
      rw [hE]
      dsimp [A, sideMargin]
      field_simp [hB.ne']
      ring
    have hp := defectPolynomial_pos ht₀ ht₁
    rw [hid] at hp
    by_contra! h
    have hn := mul_nonpos_of_nonneg_of_nonpos
      (show 0 ≤ 12800 * B ^ 2 by positivity)
      (show (1 / 2 + t) * (A - E) ^ 2 - E ≤ 0 by linarith only [h])
    linarith only [hp, hn]

theorem triangle_row_center {a s D : ℝ} (hD₀ : 0 < D) (hD : D = 1 - s ^ 2)
    (hs : 0 < s) (hs₁ : s < 1) (ha : a = 1 / (2 * s)) :
    (a + 1 / 2) / D = a + (1 + s / (1 - s)) / 2 := by
  have hsDen : 1 - s ≠ 0 := by linarith only [hs₁]
  rw [ha]
  field_simp [hD₀.ne', hs.ne', hsDen]
  rw [hD]
  ring

/-- Zapas testu trójkąta z dodatkowymi masami po a - 1. -/
theorem triangle_base_slack {a s D X gT : ℝ} (hD₀ : 0 < D) (hD : D = 1 - s ^ 2)
    (hs : 0 < s) (hs₁ : s < 1) (ha : a = 1 / (2 * s)) :
    (a + 1 / 2) ^ 2 / D - (X + (a - 1) * (X + 1 + gT) + (a - 1) ^ 2) =
      a * (s / (1 - s) - (X - 2)) - (a - 1) * gT := by
  have ha₀ : a ≠ 0 := by rw [ha]; positivity
  have haz : a * s = 1 / 2 := by rw [ha]; field_simp [hs.ne']
  have h := line_identity ha₀ hD hD₀.ne' hs₁.ne
  rw [haz, sub_self] at h
  norm_num at h
  have hEq : excessLine a s D = s / (1 - s) := by
    rcases h with hzero | hzero
    · exact (hD₀.ne' hzero).elim
    · exact sub_eq_zero.mp hzero
  rw [test_rhs ha₀ hD₀.ne' hD, hEq]
  ring

/-- Masy z §3 pozwalają na perturbację o dowolne δ ≥ 0 w ustalonej pozycji.
Wybór δ = 2(A-E) daje ścisłą granicę bez przejścia granicznego. -/
theorem side_defect_bound {s t D eT a eta row : ℝ} (hD₀ : 0 < D) (hD : D = 1 - s ^ 2)
    (hs₁ : 1 / 4 < s) (hs₂ : s < 1 / 2) (ht : t = 2 * s - 1 / 2)
    (ha : a = 1 / (2 * s)) (hRow : a + eT + eta ≤ row)
    (hEps : D * (s / (1 - s) - eT) ≤ epsCap t)
    (hPerturb : ∀ δ : ℝ, 0 ≤ δ →
      δ * (row - (a + 1 / 2) / D) ≤ a * (s / (1 - s) - eT) + δ ^ 2 / (4 * D)) :
    eta < 2 / 5 := by
  have hs : 0 < s := by linarith only [hs₁]
  have hs' : s < 1 := by linarith only [hs₂]
  have ht₀ : 0 ≤ t := by linarith only [ht, hs₁]
  have ht₁ : t < 1 / 2 := by linarith only [ht, hs₂]
  let E := epsCap t
  let A := sideMargin t
  let H := s / (1 - s)
  have ⟨hEA, hSq⟩ := side_margin_bound ht₀ ht₁
  have hGap : 0 < A - E := sub_pos.mpr hEA
  have hA : A = D * (2 / 5 - (1 - H) / 2) := by
    have hsDen : 1 - s ≠ 0 := by linarith only [hs']
    dsimp [A, sideMargin, H]
    rw [ht, hD]
    field_simp [hsDen]
    ring
  have ha₀ : 0 < a := by rw [ha]; positivity
  have haInv : a * (1 / 2 + t) = 1 := by
    rw [ht, ha]
    field_simp [hs.ne']
    ring
  have hHigh := mul_lt_mul_of_pos_left hSq ha₀
  rw [← mul_assoc, haInv, one_mul] at hHigh
  by_contra! hEta
  have hRow' : A - E ≤ D * (row - (a + 1 / 2) / D) := by
    rw [triangle_row_center hD₀ hD hs hs' ha]
    have hScaled := mul_le_mul_of_nonneg_left hRow hD₀.le
    have hEta' := mul_le_mul_of_nonneg_left hEta hD₀.le
    have hAlgebra : A - D * (H - eT) =
        D * (a + eT + 2 / 5 - (a + (1 + H) / 2)) := by rw [hA]; ring
    change D * (H - eT) ≤ E at hEps
    change A - E ≤ D * (row - (a + (1 + H) / 2))
    nlinarith only [hEps, hAlgebra, hEta', hScaled]
  let δ := 2 * (A - E)
  have hδ : 0 ≤ δ := by dsimp [δ]; linarith only [hGap]
  have hPert := mul_le_mul_of_nonneg_left (hPerturb δ hδ) hD₀.le
  have hRowScaled := mul_le_mul_of_nonneg_left hRow' hδ
  have hEps' := mul_le_mul_of_nonneg_left hEps ha₀.le
  have hQuad : D * (δ ^ 2 / (4 * D)) = δ ^ 2 / 4 := by
    field_simp [hD₀.ne']
  rw [mul_add, hQuad] at hPert
  dsimp only [δ] at hPert hRowScaled
  change a * (D * (H - eT)) ≤ a * E at hEps'
  change D * (2 * (A - E) * (row - (a + 1 / 2) / D)) ≤
    D * (a * (H - eT)) + (2 * (A - E)) ^ 2 / 4 at hPert
  nlinarith only [hHigh, hPert, hRowScaled, hEps']


/-- Przepisanie testu masy po dodaniu masy δ w jednej pozycji trójkąta. -/
theorem triangle_perturbation {a s D X gT row δ : ℝ} (hD₀ : 0 < D) (hD : D = 1 - s ^ 2)
    (hs : 0 < s) (hs₁ : s ≤ 1 / 2) (ha : a = 1 / (2 * s)) (hgT : 0 ≤ gT)
    (hTest : X + (a - 1) * (X + 1 + gT) + (a - 1) ^ 2 + δ * row
      ≤ (a + 1 / 2 + δ / 2) ^ 2 / D) :
    δ * (row - (a + 1 / 2) / D) ≤ a * (s / (1 - s) - (X - 2)) + δ ^ 2 / (4 * D) := by
  have ha₁ : 1 ≤ a := by
    rw [ha, le_div_iff₀ (by positivity)]
    linarith only [hs₁]
  have hSlack := triangle_base_slack (X := X) (gT := gT) hD₀ hD hs
    (by linarith only [hs₁]) ha
  have hNonneg := mul_nonneg (sub_nonneg.mpr ha₁) hgT
  have hExpand : (a + 1 / 2 + δ / 2) ^ 2 / D = (a + 1 / 2) ^ 2 / D +
      δ * ((a + 1 / 2) / D) + δ ^ 2 / (4 * D) := by
    field_simp [hD₀.ne']
    ring
  rw [hExpand] at hTest
  linarith only [hTest, hSlack, hNonneg]

/-- Dane porównania cykli. Pole `cross` odpowiada lematowi geometrycznemu
z §4 README. Pola `mass` i `perturb` pochodzą z testu masy. -/
structure PairInput (l z s D : ℝ) where
  X : ℝ
  Y : ℝ
  chords : ℝ
  crossSum : ℝ
  gT : ℝ
  gC : ℝ
  eta : Fin 3 → ℝ
  row : Fin 3 → ℝ
  xBound : X - 2 ≤ 1
  yBound : Y - 2 * l ≤ 1
  triangleBound : s ≤ 1 / 2 → X - 2 ≤ s / (1 - s)
  smallCycleBound : s ≤ 1 / 4 → Y - 2 * l ≤ s / (1 - s)
  longCycleBound : 1 / 4 < s → s < 1 / 2 →
    D * (Y - 2 * l - s / (1 - s)) ≤ (l - 1) * (2 * s - 1 / 2) ^ 2
  fiveCycleBound : l = 2 → 1 / 4 < s → s < 1 / 2 →
    D * (Y - 2 * l - s / (1 - s)) ≤ (2 * s - 1 / 2) ^ 2 / 2
  chordSlack : 0 ≤ chords - l * Y + l * (l - 1)
  rowSlackT : 0 ≤ gT
  rowSlackC : 0 ≤ gC
  mass : ∀ q : ℝ, 0 ≤ q → q ≤ 1 → 1 + (l - 1) * q ≤ z →
    let K := 1 + (l - 1) * q
    (1 - q) ^ 2 * X + q ^ 2 * chords + q * (1 - q) * crossSum +
      (z - K) * ((1 - q) * (X + 1 + gT) + q * (Y + 1 + gC)) + (z - K) ^ 2
      ≤ (z + 1 / 2) ^ 2 / D
  rowBound : ∀ i, 1 / (2 * s) + (X - 2) + eta i ≤ row i
  perturb : ∀ i δ, 0 ≤ δ →
    let a := 1 / (2 * s)
    X + (a - 1) * (X + 1 + gT) + (a - 1) ^ 2 + δ * row i ≤ (a + 1 / 2 + δ / 2) ^ 2 / D
  cross : 0 ≤ 1 - (Y - 2 * l) → 1 - (Y - 2 * l) ≤ 1 - (X - 2) →
    1 - (X - 2) ≤ 2 / 3 → (∀ i, eta i ≤ 2 / 5) →
    0 ≤ crossSum - l * X - Y + l - 1

private theorem large_s_line {z s D : ℝ} (hz : 1 < z) (hs : 1 / 2 ≤ s)
    (hD₀ : 0 < D) (hD : D = 1 - s ^ 2) : 1 < excessLine z s D := by
  have hz₀ : 0 < z := by linarith only [hz]
  have hSquare := mul_nonneg (sub_nonneg.mpr hs) (show 0 ≤ s + 1 / 2 by linarith only [hs])
  have hδ := mul_nonneg (show 0 ≤ z + 2 by linarith only [hz])
    (show 0 ≤ s ^ 2 - 1 / 4 by nlinarith only [hSquare])
  have hStrict := div_pos (sq_pos_of_pos (sub_pos.mpr hz)) (show 0 < 4 * z by positivity)
  have hid : (z + 1) * s ^ 2 + 1 / (4 * z) - D =
      (z + 2) * (s ^ 2 - 1 / 4) + (z - 1) ^ 2 / (4 * z) := by
    rw [hD]
    field_simp [hz₀.ne']
    ring
  rw [excessLine, lt_div_iff₀ hD₀, one_mul]
  linarith only [hid, hδ, hStrict]

/-- Wspólny test dla trójkąta i dłuższego cyklu, z implikacją dla równości. -/
theorem PairInput.pair_bound {l z s D : ℝ} (data : PairInput l z s D)
    (hl : l = 2 ∨ 3 ≤ l) (hz₁ : 1 < z) (hz₂ : z < 2) (hs : s < 1)
    (hD₀ : 0 < D) (hD : D = 1 - s ^ 2) :
    let r := (z - 1) / (2 * (l - 1))
    mix r (data.X - 2) (data.Y - 2 * l) ≤ excessLine z s D ∧
      (mix r (data.X - 2) (data.Y - 2 * l) = excessLine z s D →
        data.X - 2 = excessLine z s D) := by
  let r := (z - 1) / (2 * (l - 1))
  let M := excessLine z s D
  let H := s / (1 - s)
  let eT := data.X - 2
  let eC := data.Y - 2 * l
  change mix r eT eC ≤ M ∧ (mix r eT eC = M → eT = M)
  have hz : 0 < z := by linarith only [hz₁]
  have hl₂ : 2 ≤ l := hl.elim (fun h => h.ge) (fun h => by linarith only [h])
  have hDen : 0 < 2 * (l - 1) := by linarith only [hl₂]
  have hr : 0 < r := div_pos (sub_pos.mpr hz₁) hDen
  have hr₂ : r < 1 / 2 := by
    dsimp [r]
    rw [div_lt_iff₀ hDen]
    linarith only [hz₂, hl₂]
  have hrl : r * (l - 1) = (z - 1) / 2 := by
    dsimp [r]
    field_simp [show l - 1 ≠ 0 by linarith only [hl₂]]
  have hK : 1 + (l - 1) * (2 * r) = z := by nlinarith only [hrl]
  have hZero : (1 : ℝ) + (l - 1) * 0 ≤ z := by simpa using hz₁.le
  have hMass₀ := data.mass 0 (by norm_num) (by norm_num) hZero
  have hT : eT ≤ M := by
    have h := mass_bound (q := 0) (X := data.X) (R := l * data.X + data.Y - l + 1) hz hD₀ hD
      (by norm_num) (by norm_num) hZero data.chordSlack (by ring_nf; norm_num)
      data.rowSlackT data.rowSlackC (by simpa using hMass₀)
    simpa [mix, eT, M] using h
  by_cases hOrd : eC ≤ eT
  · have h := mul_nonpos_of_nonneg_of_nonpos hr.le (sub_nonpos.mpr hOrd)
    have hMix : mix r eT eC ≤ eT := by unfold mix; nlinarith only [h]
    exact ⟨hMix.trans hT, fun he => by linarith only [hMix, hT, he]⟩
  have hOrd' : eT < eC := lt_of_not_ge hOrd
  by_cases hStrict : mix r eT eC < M
  · exact ⟨hStrict.le, fun he => (hStrict.ne he).elim⟩
  have hMix : M ≤ mix r eT eC := le_of_not_gt hStrict
  have hs₁ : 1 / 4 < s := by
    by_contra! hSmall
    have hCH : eC ≤ H := data.smallCycleBound hSmall
    have hMH : H ≤ M := by
      have h := line_identity hz.ne' hD hD₀.ne' hs.ne
      have hNonneg := div_nonneg (sq_nonneg (z * s - 1 / 2)) hz.le
      have hMul : D * H ≤ D * M := by
        change D * (s / (1 - s)) ≤ D * excessLine z s D
        linarith only [h, hNonneg]
      exact (mul_le_mul_iff_right₀ hD₀).1 hMul
    have hPos := mul_pos (show 0 < 1 - r by linarith only [hr₂]) (sub_pos.mpr hOrd')
    unfold mix at hMix
    nlinarith only [hCH, hMH, hPos, hMix]
  have hs₂ : s < 1 / 2 := by
    by_contra! hBig
    have hM : 1 < M := large_s_line hz₁ hBig hD₀ hD
    have hTx := mul_le_mul_of_nonneg_left data.xBound (show 0 ≤ 1 - r by linarith only [hr₂])
    have hCy := mul_le_mul_of_nonneg_left data.yBound hr.le
    change (1 - r) * eT ≤ (1 - r) * 1 at hTx
    change r * eC ≤ r * 1 at hCy
    unfold mix at hMix
    linarith only [hM, hTx, hCy, hMix]
  have hKN := mixture_deficit hz hD₀ hD hs hMix
  have hDε := mul_nonneg hD₀.le (sub_nonneg.mpr (data.triangleBound hs₂.le))
  have hQ := div_nonneg (sq_nonneg (z * s - 1 / 2)) hz.le
  have ⟨hEps, hEps'⟩ := epsilon_bounds hz₁ hz₂ hl hr.le hr₂.le hrl hDε hQ hKN
    (data.longCycleBound hs₁ hs₂) (fun h => data.fiveCycleBound h hs₁ hs₂)
  rw [← mul_div_assoc] at hEps'
  have hEt : D * (H - eT) ≤ epsCap (2 * s - 1 / 2) :=
    eps_cap_bound rfl (by linarith only [hs₁]) (by linarith only [hs₂]) hz₁ hz₂ hEps'
  have hx : 1 - eT < 2 / 3 := total_defect_bound hD₀ hD hs₁ hs₂ hEps
  have hEta : ∀ i, data.eta i ≤ 2 / 5 := by
    intro i
    exact (side_defect_bound hD₀ hD hs₁ hs₂ rfl rfl (data.rowBound i) hEt
      (fun δ hδ => triangle_perturbation hD₀ hD (by linarith only [hs₁]) hs₂.le rfl
        data.rowSlackT (data.perturb i δ hδ))).le
  have hF := data.cross (sub_nonneg.mpr data.yBound) (by linarith only [hOrd']) hx.le hEta
  have hq : 2 * r ≤ 1 := by linarith only [hr₂]
  have hq₀ : 0 ≤ 2 * r := by positivity
  have hEnd : mix (2 * r) eT eC ≤ M :=
    mass_bound hz hD₀ hD hq₀ hq hK.le data.chordSlack hF data.rowSlackT data.rowSlackC
      (data.mass (2 * r) hq₀ hq hK.le)
  exact midpoint_bound hT hEnd


/-- Od nierówności par przechodzimy do średniej. Równość średniej wymusza
nasycenie granicy przez wybrany trójkąt. -/
theorem weighted_pair_bound {ι : Type*} (cycles : Finset ι) (a cost e : ι → ℝ)
    {cap eT M : ℝ} (hcap : 0 < cap) (hT : eT ≤ M)
    (ha : ∀ i ∈ cycles, 0 ≤ a i) (hNorm : ∑ i ∈ cycles, a i = 1)
    (hBudget : ∑ i ∈ cycles, a i * cost i ≤ cap)
    (hCost : ∀ i ∈ cycles, 0 ≤ cost i)
    (hShort : ∀ i ∈ cycles, cost i = 0 → e i ≤ eT)
    (hLong : ∀ i ∈ cycles, 0 < cost i →
      mix (cap / cost i) eT (e i) ≤ M ∧ (mix (cap / cost i) eT (e i) = M → eT = M)) :
    ∑ i ∈ cycles, a i * e i ≤ M ∧ (∑ i ∈ cycles, a i * e i = M → eT = M) := by
  let bound := fun i => eT + cost i * ((M - eT) / cap)
  have hLine : ∀ i ∈ cycles, e i ≤ bound i := by
    intro i hi
    have h := supporting_line hcap (hCost i hi) (hShort i hi) (fun h => (hLong i hi h).1)
    have hEq : bound i = eT + cost i / cap * (M - eT) := by
      dsimp [bound]
      ring
    rwa [hEq]
  refine ⟨weighted_average cycles a cost e hcap hT ha hNorm hBudget hLine, ?_⟩
  intro hEq
  by_contra hNot
  have hLess : eT < M := lt_of_le_of_ne hT hNot
  have hTerm : ∀ i ∈ cycles, a i * e i ≤ a i * bound i :=
    fun i hi => mul_le_mul_of_nonneg_left (hLine i hi) (ha i hi)
  have hSum := Finset.sum_le_sum hTerm
  have hSumId : ∑ i ∈ cycles, a i * bound i =
      eT + (∑ i ∈ cycles, a i * cost i) * ((M - eT) / cap) := by
    simp_rw [bound, mul_add, ← mul_assoc, Finset.sum_add_distrib, ← Finset.sum_mul, hNorm, one_mul]
  have hSlope : 0 < (M - eT) / cap := div_pos (sub_pos.mpr hLess) hcap
  have hSlopeCap : cap * ((M - eT) / cap) = M - eT := by field_simp [hcap.ne']
  have hFull : ∑ i ∈ cycles, a i * cost i = cap := by
    by_contra hNe
    have hBudget' := mul_lt_mul_of_pos_right (lt_of_le_of_ne hBudget hNe) hSlope
    rw [hEq, hSumId] at hSum
    linarith only [hBudget', hSlopeCap, hSum]
  have hWitness : ∃ i ∈ cycles, a i * cost i ≠ 0 := by
    by_contra! hNone
    have hZero : ∑ i ∈ cycles, a i * cost i = 0 := Finset.sum_eq_zero hNone
    linarith only [hFull, hZero, hcap]
  obtain ⟨i, hi, hProd⟩ := hWitness
  have hPos : 0 < cost i := lt_of_le_of_ne (hCost i hi)
    (fun h => hProd (by rw [← h, mul_zero]))
  have hWeight : 0 < a i := lt_of_le_of_ne (ha i hi)
    (fun h => hProd (by rw [← h, zero_mul]))
  have hE : e i < bound i := by
    by_contra! hGe
    have he := le_antisymm (hLine i hi) hGe
    have hMix : mix (cap / cost i) eT (e i) = M := by
      rw [he]
      unfold mix
      dsimp [bound]
      field_simp [hcap.ne', hPos.ne']
      ring
    exact hNot ((hLong i hi hPos).2 hMix)
  have hSum' := Finset.sum_lt_sum hTerm ⟨i, hi, mul_lt_mul_of_pos_left hE hWeight⟩
  rw [hEq, hSumId, hFull, hSlopeCap] at hSum'
  linarith only [hSum']

/-- Równość testów przy s ≤ 1/2 wyznacza średnicę. -/
theorem equality_parameter {z s D eT : ℝ} (hz : 0 < z) (hD₀ : 0 < D)
    (hD : D = 1 - s ^ 2) (hs : s < 1)
    (hT : eT ≤ s / (1 - s)) (hEq : eT = excessLine z s D) :
    s = 1 / (2 * z) := by
  have h := line_identity hz.ne' hD hD₀.ne' hs.ne
  have hLeft := mul_nonpos_of_nonneg_of_nonpos hD₀.le (sub_nonpos.mpr (hEq ▸ hT))
  have hNonneg := div_nonneg (sq_nonneg (z * s - 1 / 2)) hz.le
  have hZero : (z * s - 1 / 2) ^ 2 / z = 0 := by linarith only [h, hLeft, hNonneg]
  have hSq : (z * s - 1 / 2) ^ 2 = 0 := (div_eq_zero_iff.mp hZero).resolve_right hz.ne'
  have hLinear : z * s - 1 / 2 = 0 := pow_eq_zero hSq
  apply (eq_div_iff (show 2 * z ≠ 0 by positivity)).2
  nlinarith only [hLinear]

/-- Wartość profilu trzech klas z twierdzenia 072. -/
theorem three_class_value {W b : ℝ} (hb : 0 < b) (hW : 3 * b ≤ W) :
    let u := b / (2 * (W - 2 * b))
    (W - 2 * b) * (1 - u ^ 2) + b * (1 + u) =
      W - b + b ^ 2 / (4 * (W - 2 * b)) := by
  have hDen : W - 2 * b ≠ 0 := ne_of_gt (by linarith only [hW, hb])
  dsimp only
  field_simp [hDen]
  ring


/-- Złożenie redukcji dla pakowania w zakresie 3 < W / b < 4.
Każdy dłuższy cykl ma dane pary z tym samym wybranym trójkątem.
Hipoteza `hEdges` przenosi ograniczenie pojemności na sumę po krawędziach. -/
theorem mixed_range_bound {ι : Type*} (cycles : Finset ι) (a lengthHalf e : ι → ℝ)
    {W b z s D eT total : ℝ} (hb : 0 < b) (hz₁ : 1 < z) (hz₂ : z < 2)
    (hs : s < 1) (hD₀ : 0 < D) (hD : D = 1 - s ^ 2) (hW : W = b * (z + 2))
    (hT : eT ≤ excessLine z s D) (ha : ∀ i ∈ cycles, 0 ≤ a i)
    (hNorm : ∑ i ∈ cycles, a i = 1)
    (hBudget : ∑ i ∈ cycles, a i * (2 * (lengthHalf i - 1)) ≤ z - 1)
    (hLength : ∀ i ∈ cycles, 1 ≤ lengthHalf i)
    (hShort : ∀ i ∈ cycles, lengthHalf i = 1 → e i ≤ eT)
    (hLong : ∀ i ∈ cycles, 1 < lengthHalf i →
      (lengthHalf i = 2 ∨ 3 ≤ lengthHalf i) ∧
        ∃ data : PairInput (lengthHalf i) z s D, data.X - 2 = eT ∧
          data.Y - 2 * lengthHalf i = e i)
    (hEdges : total ≤ b * D * (z + 1 + ∑ i ∈ cycles, a i * e i)) :
    let cap := W - b + b ^ 2 / (4 * (W - 2 * b))
    total ≤ cap ∧ (total = cap → eT = excessLine z s D) := by
  let cost := fun i => 2 * (lengthHalf i - 1)
  have hCost : ∀ i ∈ cycles, 0 ≤ cost i := by
    intro i hi
    have := hLength i hi
    dsimp [cost]
    linarith
  have hSmall : ∀ i ∈ cycles, cost i = 0 → e i ≤ eT := by
    intro i hi h
    exact hShort i hi (by dsimp [cost] at h; linarith only [h])
  have hLarge : ∀ i ∈ cycles, 0 < cost i →
      mix ((z - 1) / cost i) eT (e i) ≤ excessLine z s D ∧
        (mix ((z - 1) / cost i) eT (e i) = excessLine z s D → eT = excessLine z s D) := by
    intro i hi h
    have hl : 1 < lengthHalf i := by dsimp [cost] at h; linarith only [h]
    obtain ⟨hl', data, hTriangle, hCycle⟩ := hLong i hi hl
    have hResult := data.pair_bound hl' hz₁ hz₂ hs hD₀ hD
    dsimp only at hResult
    rwa [hTriangle, hCycle] at hResult
  obtain ⟨hAvg, hRigid⟩ := weighted_pair_bound cycles a cost e
    (sub_pos.mpr hz₁) hT ha hNorm hBudget hCost hSmall hLarge
  dsimp only
  rw [← cap_identity hb (by linarith only [hz₁]) hD₀ hW hD]
  have hScaled := mul_le_mul_of_nonneg_left (add_le_add_left hAvg (z + 1)) (mul_pos hb hD₀).le
  refine ⟨hEdges.trans hScaled, fun hEq => hRigid ?_⟩
  have hUpper := le_antisymm hScaled (hEq ▸ hEdges)
  have hCancel := (mul_right_inj' (mul_pos hb hD₀).ne').1 hUpper
  linarith only [hCancel]

#print axioms mass_expansion
#print axioms mass_bound
#print axioms midpoint_bound
#print axioms total_bound
#print axioms total_defect_bound
#print axioms eps_cap_bound
#print axioms side_margin_bound
#print axioms side_defect_bound
#print axioms PairInput.pair_bound
#print axioms weighted_pair_bound
#print axioms mixed_range_bound
#print axioms equality_parameter
#print axioms three_class_value

end OddCycleWeights
