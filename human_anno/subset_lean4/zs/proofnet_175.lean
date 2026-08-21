import Mathlib
theorem ramanujan_number :
  ∀ n : ℕ, (∃ (a b c d : ℕ), a ≠ b ∧ c ≠ d ∧ a ≠ c ∧ a ≠ d ∧ b ≠ c ∧ b ≠ d ∧
    n = a^3 + b^3 ∧ n = c^3 + d^3) →
    1729 ≤ n :=
sorry
