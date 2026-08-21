import Mathlib.Data.Nat.Digits

theorem tens_digit_sum_11_powers :
  Nat.digit 10 1 (Finset.sum (Finset.range 9) (λ k => 11^(k+1))) = 5 :=
sorry
