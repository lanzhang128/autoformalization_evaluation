theory isabelle_219
imports Main "HOL-Number_Theory.Number_Theory"
begin

lemma gcd_power_remainder:
  fixes n :: nat
  defines "n \<equiv> card {m. 1 \<le> m \<and> m \<le> 8 \<and> gcd m 8 = 1}"
  shows "3 ^ n mod 8 = 1"
  sorry

end