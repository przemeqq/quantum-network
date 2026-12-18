import QuantumNetwork.SharpSmall

namespace QuantumNetwork.Sharp
variable {X : Type}

/-- Incidence of shared vertices in a numbering of at most six triangles. -/
structure Incidence (s : Finset (Frame X)) (bs : List ℕ) where
  row : Frame X → ℕ
  pt : ℕ → X
  row_lt : ∀ T ∈ s, row T < 6
  row_inj : ∀ T ∈ s, ∀ U ∈ s, row T = row U → T = U
  pt_inj : ∀ b ∈ bs, ∀ c ∈ bs, pt b = pt c → b = c
  signal : ∀ b ∈ bs, ∀ i, b.testBit i = true ↔
    ∃ T ∈ s, row T = i ∧ pt b ∈ Set.range T
  covers : ∀ T ∈ s, ∀ i, Potential.SharedAt s T (T i) → ∃ b ∈ bs, pt b = T i
  nodup : bs.Nodup

end QuantumNetwork.Sharp
