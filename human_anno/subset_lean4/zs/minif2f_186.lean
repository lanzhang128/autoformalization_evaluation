import Mathlib.Data.Nat.Gcd

theorem gcd_n_plus_7_2n_plus_1_max (n : ℕ) (hn : 0 < n) :
  ∃ d : ℕ, d = Nat.gcd (n + 7) (2 * n + 1) ∧ ∀ m : ℕ, (∃ k : ℕ, m = Nat.gcd (k + 7) (2 * k + 1) ∧ 0 < k) → m ≤ 13 ∧ (∃ n₀ : ℕ, 0 < n₀ ∧ Nat.gcd (n₀ + 7) (2 * n₀ + 1) = 13) :=
sorry
