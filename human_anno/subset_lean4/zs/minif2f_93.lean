import Mathlib.Data.Nat.Prime
import Mathlib.Data.Real.Sqrt

theorem prime_quadratic_extension
  (n : ℕ) (hn : n ≥ 2)
  (h : ∀ k : ℕ, 0 ≤ k ∧ k ≤ Nat.floor (Real.sqrt (n/3 : ℝ)) → Nat.Prime (k^2 + k + n)) :
  ∀ k : ℕ, 0 ≤ k ∧ k ≤ n - 2 → Nat.Prime (k^2 + k + n) :=
sorry
