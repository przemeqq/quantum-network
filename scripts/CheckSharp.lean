import QuantumNetwork.SharpData

open QuantumNetwork.Sharp

def main (args : List String) : IO Unit := do
  let [file] := args | throw (IO.userError "expected the path of a certificate stream")
  let input ← IO.FS.readFile file
  unless replay input do throw (IO.userError "invalid tree data or failed verification")
  IO.println s!"Verified all 2939 leaves in {allRoots.length} trees."
