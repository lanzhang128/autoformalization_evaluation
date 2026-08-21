import Mathlib
theorem sixth_term_of_geometric_sequence :
  let a₁ := (27 : ℚ) / 125
  let r := ((9 : ℚ) / 25) / ((27 : ℚ) / 125)
  let a₆ := a₁ * r ^ 5
  a₆ = 25 / 9 :=
sorry
