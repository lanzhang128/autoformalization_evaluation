theory isabelle_192
imports Main "HOL-Number_Theory.Number_Theory"
begin

lemma number_of_n_satisfying:
  "card {n::nat. 0 < n ∧ n < 60 ∧ (4 * n) mod 6 = 2} = 20"
  sorry

end