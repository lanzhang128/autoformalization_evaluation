import Mathlib.Data.Real.Basic

theorem possible_values_S :
  let S (a b c d : ℝ) := a / (a + b + d) + b / (a + b + c) + c / (b + c + d) + d / (a + c + d)
  in ∀ (a b c d : ℝ), 0 < a → 0 < b → 0 < c → 0 < d →
    ∃ (I : Set ℝ), S a b c d ∈ I ∧
      (∀ (a b c d : ℝ), 0 < a → 0 < b → 0 < c → 0 < d → S a b c d ∈ I) ∧
      (∀ x, x ∈ I → ∃ (a b c d : ℝ), 0 < a ∧ 0 < b ∧ 0 < c ∧ 0 < d ∧ S a b c d = x) :=
sorry
