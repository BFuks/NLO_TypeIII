(* Diagonal CKM matrix. Lepton mixing is unaffected. *)
M$Restrictions = {
  CKM[i_, i_] -> 1,
  CKM[i_?NumericQ, j_?NumericQ] :> 0 /; i =!= j,
  cabi -> 0
}
