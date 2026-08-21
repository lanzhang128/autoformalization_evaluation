theory isabelle_148
imports Main
begin

lemma min_value_y:
  fixes x y :: real
  assumes "y = x^2 - 6*x + 13"
  shows "y \<ge> 4"
    and "\<exists>x0. y = 4 \<and> x0^2 - 6*x0 + 13 = 4"
  sorry

end