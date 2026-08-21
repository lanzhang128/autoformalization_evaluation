theory isabelle_3
imports Main
begin
theorem min_value_frac_sin:
  "let f = (\<lambda>x::real. (9 * x^2 * (sin x)^2 + 4) / (x * sin x)) in
    (Inf (f ` {x. 0 < x \<and> x < pi}) = 12)"
  sorry

end