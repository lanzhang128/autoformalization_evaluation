theory isabelle_89
imports Main
begin

lemma injective_sum_inequality:
  fixes f :: "nat ⇒ nat"
  assumes "inj_on f {1..n}" "∀k∈{1..n}. f k ∈ {1..n}"
  shows "∑ k = 1..n. (f k) / (k^2) ≥ ∑ k = 1..n. 1 / k"
  sorry

end