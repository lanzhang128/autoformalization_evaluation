theory isabelle_120
imports Main
begin

lemma count_non_equilateral_triangles_arith_seq:
  "card { (a, b, c) :: nat × nat × nat.
      a < b ∧ b < c ∧
      a + b + c = 60 ∧
      (∃d::nat. d > 0 ∧ b = a + d ∧ c = a + 2*d) ∧
      ¬ (a = b ∨ b = c ∨ a = c) ∧
      a + b > c ∧ a + c > b ∧ b + c > a
    } = 9"
  sorry

end