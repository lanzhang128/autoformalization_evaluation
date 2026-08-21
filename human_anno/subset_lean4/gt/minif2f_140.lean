import Mathlib

open BigOperators Real Nat Topology

-- Error: irrational
-- theorem mathd_algebra_282
--   (f : ℝ → ℝ)
--   (h₀ : ∀ x, (¬ irrational x) → f x = abs (Int.floor x))
--   (h₁ : ∀ x, (irrational x) → f x = (Int.ceil x)^2) :
--   f (8^(1/3)) + f (-Real.pi) + f (Real.sqrt 50) + f (9/2) = 79 := sorry