theory isabelle_173
imports Complex_Main
begin

lemma quadratic_roots_unique:
  fixes a b :: real
  assumes "a ≠ 0" "b ≠ 0"
    and "a^2 + a*a + b = 0"
    and "b^2 + a*b + b = 0"
  shows "(a, b) = (1, -2)"
  sorry

end