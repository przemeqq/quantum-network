import QuantumNetwork.SharpData
import QuantumNetwork.SharpGrade

/-! Separate compiler-assisted proof of the two closed Boolean evaluations.
This module is deliberately outside the kernel-only dependency audit. -/
namespace QuantumNetwork.Sharp.Compiled
set_option maxHeartbeats 0
set_option maxRecDepth 8192
set_option Elab.async false

theorem enumeration : scanPass = true := by native_decide

private def stream := include_str "qnsharp.stream"

theorem certificates : Certified := by
  apply certified_of_replay (input := stream)
  native_decide

#print axioms enumeration
#print axioms certificates
end QuantumNetwork.Sharp.Compiled
