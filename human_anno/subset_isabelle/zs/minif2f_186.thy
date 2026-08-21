theory isabelle_186
imports Main "HOL-Number_Theory.Number_Theory"
begin

lemma greatest_gcd_n7_2n1_13:
  "(\<exists>n::nat. gcd (n + 7) (2 * n + 1) = 13) \<and>
   (\<forall>n::nat. gcd (n + 7) (2 * n + 1) \<le> 13)"
  sorry

end