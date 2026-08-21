import Mathlib.Data.Nat.Basic

theorem num_solutions_4n_eq_2_mod_6 : 
  (Finset.card { n : ℕ | 0 < n ∧ n < 60 ∧ 4 * n ≡ 2 [MOD 6] }) = 20 :=
sorry
