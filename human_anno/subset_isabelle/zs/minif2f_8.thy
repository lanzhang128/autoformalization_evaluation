theory isabelle_8
imports Complex_Main
begin

lemma smallest_n_020:
  fixes x :: "nat ⇒ real" and n :: nat
  assumes "\<forall>i < n. \<bar>x i\<bar> < 1"
    and "(\<Sum>i<n. \<bar>x i\<bar>) = 19 + \<bar>(\<Sum>i<n. x i)\<bar>"
  shows "n \<ge> 20"
  and "\<exists>x. (\<forall>i < 20. \<bar>x i\<bar> < 1) \<and> (\<Sum>i<20. \<bar>x i\<bar>) = 19 + \<bar>(\<Sum>i<20. x i)\<bar>"
sorry

end