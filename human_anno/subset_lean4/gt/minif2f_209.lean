import Mathlib

open BigOperators Real Nat Topology

theorem mathd_numbertheory_35
  (S : Finset ℕ)
  (h₀ : ∀ (n : ℕ), n ∣ (Nat.sqrt 196)) :
  ∑ k in S, k = 24 := sorry