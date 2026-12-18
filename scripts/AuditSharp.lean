import QuantumNetwork.SharpData
import QuantumNetwork.SharpConclusion

/-! The finite inputs appear in the types. Report the logical dependencies
of the main results and each separate part of the proof. -/
#check QuantumNetwork.Sharp.cStar
#check QuantumNetwork.Sharp.checked_gap
#check QuantumNetwork.Sharp.Certified
#check QuantumNetwork.Sharp.scanPass

#print axioms QuantumNetwork.Sharp.partitionKappa_attained
#print axioms QuantumNetwork.Sharp.partitionKappa_lt_of_sumLoss_gt
#print axioms QuantumNetwork.Sharp.exists_minimal
#print axioms QuantumNetwork.Sharp.two_neighbors
#print axioms QuantumNetwork.Sharp.path_cost
#print axioms QuantumNetwork.Sharp.clique_bound
#print axioms QuantumNetwork.Sharp.minimal_pointwise
#print axioms QuantumNetwork.Sharp.pointwise
#print axioms QuantumNetwork.Sharp.strict_gap
#print axioms QuantumNetwork.Sharp.uniform_gap
#print axioms QuantumNetwork.Sharp.tensor_gap
#print axioms QuantumNetwork.Sharp.checkPositive_pos
#print axioms QuantumNetwork.Sharp.eval_neg_of_expansion
#print axioms QuantumNetwork.Sharp.BaseTest.valid
#print axioms QuantumNetwork.Sharp.CertificateTree.check_excludes
#print axioms QuantumNetwork.Sharp.Certified.excludes
#print axioms QuantumNetwork.Sharp.transport_of_cases
#print axioms QuantumNetwork.Sharp.endpoint_of_cases
#print axioms QuantumNetwork.Sharp.transport_link
#print axioms QuantumNetwork.Sharp.endpoint_link
#print axioms QuantumNetwork.Sharp.appendix_link
#print axioms QuantumNetwork.Sharp.Certified.local_bounds
#print axioms QuantumNetwork.Sharp.Certified.minimal_gap
#print axioms QuantumNetwork.Sharp.small_template_bounds
#print axioms QuantumNetwork.Sharp.small_link
#print axioms QuantumNetwork.Sharp.coveredSmall_of_fin18
#print axioms QuantumNetwork.Sharp.sharp_witness
#print axioms QuantumNetwork.Sharp.checked_inputs
#print axioms QuantumNetwork.Sharp.checked_gap
#print axioms QuantumNetwork.Sharp.sharp_minimum
#print axioms QuantumNetwork.Sharp.cStar
#print axioms QuantumNetwork.small0
#print axioms QuantumNetwork.small1
#print axioms QuantumNetwork.small2
#print axioms QuantumNetwork.small3
#print axioms QuantumNetwork.small4
#print axioms QuantumNetwork.Example.exactSeven
#print axioms QuantumNetwork.Sharp.certified_of_replay
#print axioms QuantumNetwork.Sharp.legal_mask_family_graded
#print axioms QuantumNetwork.Sharp.incidence_of_small
#print axioms QuantumNetwork.Sharp.colour_sound
#print axioms QuantumNetwork.Sharp.cliqueOf_sound
#print axioms QuantumNetwork.Sharp.checkPlacement_sound
#print axioms QuantumNetwork.Sharp.Placement.realize
#print axioms QuantumNetwork.Sharp.subset_template_bound
#print axioms QuantumNetwork.Sharp.small_of_scan
