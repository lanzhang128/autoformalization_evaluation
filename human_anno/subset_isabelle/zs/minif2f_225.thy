theory isabelle_225
imports Main "HOL-Number_Theory.Number_Theory"
begin

lemma smallest_solution_30x_cong_42_mod_47:
  "let x = 39 in 0 < x ∧ (30 * x) mod 47 = 42 ∧ (∀y. 0 < y ∧ (30 * y) mod 47 = 42 ⟶ x ≤ y)"
  sorry

end