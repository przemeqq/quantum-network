import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
# Upakowanie dwóch cykli nieparzystych

Część algebraiczna twierdzenia 23 Wang i in. dla dwóch cykli o wadze 1.
Oszacowania geometryczne oraz przejście od widma tensorowego do odległości
są jawnymi hipotezami. Liczbę krawędzi oznaczamy przez `N`.
-/

namespace EvenCyclePacking

/-- Górna granica z upakowania dwóch cykli. -/
noncomputable def packingCap (N : ℝ) : ℝ :=
  N - 2 + 1 / (N - 4)

/-- Dane cyklu długości `2*k+1` i pary `P,Q` w odległości `D`.
`chordSum` jest sumą odległości po nieuporządkowanych parach cyklu.
`diameterRows` sumuje odległości od `P` i `Q` do wierzchołków cyklu.
Warunki `chords` i `rows` są odpowiednio treścią Tw. 11 i Lem. 10.
W nierówności masowej każdy wierzchołek cyklu ma masę 1, a `P,Q` dostają
dodatkowo po `a`. -/
structure CycleInput (H D : ℝ) where
  k : ℕ
  perimeter : ℝ
  chordSum : ℝ
  diameterRows : ℝ
  length_bound : 2 * (k : ℝ) + 1 ≤ 2 * H - 3
  chords : (k : ℝ) * perimeter - (k : ℝ) * ((k : ℝ) - 1) * D ≤ chordSum
  rows : perimeter + D ≤ diameterRows
  mass : ∀ a : ℝ, 0 ≤ a →
    chordSum + a * diameterRows + a ^ 2 * D ≤ (2 * (k : ℝ) + 1 + 2 * a) ^ 2 / 4

def CycleInput.length {H D : ℝ} (cycle : CycleInput H D) : ℝ :=
  2 * (cycle.k : ℝ) + 1

/-- Dodatkowa masa `H-k-2` daje ten sam współczynnik `H-2` dla każdego cyklu. -/
theorem CycleInput.adjusted_bound {H D : ℝ} (cycle : CycleInput H D)
    (hH : 2 < H) :
    cycle.perimeter + (H - cycle.length) * D ≤ H - 1 + 1 / (4 * (H - 2)) := by
  let a : ℝ := H - (cycle.k : ℝ) - 2
  have ha : 0 ≤ a := by
    dsimp [a]
    linarith only [cycle.length_bound]
  have hRows := mul_le_mul_of_nonneg_left cycle.rows ha
  have hEnergy := cycle.mass a ha
  have hCycle :
      ((cycle.k : ℝ) + a) * (cycle.perimeter + (a - (cycle.k : ℝ) + 1) * D) ≤
        (2 * (cycle.k : ℝ) + 1 + 2 * a) ^ 2 / 4 := by
    nlinarith only [cycle.chords, hRows, hEnergy]
  have hFactor : (cycle.k : ℝ) + a = H - 2 := by dsimp [a]; ring
  have hDiameter : a - (cycle.k : ℝ) + 1 = H - cycle.length := by
    dsimp [a, CycleInput.length]
    ring
  have hMass : 2 * (cycle.k : ℝ) + 1 + 2 * a = 2 * H - 3 := by dsimp [a]; ring
  rw [hFactor, hDiameter, hMass] at hCycle
  have hPositive : 0 < H - 2 := sub_pos.mpr hH
  calc
    cycle.perimeter + (H - cycle.length) * D ≤ (2 * H - 3) ^ 2 / 4 / (H - 2) :=
      (le_div_iff₀ hPositive).2 (by simpa only [mul_comm] using hCycle)
    _ = H - 1 + 1 / (4 * (H - 2)) := by
      field_simp [hPositive.ne']
      ring

/-- Suma po dwóch cyklach ze wspólną średnicą. Hipoteza `hEdges` ogranicza
każdą krawędź poza upakowaniem przez `D`; cykle wnoszą obwody. -/
theorem two_cycle_bound {N D total : ℝ} (hN : 4 < N)
    (first second : CycleInput (N / 2) D)
    (hEdges : total ≤ first.perimeter + second.perimeter +
      (N - first.length - second.length) * D) :
    total ≤ packingCap N := by
  have hH : 2 < N / 2 := by linarith only [hN]
  have hFirst := first.adjusted_bound hH
  have hSecond := second.adjusted_bound hH
  have hSum :
      total ≤ 2 * (N / 2 - 1 + 1 / (4 * (N / 2 - 2))) := by
    linarith only [hEdges, hFirst, hSecond]
  have hPositive : 0 < N - 4 := sub_pos.mpr hN
  have hDenominator : 4 * (N / 2 - 2) = 2 * (N - 4) := by ring
  calc
    total ≤ 2 * (N / 2 - 1 + 1 / (4 * (N / 2 - 2))) := hSum
    _ = packingCap N := by
      rw [hDenominator, packingCap]
      field_simp [hPositive.ne']

/-- Wzór (2.6) Wang i in. dla uporządkowanych wag z dodatnim `z`. -/
noncomputable def threeBlockExponent (x y z : ℝ) : ℝ :=
  x + y + (max ((x + y) * z - x * y) 0) ^ 2 / (4 * x * y * z)

/-- Wagi `(N-4,2,2)` dają wartość równą granicy z upakowania. -/
theorem three_block_value (N : ℝ) (hN : 4 < N) :
    threeBlockExponent (N - 4) 2 2 = packingCap N := by
  have hPositive : 0 < N - 4 := sub_pos.mpr hN
  have hNumerator : (N - 4 + 2) * 2 - (N - 4) * 2 = 4 := by ring
  rw [threeBlockExponent, hNumerator, max_eq_left (by norm_num : (0 : ℝ) ≤ 4)]
  unfold packingCap
  field_simp [hPositive.ne']
  ring

/-- Nierówność masowa dla odległości między trzema blokami. -/
def ThreePointMass (dAB dAC dBC : ℝ) : Prop :=
  ∀ a b c : ℝ, 0 ≤ a → 0 ≤ b → 0 ≤ c →
    a * b * dAB + a * c * dAC + b * c * dBC ≤ (a + b + c) ^ 2 / 4

/-- Świadectwo sumy kwadratów dla odległości `1-s², (1+s)/2, (1+s)/2`. -/
theorem mass_square_certificate (s a b c : ℝ) :
    (a + b + c) ^ 2 -
      4 * (a * b * (1 - s ^ 2) + a * c * ((1 + s) / 2) + b * c * ((1 + s) / 2)) =
      (c - s * (a + b)) ^ 2 + (1 - s ^ 2) * (a - b) ^ 2 := by
  ring

theorem witness_mass {s : ℝ} (hs₀ : 0 ≤ s) (hs₁ : s ≤ 1) :
    ThreePointMass (1 - s ^ 2) ((1 + s) / 2) ((1 + s) / 2) := by
  intro a b c _ _ _
  have hCoefficient : 0 ≤ 1 - s ^ 2 := by
    nlinarith only [mul_nonneg (sub_nonneg.mpr hs₁) (show 0 ≤ 1 + s by linarith)]
  have hSquares := add_nonneg (sq_nonneg (c - s * (a + b)))
    (mul_nonneg hCoefficient (sq_nonneg (a - b)))
  linarith only [hSquares, mass_square_certificate s a b c]

/-- Odległości ze świadectwa osiągają granicę dla wag `(N-4,2,2)`.
Dla `N ≥ 6` wybór `s = 1/(N-4)` spełnia warunek nierówności masowej. -/
theorem three_block_witness (N : ℝ) (hN : 6 ≤ N) :
    let s := 1 / (N - 4)
    ThreePointMass (1 - s ^ 2) ((1 + s) / 2) ((1 + s) / 2) ∧
      (N - 4) * (1 - s ^ 2) + 2 * ((1 + s) / 2) + 2 * ((1 + s) / 2) = packingCap N := by
  have hPositive : 0 < N - 4 := by linarith only [hN]
  dsimp only
  constructor
  · apply witness_mass (div_nonneg (by norm_num) hPositive.le)
    apply (div_le_iff₀ hPositive).2
    linarith only [hN]
  · unfold packingCap
    field_simp [hPositive.ne']
    ring

/-- Dolna granica pochodzi z trójpodziału, a górna z oceny spektralnej
oraz upakowania. Hipoteza `hSplitting` jest użyciem Lem. 1. -/
theorem exact_of_three_block {N D total κ : ℝ} (hN : 6 ≤ N)
    (first second : CycleInput (N / 2) D)
    (hEdges : total ≤ first.perimeter + second.perimeter +
      (N - first.length - second.length) * D)
    (hSpectral : κ ≤ total)
    (hSplitting : threeBlockExponent (N - 4) 2 2 ≤ κ) :
    κ = packingCap N ∧ N - κ = 2 - 1 / (N - 4) := by
  have hN' : 4 < N := by linarith only [hN]
  have hUpper := hSpectral.trans (two_cycle_bound hN' first second hEdges)
  have hLower : packingCap N ≤ κ := by rwa [three_block_value N hN'] at hSplitting
  have hExact := le_antisymm hUpper hLower
  exact ⟨hExact, by rw [hExact]; unfold packingCap; ring⟩

/-- Dla `t` cykli długości `n` bez wspólnych krawędzi podstawiamy `N=n*t`.
Warunki upakowania i istnienie trójpodziału pozostają hipotezami. -/
theorem cycle_union_exact {n t : ℕ} (hn : 4 ≤ n) (ht : 2 ≤ t) {D total κ : ℝ}
    (first second : CycleInput (((n : ℝ) * t) / 2) D)
    (hEdges : total ≤ first.perimeter + second.perimeter +
      ((n : ℝ) * t - first.length - second.length) * D)
    (hSpectral : κ ≤ total)
    (hSplitting : threeBlockExponent ((n : ℝ) * t - 4) 2 2 ≤ κ) :
    κ = (n : ℝ) * t - 2 + 1 / ((n : ℝ) * t - 4) ∧
      (n : ℝ) * t - κ = 2 - 1 / ((n : ℝ) * t - 4) := by
  have hn' : 4 ≤ (n : ℝ) := by exact_mod_cast hn
  have ht' : 2 ≤ (t : ℝ) := by exact_mod_cast ht
  have hN : 6 ≤ (n : ℝ) * t := by
    nlinarith only [ht', mul_nonneg (sub_nonneg.mpr hn')
      (show 0 ≤ (t : ℝ) by exact_mod_cast Nat.zero_le t)]
  exact exact_of_three_block hN first second hEdges hSpectral hSplitting

/-- Wersja dla rozkładu na `t` czworokątów. -/
theorem c4_union_exact {t : ℕ} (ht : 2 ≤ t) {D total κ : ℝ}
    (first second : CycleInput (4 * (t : ℝ) / 2) D)
    (hEdges : total ≤ first.perimeter + second.perimeter +
      (4 * (t : ℝ) - first.length - second.length) * D)
    (hSpectral : κ ≤ total)
    (hSplitting : threeBlockExponent (4 * (t : ℝ) - 4) 2 2 ≤ κ) :
    κ = 4 * (t : ℝ) - 2 + 1 / (4 * (t : ℝ) - 4) ∧
      4 * (t : ℝ) - κ = 2 - 1 / (4 * (t : ℝ) - 4) := by
  simpa only [Nat.cast_ofNat] using
    (cycle_union_exact (n := 4) (by decide) ht first second hEdges hSpectral hSplitting)

theorem c4_two_value :
    packingCap (4 * 2) = 25 / 4 ∧ 4 * 2 - packingCap (4 * 2) = 7 / 4 := by
  norm_num [packingCap]

#print axioms CycleInput.adjusted_bound
#print axioms two_cycle_bound
#print axioms three_block_value
#print axioms mass_square_certificate
#print axioms witness_mass
#print axioms three_block_witness
#print axioms exact_of_three_block
#print axioms cycle_union_exact
#print axioms c4_union_exact
#print axioms c4_two_value

end EvenCyclePacking
