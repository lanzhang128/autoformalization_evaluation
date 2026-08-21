import Mathlib.Data.Int.Basic
import Mathlib.Data.Nat.Prime
import Mathlib.NumberTheory.SumOfTwoSquares

theorem infinitely_many_consecutive_sum_of_two_squares :
  ∃ᶠ n : ℤ in Filter.atTop, 
    (∃ a b : ℤ, n = a^2 + b^2) ∧ 
    (∃ c d : ℤ, n + 1 = c^2 + d^2) ∧ 
    (∃ e f : ℤ, n + 2 = e^2 + f^2) :=
sorry
