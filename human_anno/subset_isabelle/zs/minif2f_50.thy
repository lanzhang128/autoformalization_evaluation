theory isabelle_50
imports Complex_Main
begin

definition f :: "real ⇒ real" where
  "f x = (∑ k = 1..119. abs (real k * x - 1))"

lemma minimum_value_f_is_49:
  "∃x. f x = 49 ∧ (∀y. f y ≥ 49)"
  sorry

end