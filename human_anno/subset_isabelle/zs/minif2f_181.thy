theory isabelle_181
imports Main "HOL-Number_Theory.Number_Theory"
begin

lemma average_two_smallest_solutions:
  let ?S = "{u::nat. 14 * u ≡ 46 (mod 100) ∧ u > 0}" in
  let ?u1 = (LEAST u. u ∈ ?S) in
  let ?u2 = (LEAST u. u ∈ ?S ∧ u > ?u1) in
  ((?u1 + ?u2) div 2 = 64)
sorry

end