import Mathlib.Data.Real.Basic

theorem max_value_abs_sum_eq_two :
  (∀ x y : ℝ, |x + y| + |x - y| = 2 → x^2 - 6*x + y^2 ≤ 8) ∧
  (∃ x y : ℝ, |x + y| + |x - y| = 2 ∧ x^2 - 6*x + y^2 = 8) :=
sorry
