import Mathlib
open Nat

def a : ℕ → ℕ
| 0     => 1
| (n+1) => (∏ k in range n, a (k+1)) + 4

theorem a_n_sub_sqrt_a_n1_eq_two (n : ℕ) (hn : 0 < n) : a n - Nat.sqrt (a (n+1)) = 2 :=
sorry
