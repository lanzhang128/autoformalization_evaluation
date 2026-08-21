theory isabelle_85
imports Main "HOL-Number_Theory.Number_Theory"
begin

lemma product_divisible_by_c:
  fixes k m n :: nat
  assumes "prime (m + k + 1)" "m + k + 1 > n + 1"
  defines "c s \<equiv> s * (s + 1)"
  shows "(\<Prod>i = 1..n. (c (m + i) - c k)) mod (\<Prod>i = 1..n. c i) = 0"
  sorry

end