theory isabelle_104
imports Main
begin

lemma sum_fraction_identity:
  fixes n :: nat
  assumes "n > 0"
  shows "(\<Sum>k=0..<n. 1 / ((k+1) * (k+2))) = n / (n+1)"
  sorry

end