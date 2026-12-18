import QuantumNetwork.SharpIncidence

namespace QuantumNetwork.Sharp
open Slot

abbrev Pattern := ℕ × ℕ × ℕ

def vertex (p : Pattern) : Slot → ℕ
  | I => p.1
  | O => p.2.1
  | S => p.2.2

/-- A zero code is a position used only once. A positive code identifies
a shared vertex of the containing family, possibly with further incidences. -/
structure Placement (bs : List ℕ) (ps : List Pattern) (rs : List ℕ) (code : ℕ → ℕ) : Prop where
  len : ps.length = rs.length
  nodup : rs.Nodup
  active : ∀ i ∈ rs, ∃ b ∈ bs, b.testBit i = true
  present : ∀ a ∈ ps.zip rs, ∀ h, code (vertex a.1 h) ≠ 0 →
    code (vertex a.1 h) ∈ bs ∧ (code (vertex a.1 h)).testBit a.2 = true
  distinct : ∀ a ∈ ps.zip rs, ∀ h k, code (vertex a.1 h) ≠ 0 →
    code (vertex a.1 h) = code (vertex a.1 k) → h = k
  privateSlot : ∀ a ∈ ps.zip rs, ∀ h, code (vertex a.1 h) = 0 →
    ∀ b ∈ ps.zip rs, ∀ k, vertex a.1 h = vertex b.1 k → a.2 = b.2 ∧ h = k

end QuantumNetwork.Sharp
