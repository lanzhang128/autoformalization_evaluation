theory isabelle_121
imports Main
begin

definition f :: "real ⇒ real" where
  "f x = (if x < -5 then x^2 + 9 else 3*x - 8)"

lemma sum_of_all_x:
  "sum (set (filter (λx. f x = 10) [-sqrt 1 - 5, sqrt 1 - 5, (10 + 8) / 3])) = 6"
  sorry

end