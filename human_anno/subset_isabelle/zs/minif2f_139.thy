theory isabelle_139
imports Main
begin
theorem largest_c_quadratic_real_root:
  "let c = (25::real) / 8 in
    (∀x. 2*x^2 + 5*x + c = 0 ⟶ (∃x::real. 2*x^2 + 5*x + c = 0)) ∧
    (∀c'. c' > c ⟶ (∀x::real. 2*x^2 + 5*x + c' ≠ 0))"
  sorry

end