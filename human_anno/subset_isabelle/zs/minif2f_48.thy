theory isabelle_48
imports Main
begin

lemma arithmetic_sequence_2010th_term:
  fixes p q :: int
  defines "a \<equiv> (\<lambda> n. p + (n - 1) * d)" 
  assumes "a 1 = p"
    and "a 2 = 9"
    and "a 3 = 3*p - q"
    and "a 4 = 3*p + q"
  shows "a 2010 = 8041"
  sorry

end