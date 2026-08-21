theory isabelle_222
imports Main "HOL-Number_Theory.Number_Theory"
begin

lemma lcm_gcd_minimum_22:
  assumes "n > 0" "k > 0" "5 < (n::nat) / (k::nat)" "(n::nat) / (k::nat) < 6"
  shows "22 \<le> lcm n k div gcd n k"
    and "\<exists>n k. n > 0 \<and> k > 0 \<and> 5 < (n::nat) / (k::nat) \<and> (n::nat) / (k::nat) < 6 \<and> lcm n k div gcd n k = 22"
  sorry

end