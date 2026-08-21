import Mathlib.Data.Nat.Basic
import Mathlib.Data.Finset
import Mathlib.Data.Real.Basic

theorem injective_sum_inequality
  (f : ℕ → ℕ) (hf : Function.Injective f) :
  ∀ n : ℕ, 0 < n →
    (∑ k in Finset.range n.succ \ {0}, (f k : ℝ) * (k : ℝ)⁻²)
    ≥ (∑ k in Finset.range n.succ \ {0}, (k : ℝ)⁻¹) :=
sorry
