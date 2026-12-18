import QuantumNetwork.SharpMatrix

/-! Each stream line has a case label, a zero-based leaf index, and the 136
upper-triangular coefficients in row order. -/

open QuantumNetwork.Sharp

private def casesAndCounts : List (String × Nat) :=
  [("potential11/U", 96), ("potential11/A", 33), ("potential11/B", 4), ("potential11/C", 3),
   ("transport/0a", 2), ("transport/1a", 4), ("transport/0b", 6), ("transport/1b", 11),
   ("conflict/1U00", 615), ("conflict/1T30", 81), ("conflict/1T31", 7),
   ("conflict/1T50", 14), ("conflict/1T51", 47), ("conflict/2U00", 1437),
   ("conflict/2V40", 110), ("conflict/2V41", 382), ("conflict/2T00", 87)]

private def unpack : Nat → List Int → SharpMatrix
  | 0, _ => []
  | n + 1, coefficients =>
    let (row, tail) := coefficients.splitAt (n + 1)
    row :: unpack n tail

private def checkLine (line caseName : String) (index : Nat) : IO Unit := do
  let label := s!"{caseName} leaf {index}"
  let caseId :: leafId :: fields := ((line.stripSuffix "\n").stripSuffix "\r").splitOn " "
    | throw (IO.userError s!"{label}: expected case name, leaf index, and coefficients")
  unless caseId == caseName && leafId == toString index do
    throw (IO.userError s!"{label}: received {caseId} leaf {leafId} out of order")
  unless fields.length == 136 do
    throw (IO.userError s!"{label}: expected 136 coefficients for a 16-by-16 matrix")
  let some coefficients := fields.mapM String.toInt?
    | throw (IO.userError s!"{label}: expected integer coefficients")
  unless checkPositive (unpack 16 coefficients) do
    throw (IO.userError s!"{label}: positive-definite check failed")

def main : List String → IO Unit
  | [file] => do
    let stream ← IO.FS.Handle.mk file .read
    let mut total := 0
    for (caseName, count) in casesAndCounts do
      for index in [:count] do
        let line ← stream.getLine
        if line.isEmpty then
          throw (IO.userError s!"{caseName} leaf {index}: unexpected end of stream")
        checkLine line caseName index
        total := total + 1
      IO.println s!"{caseName}: checked {count} matrices"
    unless (← stream.getLine).isEmpty do
      throw (IO.userError "Unexpected data after the last matrix")
    IO.println s!"Checked {total} positive-definite matrices"
  | _ => throw (IO.userError "Usage: lake env lean --run scripts/CheckMatrices.lean FILE")
