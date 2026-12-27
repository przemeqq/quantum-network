import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity.Basic
import Mathlib.Tactic.Ring

/-!
# Dwa wiersze z dowolnej pary w skali `r = 1`

`x`, `h` i `s` oznaczają dane z (2) w `README.md`. Indeksy cyklu
reprezentujemy ciągami okresowymi. Na krawędzi `i` leżą pozycje `i` i `i+1`.
Górne ograniczenie obu odległości do wierszy zapisujemy jako `|x i| + h i ≤ 1 + 2 * η`.
-/

open scoped BigOperators

namespace OddCycleRows

/-- Suma po pełnym okresie jest niezależna od początku. -/
private theorem sum_period {m : ℕ} (hm : 0 < m) (f : ℕ → ℝ)
    (hf : ∀ i, f (i + m) = f i) (a : ℕ) :
    ∑ j ∈ Finset.range m, f (a + j) = ∑ j ∈ Finset.range m, f j := by
  obtain ⟨n, rfl⟩ : ∃ n, m = n + 1 := ⟨m - 1, by omega⟩
  induction a with
  | zero => simp
  | succ a ih =>
      rw [← ih, Finset.sum_range_succ, Finset.sum_range_succ']
      simp only [add_zero, Nat.add_assoc, add_comm 1, hf]

/-- Naprzemienne sumowanie na ścieżce przed wyborem jej parzystości. -/
private theorem alternating_path (x s : ℕ → ℝ)
    (hxs : ∀ i, |x i + x (i + 1)| ≤ 2 * s i) (n i : ℕ) :
    |x i - (-1 : ℝ)^n * x (i + n)| ≤ 2 * ∑ j ∈ Finset.range n, s (i + j) := by
  induction n generalizing i with
  | zero => simp
  | succ n ih =>
      have he : x i - (-1 : ℝ)^(n + 1) * x (i + (n + 1)) =
          (x i + x (i + 1)) - (x (i + 1) - (-1 : ℝ)^n * x (i + 1 + n)) := by
        rw [show i + (n + 1) = i + 1 + n by omega, pow_succ]
        ring
      rw [he, Finset.sum_range_succ']
      have h := abs_sub_le (x i + x (i + 1)) 0 (x (i + 1) - (-1 : ℝ)^n * x (i + 1 + n))
      simp only [sub_zero, zero_sub, abs_neg] at h
      calc
        _ ≤ |x i + x (i + 1)| + |x (i + 1) - (-1 : ℝ)^n * x (i + 1 + n)| := h
        _ ≤ 2 * s i + 2 * (∑ j ∈ Finset.range n, s (i + 1 + j)) :=
          add_le_add (hxs i) (ih (i + 1))
        _ = _ := by
          have hSum : (∑ j ∈ Finset.range n, s (i + 1 + j)) =
              ∑ j ∈ Finset.range n, s (i + (j + 1)) :=
            Finset.sum_congr rfl (fun j _ => congrArg s (by omega))
          rw [hSum, add_zero]
          ring

/-- Dolna granica (3) z dwu przyległych krawędzi i reszty cyklu. -/
private theorem two_edge_estimate {η x x₀ x₂ h h₀ h₂ s₀ s₁ S : ℝ}
    (hh : 0 ≤ h) (hpath : |x₀ + x₂| ≤ 2 * (S - (s₀ + s₁)))
    (hcap₀ : h₀ + h - 2 * η ≤ 2 * s₀) (hcap₁ : h + h₂ - 2 * η ≤ 2 * s₁)
    (hp₀ : 1 + x₀ * x - h₀ * h ≤ 2 * s₀) (hp₁ : 1 + x * x₂ - h * h₂ ≤ 2 * s₁) :
    (1 + h) * S ≥ 1 + h^2 - 2 * η * h + (1 - |x| + h) * (S - (s₀ + s₁)) := by
  have hprod : -(|x| * (2 * (S - (s₀ + s₁)))) ≤ x * (x₀ + x₂) := by
    have hb := mul_le_mul_of_nonneg_left hpath (abs_nonneg x)
    have ha := neg_abs_le (x * (x₀ + x₂))
    rw [abs_mul] at ha
    linarith only [ha, hb]
  have hht : (h₀ + h₂) * h ≤ (2 * (s₀ + s₁) + 4 * η - 2 * h) * h :=
    mul_le_mul_of_nonneg_right (by linarith only [hcap₀, hcap₁]) hh
  nlinarith only [hprod, hht, hp₀, hp₁]

/-- Przy małym zapasie każda wysokość należy do przedziału `[η, 1]`. -/
private theorem height_range {η x h L S : ℝ}
    (hη : η < 1) (hx : |x| ≤ 1) (hh : 0 ≤ h) (hL : L ≤ S) (hS : S ≤ 1 - η)
    (he : (1 + h) * S ≥ 1 + h^2 - 2 * η * h + (1 - |x| + h) * (S - L)) :
    η ≤ h ∧ h ≤ 1 := by
  have hRest := mul_nonneg (show 0 ≤ 1 - |x| + h by linarith) (sub_nonneg.mpr hL)
  have hBound := mul_le_mul_of_nonneg_left hS (show 0 ≤ 1 + h by linarith)
  have hFactor : (h - 1) * (h - η) ≤ 0 := by
    nlinarith only [he, hRest, hBound]
  rcases mul_nonpos_iff.mp hFactor with ⟨hOne, hEta⟩ | ⟨hOne, hEta⟩
  · exfalso
    linarith
  · constructor <;> linarith

/-- Skrócone oszacowanie zapasu przy wierzchołku z §5. -/
private theorem incident_bound {η x h L S : ℝ}
    (hη : 0 ≤ η) (hx : |x| ≤ 1) (hDiam : |x| + h ≤ 1 + 2 * η)
    (hLo : η ≤ h) (hHi : h ≤ 1) (hS : S ≤ 1 - η)
    (he : (1 + h) * S ≥ 1 + h^2 - 2 * η * h + (1 - |x| + h) * (S - L)) :
    (1 - η) / 2 ≤ L ∨ (η = 0 ∧ |x| = 1) := by
  have hBC : 0 ≤ 1 - |x| + h := by linarith
  rcases hBC.eq_or_lt with hzero | hpos
  · exact Or.inr ⟨by linarith, by linarith⟩
  · left
    have hProd := mul_nonneg (show 0 ≤ (1 - |x| + η) - (h - η) by linarith)
      (show 0 ≤ (1 - η) - (h - η) by linarith)
    have hScale := mul_le_mul_of_nonneg_left hS (abs_nonneg x)
    have hStep : (1 - |x| + h) * ((h - η) + (1 - η)) / 2 ≤ (1 - |x| + h) * L := by
      nlinarith only [he, hProd, hScale]
    have hDiv : ((h - η) + (1 - η)) / 2 ≤ L :=
      le_of_mul_le_mul_left (by convert hStep using 1; ring) hpos
    linarith

/-- Przy `m ≥ 5` równanie (3) wystarcza do wykluczenia małego zapasu. -/
theorem longCycle_small_slack {m : ℕ} (hm : 5 ≤ m) (hOdd : Odd m)
    (η : ℝ) (hη₀ : 0 ≤ η) (hη₁ : η < 1) (x h s : ℕ → ℝ)
    (xPeriod : ∀ i, x (i + m) = x i) (sPeriod : ∀ i, s (i + m) = s i)
    (hNonneg : ∀ i, 0 ≤ h i) (xBound : ∀ i, |x i| ≤ 1)
    (hTriangle : ∀ i, |x i + x (i + 1)| ≤ 2 * s i)
    (hEdgeCap : ∀ i, h i + h (i + 1) - 2 * η ≤ 2 * s i)
    (hPtolemy : ∀ i, 1 + x i * x (i + 1) - h i * h (i + 1) ≤ 2 * s i)
    (hCrossCap : ∀ i, |x i| + h i ≤ 1 + 2 * η)
    (hS : (∑ i ∈ Finset.range m, s i) ≤ 1 - η) :
    η = 0 ∧ (∑ i ∈ Finset.range m, s i) = 1 := by
  let S := ∑ i ∈ Finset.range m, s i
  have hSN : S ≤ 1 - η := hS
  have hLocal (i : ℕ) : (1 - η) / 2 ≤ s i + s (i + 1) ∨ (η = 0 ∧ |x (i + 1)| = 1) := by
    have hOddShort : Odd (m - 2) := by
      obtain ⟨k, hk⟩ := hOdd
      exact ⟨k - 1, by omega⟩
    have hRest : (∑ j ∈ Finset.range (m - 2), s (i + 2 + j)) = S - (s i + s (i + 1)) := by
      -- Zostawiamy pełną sumę po prawej stronie w postaci `S`.
      have hw' : ∑ j ∈ Finset.range m, s (i + j) = S :=
        sum_period (show 0 < m by omega) s sPeriod i
      conv at hw' => lhs; rw [show m = 2 + (m - 2) by omega, Finset.sum_range_add]
      simp only [Finset.sum_range_succ, Finset.range_zero, Finset.sum_empty, zero_add,
        add_zero, ← Nat.add_assoc] at hw'
      linarith only [hw']
    have hPath := alternating_path x s hTriangle (m - 2) (i + 2)
    rw [hOddShort.neg_one_pow, show i + 2 + (m - 2) = i + m by omega, xPeriod, hRest] at hPath
    have hPath' : |x i + x (i + 2)| ≤ 2 * (S - (s i + s (i + 1))) := by
      simpa only [neg_one_mul, sub_neg_eq_add, add_comm (x (i + 2))] using hPath
    have hLS : s i + s (i + 1) ≤ S := by
      linarith only [hPath', abs_nonneg (x i + x (i + 2))]
    have he := two_edge_estimate (hNonneg (i + 1)) hPath' (hEdgeCap i)
      (hEdgeCap (i + 1)) (hPtolemy i) (hPtolemy (i + 1))
    obtain ⟨hlo, hhi⟩ := height_range hη₁ (xBound (i + 1)) (hNonneg (i + 1)) hLS hSN he
    exact incident_bound hη₀ (xBound (i + 1)) (hCrossCap (i + 1)) hlo hhi hSN he
  by_cases hex : ∃ i : ℕ, η = 0 ∧ |x (i + 1)| = 1
  · obtain ⟨i, hEta, hx⟩ := hex
    have hFull := alternating_path x s hTriangle m (i + 1)
    rw [hOdd.neg_one_pow, xPeriod, sum_period (show 0 < m by omega) s sPeriod] at hFull
    have he : |x (i + 1) - (-1) * x (i + 1)| = 2 * |x (i + 1)| := by
      rw [show x (i + 1) - (-1) * x (i + 1) = 2 * x (i + 1) by ring, abs_mul]
      norm_num
    rw [he, hx] at hFull
    exact ⟨hEta, by change S = 1; linarith⟩
  · have hSum := Finset.sum_le_sum (s := Finset.range m) (fun i _ =>
      (hLocal i).resolve_right (fun hi => hex ⟨i, hi⟩))
    rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul, Finset.sum_add_distrib] at hSum
    have hShift : ∑ i ∈ Finset.range m, s (i + 1) = S := by
      simpa only [add_comm 1] using sum_period (show 0 < m by omega) s sPeriod 1
    rw [hShift] at hSum
    change (m : ℝ) * ((1 - η) / 2) ≤ S + S at hSum
    have hmR : (5 : ℝ) ≤ m := by exact_mod_cast hm
    have hGap := mul_nonneg (sub_nonneg.mpr hmR) (show 0 ≤ (1 - η) / 2 by linarith)
    exfalso
    nlinarith only [hGap, hSum, hSN, hη₁]

/-- Funkcja kwadratowa z wiodącym współczynnikiem 1 osiąga większą wartość
na co najmniej jednym końcu przedziału. -/
private theorem quadratic_endpoint {t a b : ℝ} (ht : |t| ≤ b) :
    ∃ w, (w = b ∨ w = -b) ∧ t^2 + a*t ≤ w^2 + a*w := by
  have ⟨hl, hu⟩ := abs_le.mp ht
  have hsq := mul_nonneg (show 0 ≤ b - t by linarith) (show 0 ≤ b + t by linarith)
  rcases le_total 0 a with ha | ha
  · refine ⟨b, Or.inl rfl, ?_⟩
    have hp := mul_le_mul_of_nonneg_left hu ha
    nlinarith only [hsq, hp]
  · refine ⟨-b, Or.inr rfl, ?_⟩
    have hp := mul_le_mul_of_nonpos_left hl ha
    nlinarith only [hsq, hp]

noncomputable def triangleForm (a b c : ℝ) : ℝ :=
  a^2 + b^2 + c^2 - 2 * (a*b + b*c + c*a)

/-- Oszacowanie formy z §4. Dwie wagi `a` i `b` nie przekraczają trzeciej. -/
theorem triangle_form_bound {u v w a b c : ℝ}
    (hu : |u| ≤ a) (hv : |v| ≤ b) (hw : |w| ≤ c) (hac : a ≤ c) (hbc : b ≤ c) :
    triangleForm u v w ≤ (a + b + c)^2 - 4*a*b := by
  obtain ⟨u', hu', hU⟩ := quadratic_endpoint (a := -2 * (v + w)) hu
  obtain ⟨v', hv', hV⟩ := quadratic_endpoint (a := -2 * (u' + w)) hv
  obtain ⟨w', hw', hW⟩ := quadratic_endpoint (a := -2 * (u' + v')) hw
  have ha := (abs_nonneg u).trans hu
  have hb := (abs_nonneg v).trans hv
  have hc := (abs_nonneg w).trans hw
  have hAb := mul_nonneg ha hb
  have hAc := mul_nonneg ha hc
  have hBc := mul_nonneg hb hc
  have hCapA := mul_le_mul_of_nonneg_left hbc ha
  have hCapB := mul_le_mul_of_nonneg_left hac hb
  calc
    triangleForm u v w ≤ triangleForm u' v w := by unfold triangleForm; nlinarith only [hU]
    _ ≤ triangleForm u' v' w := by unfold triangleForm; nlinarith only [hV]
    _ ≤ triangleForm u' v' w' := by unfold triangleForm; nlinarith only [hW]
    _ ≤ (a + b + c)^2 - 4*a*b := by
      rcases hu' with rfl | rfl <;> rcases hv' with rfl | rfl <;> rcases hw' with rfl | rfl <;>
        unfold triangleForm <;> nlinarith only [hAb, hAc, hBc, hCapA, hCapB]

/-- W dowodzie dla trójkąta kładziemy największy zapas na krawędzi 31. -/
private theorem triangle_small_slack_ordered {η x₁ x₂ x₃ h₁ h₂ h₃ a b c : ℝ}
    (hη₀ : 0 ≤ η) (hη₁ : η < 1)
    (hh₂ : 0 ≤ h₂) (hh₃ : 0 ≤ h₃) (hx₂ : |x₂| ≤ 1)
    (ht₁ : |x₁ + x₂| ≤ 2*a) (ht₂ : |x₂ + x₃| ≤ 2*b) (ht₃ : |x₃ + x₁| ≤ 2*c)
    (hd₁ : h₁ + h₂ - 2*η ≤ 2*a) (hd₂ : h₂ + h₃ - 2*η ≤ 2*b)
    (hp₁ : 1 + x₁*x₂ - h₁*h₂ ≤ 2*a) (hp₂ : 1 + x₂*x₃ - h₂*h₃ ≤ 2*b)
    (hp₃ : 1 + x₃*x₁ - h₃*h₁ ≤ 2*c) (hac : a ≤ c) (hbc : b ≤ c)
    (hS : a + b + c ≤ 1 - η) : η = 0 ∧ a + b + c = 1 := by
  let S := a + b + c
  have hSN : S ≤ 1 - η := hS
  have ha : 0 ≤ a := by linarith only [ht₁, abs_nonneg (x₁ + x₂)]
  have hb : 0 ≤ b := by linarith only [ht₂, abs_nonneg (x₂ + x₃)]
  have hc : 0 ≤ c := by linarith only [ht₃, abs_nonneg (x₃ + x₁)]
  have hpath : |x₁ + x₃| ≤ 2 * (S - (a + b)) := by
    rw [add_comm x₁ x₃, show S - (a + b) = c by dsimp [S]; ring]
    exact ht₃
  have he := two_edge_estimate hh₂ hpath hd₁ hd₂ hp₁ hp₂
  have hHeight := (height_range hη₁ hx₂ hh₂ (show a + b ≤ S by dsimp [S]; linarith) hSN he).1
  have hY₁ : |(x₁ + x₂)/2| ≤ a := by rw [abs_div]; norm_num; linarith
  have hY₂ : |(x₂ + x₃)/2| ≤ b := by rw [abs_div]; norm_num; linarith
  have hY₃ : |(x₃ + x₁)/2| ≤ c := by rw [abs_div]; norm_num; linarith
  have hform := triangle_form_bound hY₁ hY₂ hY₃ hac hbc
  unfold triangleForm at hform
  have hCross : -(x₁*x₂ + x₂*x₃ + x₃*x₁) ≤ S^2 - 4*a*b := by
    dsimp [S]
    nlinarith only [hform]
  have hProd : (h₁ + h₂) * (h₂ + h₃) ≤ (2 * (a + η)) * (2 * (b + η)) :=
    mul_le_mul (by linarith only [hd₁]) (by linarith only [hd₂]) (by positivity) (by positivity)
  have hSquare := mul_nonneg (sub_nonneg.mpr hHeight) (show 0 ≤ h₂ + η by positivity)
  have hWeight : a + b ≤ 2*S/3 := by dsimp [S]; linarith only [hac, hbc]
  have hWeighted := mul_le_mul_of_nonneg_left hWeight hη₀
  have hIneq : 2*S ≥ 3 - S^2 - 8*η*S/3 - 3*η^2 := by
    dsimp [S] at *
    nlinarith only [hp₁, hp₂, hp₃, hCross, hProd, hSquare, hWeighted]
  have hGap := sub_nonneg.mpr hSN
  have hGapSq := mul_nonneg hGap (show 0 ≤ 1 - η + S by dsimp [S]; linarith)
  have hGapEta := mul_nonneg hGap hη₀
  have hEtaProd : η * (1 - η) ≤ 0 := by
    nlinarith only [hIneq, hSN, hGapSq, hGapEta]
  have hEta : η = 0 := by
    by_contra hn
    have hPos := mul_pos (lt_of_le_of_ne hη₀ (Ne.symm hn)) (show 0 < 1 - η by linarith)
    linarith only [hEtaProd, hPos]
  have hOne : S = 1 := by
    rw [hEta] at hIneq hGapSq hSN
    nlinarith only [hIneq, hGapSq, hSN]
  exact ⟨hEta, hOne⟩

/-- Skrócony przypadek trójkąta. Wystarczają nierówności (2)
i wierzchołkowe ograniczenia z trójkąta względem obu wierszy. -/
theorem triangle_small_slack {η x₁ x₂ x₃ h₁ h₂ h₃ a b c : ℝ}
    (hη₀ : 0 ≤ η) (hη₁ : η < 1)
    (hh₁ : 0 ≤ h₁) (hh₂ : 0 ≤ h₂) (hh₃ : 0 ≤ h₃)
    (hx₁ : |x₁| ≤ 1) (hx₂ : |x₂| ≤ 1) (hx₃ : |x₃| ≤ 1)
    (ht₁ : |x₁ + x₂| ≤ 2*a) (ht₂ : |x₂ + x₃| ≤ 2*b) (ht₃ : |x₃ + x₁| ≤ 2*c)
    (hd₁ : h₁ + h₂ - 2*η ≤ 2*a) (hd₂ : h₂ + h₃ - 2*η ≤ 2*b)
    (hd₃ : h₃ + h₁ - 2*η ≤ 2*c)
    (hp₁ : 1 + x₁*x₂ - h₁*h₂ ≤ 2*a) (hp₂ : 1 + x₂*x₃ - h₂*h₃ ≤ 2*b)
    (hp₃ : 1 + x₃*x₁ - h₃*h₁ ≤ 2*c)
    (hS : a + b + c ≤ 1 - η) : η = 0 ∧ a + b + c = 1 := by
  by_cases ha : a ≤ c
  · by_cases hb : b ≤ c
    · exact triangle_small_slack_ordered hη₀ hη₁ hh₂ hh₃ hx₂ ht₁ ht₂ ht₃
        hd₁ hd₂ hp₁ hp₂ hp₃ ha hb hS
    · obtain ⟨he, hOne⟩ := triangle_small_slack_ordered hη₀ hη₁ hh₁ hh₂ hx₁ ht₃ ht₁ ht₂
        hd₃ hd₁ hp₃ hp₁ hp₂ (by linarith) (by linarith) (by linarith only [hS])
      exact ⟨he, by linarith only [hOne]⟩
  · by_cases hb : b ≤ a
    · obtain ⟨he, hOne⟩ := triangle_small_slack_ordered hη₀ hη₁ hh₃ hh₁ hx₃ ht₂ ht₃ ht₁
        hd₂ hd₃ hp₂ hp₃ hp₁ hb (by linarith) (by linarith only [hS])
      exact ⟨he, by linarith only [hOne]⟩
    · obtain ⟨he, hOne⟩ := triangle_small_slack_ordered hη₀ hη₁ hh₁ hh₂ hx₁ ht₃ ht₁ ht₂
        hd₃ hd₁ hp₃ hp₁ hp₂ (by linarith) (by linarith) (by linarith only [hS])
      exact ⟨he, by linarith only [hOne]⟩

/-- Algebraiczna postać H58. Zakładamy (2) na krawędziach.
Górne ograniczenie krzyżowe jest potrzebne tylko od pięciu pozycji. -/
theorem slack_bound {m : ℕ} (hm : 3 ≤ m) (hOdd : Odd m) {η : ℝ} (hη₀ : 0 ≤ η)
    (x h s : ℕ → ℝ)
    (xPeriod : ∀ i, x (i + m) = x i) (hPeriod : ∀ i, h (i + m) = h i)
    (sPeriod : ∀ i, s (i + m) = s i)
    (hNonneg : ∀ i, 0 ≤ h i) (xBound : ∀ i, |x i| ≤ 1)
    (hTriangle : ∀ i, |x i + x (i + 1)| ≤ 2 * s i)
    (hEdgeCap : ∀ i, h i + h (i + 1) - 2 * η ≤ 2 * s i)
    (hPtolemy : ∀ i, 1 + x i * x (i + 1) - h i * h (i + 1) ≤ 2 * s i)
    (hCrossCap : 5 ≤ m → ∀ i, |x i| + h i ≤ 1 + 2 * η) :
    max 0 (1 - η) ≤ (∑ i ∈ Finset.range m, s i) ∧
      (0 < η → η < 1 → 1 - η < ∑ i ∈ Finset.range m, s i) := by
  have hs₀ (i : ℕ) : 0 ≤ s i := by
    linarith only [hTriangle i, abs_nonneg (x i + x (i + 1))]
  have hNonnegSum : 0 ≤ ∑ i ∈ Finset.range m, s i :=
    Finset.sum_nonneg (fun i _ => hs₀ i)
  have hSmall (hη₁ : η < 1) (hS : (∑ i ∈ Finset.range m, s i) ≤ 1 - η) :
      η = 0 ∧ (∑ i ∈ Finset.range m, s i) = 1 := by
    by_cases hLong : 5 ≤ m
    · exact longCycle_small_slack hLong hOdd η hη₀ hη₁ x h s xPeriod sPeriod hNonneg
        xBound hTriangle hEdgeCap hPtolemy (hCrossCap hLong) hS
    · have hThree : m = 3 := by obtain ⟨k, hk⟩ := hOdd; omega
      subst m
      have hx₀ : x 3 = x 0 := xPeriod 0
      have hh₀ : h 3 = h 0 := hPeriod 0
      have ht₃ := hTriangle 2
      have hd₃ := hEdgeCap 2
      have hp₃ := hPtolemy 2
      change |x 2 + x 3| ≤ 2 * s 2 at ht₃
      change h 2 + h 3 - 2 * η ≤ 2 * s 2 at hd₃
      change 1 + x 2 * x 3 - h 2 * h 3 ≤ 2 * s 2 at hp₃
      rw [hx₀] at ht₃
      rw [hh₀] at hd₃
      rw [hx₀, hh₀] at hp₃
      norm_num [Finset.sum_range_succ] at hS ⊢
      exact triangle_small_slack hη₀ hη₁ (hNonneg 0) (hNonneg 1) (hNonneg 2)
        (xBound 0) (xBound 1) (xBound 2) (hTriangle 0) (hTriangle 1) ht₃
        (hEdgeCap 0) (hEdgeCap 1) hd₃ (hPtolemy 0) (hPtolemy 1) hp₃ hS
  refine ⟨max_le hNonnegSum ?_, ?_⟩
  · by_cases hη₁ : η < 1
    · rcases le_total (1 - η) (∑ i ∈ Finset.range m, s i) with hBound | hS
      · exact hBound
      · obtain ⟨hEta, hOne⟩ := hSmall hη₁ hS
        linarith only [hEta, hOne]
    · linarith only [hη₁, hNonnegSum]
  · intro hηPos hη₁
    by_contra hn
    have hEta := (hSmall hη₁ (le_of_not_gt hn)).1
    linarith only [hEta, hηPos]

/-- H58 dla odległości od obu wierszy w skali `r = 1`.
`u` i `w` to odległości od wierszy, a `d` to długości kolejnych krawędzi.
Wystarczają podane nierówności trójkąta i Ptolemeusza dla tych danych. -/
theorem rows_bound {m : ℕ} (hm : 3 ≤ m) (hOdd : Odd m) {η : ℝ} (hη₀ : 0 ≤ η)
    (u w d : ℕ → ℝ)
    (uPeriod : ∀ i, u (i + m) = u i) (wPeriod : ∀ i, w (i + m) = w i)
    (dPeriod : ∀ i, d (i + m) = d i)
    (hRow : ∀ i, 1 ≤ u i + w i) (hDiff : ∀ i, |u i - w i| ≤ 1)
    (hViaU : ∀ i, d i ≤ u i + u (i + 1)) (hViaW : ∀ i, d i ≤ w i + w (i + 1))
    (hEdgeCap : ∀ i, d i ≤ 1 + η)
    (hPtolemy : ∀ i, d i ≤ u i * w (i + 1) + w i * u (i + 1))
    (hCrossCap : 5 ≤ m → ∀ i, u i ≤ 1 + η ∧ w i ≤ 1 + η) :
    (∑ i ∈ Finset.range m, d i) + max 0 (1 - η) ≤
      (∑ i ∈ Finset.range m, (u i + w i)) ∧
    (0 < η → η < 1 → (∑ i ∈ Finset.range m, d i) + (1 - η) <
      ∑ i ∈ Finset.range m, (u i + w i)) := by
  let q (i : ℕ) := u i + w i
  let x (i : ℕ) := u i - w i
  let h (i : ℕ) := q i - 1
  let s (i : ℕ) := (q i + q (i + 1)) / 2 - d i
  have qPeriod (i : ℕ) : q (i + m) = q i := by simp only [q, uPeriod, wPeriod]
  have xPeriod (i : ℕ) : x (i + m) = x i := by simp only [x, uPeriod, wPeriod]
  have hPeriod (i : ℕ) : h (i + m) = h i := by simp only [h, qPeriod]
  have sPeriod (i : ℕ) : s (i + m) = s i := by
    simp only [s, qPeriod, dPeriod, show i + m + 1 = i + 1 + m by omega]
  have hNonneg (i : ℕ) : 0 ≤ h i := sub_nonneg.mpr (hRow i)
  have hTriangle (i : ℕ) : |x i + x (i + 1)| ≤ 2 * s i := by
    apply abs_le.mpr
    dsimp [x, s, q]
    constructor <;> linarith only [hViaU i, hViaW i]
  have hCap (i : ℕ) : h i + h (i + 1) - 2*η ≤ 2 * s i := by
    dsimp [h, s, q]
    linarith only [hEdgeCap i]
  have hPt (i : ℕ) : 1 + x i * x (i + 1) - h i * h (i + 1) ≤ 2 * s i := by
    dsimp [x, h, s, q]
    nlinarith only [hPtolemy i]
  have hCross (hm₅ : 5 ≤ m) (i : ℕ) : |x i| + h i ≤ 1 + 2*η := by
    obtain ⟨hu, hw⟩ := hCrossCap hm₅ i
    apply le_of_sub_nonneg
    have hb : |x i| ≤ 1 + 2*η - h i := by
      apply abs_le.mpr
      dsimp [x, h, q]
      constructor <;> linarith only [hu, hw]
    linarith only [hb]
  obtain ⟨hWeak, hStrict⟩ := slack_bound hm hOdd hη₀ x h s xPeriod hPeriod sPeriod hNonneg
    hDiff hTriangle hCap hPt hCross
  have hShift : (∑ i ∈ Finset.range m, q (i + 1)) = ∑ i ∈ Finset.range m, q i := by
    simpa only [add_comm 1] using sum_period (show 0 < m by omega) q qPeriod 1
  have hSum : (∑ i ∈ Finset.range m, s i) =
      (∑ i ∈ Finset.range m, q i) - ∑ i ∈ Finset.range m, d i := by
    simp only [s, Finset.sum_sub_distrib, div_eq_mul_inv, ← Finset.sum_mul,
      Finset.sum_add_distrib, hShift]
    ring
  rw [hSum] at hWeak hStrict
  refine ⟨?_, fun hEtaPos hEtaLt => ?_⟩
  · change (∑ i ∈ Finset.range m, d i) + max 0 (1 - η) ≤ ∑ i ∈ Finset.range m, q i
    linarith only [hWeak]
  · change (∑ i ∈ Finset.range m, d i) + (1 - η) < ∑ i ∈ Finset.range m, q i
    linarith only [hStrict hEtaPos hEtaLt]

#print axioms triangle_form_bound
#print axioms triangle_small_slack
#print axioms longCycle_small_slack
#print axioms slack_bound
#print axioms rows_bound

end OddCycleRows
