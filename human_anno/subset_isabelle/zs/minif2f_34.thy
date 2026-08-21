theory isabelle_34
imports Main "HOL-Number_Theory.Number_Theory"
begin

lemma number_of_possible_k_is_1:
  "card {k. ∃x y. prime x ∧ prime y ∧ x + y = 63 ∧ x * y = k} = 1"
  sorry

end