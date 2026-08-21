import Mathlib.Data.Nat.Prime
import Mathlib.Data.Rat.Basic
import Mathlib.Data.Int.Basic

theorem odd_prime_harmonic_sum_num_divisible
  (p : ℕ) (hp : Nat.Prime p) (hp_odd : p ≠ 2) :
  let S := (Finset.range (p)).filter (fun n => n ≠ 0)
  let sum := (S.sum (fun k => (1 : ℚ) / k))
  ∃ (a b : ℤ), sum = a / b ∧ Int.gcd a b = 1 ∧ ↑p ∣ a :=
sorry
