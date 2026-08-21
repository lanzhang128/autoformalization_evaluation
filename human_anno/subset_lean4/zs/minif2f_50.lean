import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Basic

open Finset

def f (x : ℝ) : ℝ := (range 119).sum (λ k => |(k + 1 : ℝ) * x - 1|)

theorem minimum_value_of_f : (∀ x : ℝ, f x ≥ 49) ∧ (∃ x₀ : ℝ, f x₀ = 49) :=
sorry
