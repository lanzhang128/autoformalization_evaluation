theory isabelle_91
imports Main "HOL-Number_Theory.Number_Theory"
begin

lemma exists_pair_ab_seven:
  ∃a b::nat. 0 < a ∧ 0 < b ∧ ¬ 7 dvd (a * b * (a + b)) ∧ 7^7 dvd ((a + b)^7 - a^7 - b^7)
sorry

end