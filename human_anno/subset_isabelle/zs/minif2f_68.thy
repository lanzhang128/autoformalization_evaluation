theory isabelle_68
imports Complex_Main
begin

lemma geometric_sequence_first_term:
  fixes a r :: real
  assumes "a * r = 2" and "a * r^3 = 6"
  shows "a = - (2 * sqrt 3) / 3"
proof -
  have "a * r^3 = (a * r) * r^2" by (simp add: power3_eq_cube)
  with assms have "6 = 2 * r^2" by simp
  hence "r^2 = 3" by simp
  hence "r = sqrt 3 ∨ r = - sqrt 3" by simp
  from assms(1) have "a = 2 / r" by (simp add: field_simps)
  with ‹r = sqrt 3 ∨ r = - sqrt 3› have "a = 2 / sqrt 3 ∨ a = 2 / - sqrt 3" by auto
  hence "a = 2 / sqrt 3 ∨ a = -2 / sqrt 3" by simp
  hence "a = (2 * sqrt 3) / (sqrt 3 * sqrt 3) ∨ a = (-2 * sqrt 3) / (sqrt 3 * sqrt 3)" 
    by (simp add: divide_divide_eq_left)
  hence "a = (2 * sqrt 3) / 3 ∨ a = (-2 * sqrt 3) / 3" by (simp add: real_sqrt_pow2)
  thus ?thesis by simp
qed

end