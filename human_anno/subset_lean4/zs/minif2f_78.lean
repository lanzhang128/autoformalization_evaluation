import Mathlib.Data.Real.Basic

theorem hungary_system_conditions (a b : ℝ) :
  (∃ x y z : ℝ, x ≠ y ∧ y ≠ z ∧ z ≠ x ∧ 0 < x ∧ 0 < y ∧ 0 < z ∧
    x + y + z = a ∧ x^2 + y^2 + z^2 = b^2 ∧ x * y = z^2)
  ↔
  -- conditions on a and b to be filled
  sorry
