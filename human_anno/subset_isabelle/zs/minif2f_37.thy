theory isabelle_37
imports Complex_Main
begin

lemma log_sum_maximum:
  fixes a b :: real
  assumes "a ≥ b" "b > 1"
  shows "(\<Sum>i\<in>{a,b}. log i (i / (if i = a then b else a))) ≤ 0"
    and "(\<exists>a b. a ≥ b ∧ b > 1 ∧ (\<Sum>i\<in>{a,b}. log i (i / (if i = a then b else a))) = 0)"
  sorry

end