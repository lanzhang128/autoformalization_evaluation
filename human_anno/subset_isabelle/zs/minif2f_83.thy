theory isabelle_83
imports Complex_Main
begin

lemma trig_sum_cot:
  fixes n :: nat and x :: real
  assumes "\<forall>t\<le>n. \<forall>k::int. x \<noteq> (k * pi) / (2^t)"
  shows "(\<Sum>i=1..n. 1 / sin (2^i * x)) = cot x - cot (2^n * x)"
  sorry

end