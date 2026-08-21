import Mathlib.Data.Nat.Prime
import Mathlib.Tactic

theorem sum_of_factors_sqrt_196_eq_24 :
  let n := Nat.sqrt 196
  ∑ d in (Finset.filter (λ d => n % d = 0) (Finset.range (n+1))), d = 24 :=
by
  sorry
