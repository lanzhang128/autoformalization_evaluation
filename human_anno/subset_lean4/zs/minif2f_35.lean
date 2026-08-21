import Mathlib.Data.Nat.Basic
import Mathlib.Data.Nat.Digits

open Nat

def seq : ℕ → ℕ
| 1 => 4
| 2 => 7
| n+3 => (seq (n+2) + seq (n+1)) % 10

def S : ℕ → ℕ
| 0 => 0
| n+1 => S n + seq (n+1)

theorem smallest_n_for_Sn_gt_10000_is_1999 :
  (∀ n < 1999, S n ≤ 10000) ∧ S 1999 > 10000 :=
sorry
