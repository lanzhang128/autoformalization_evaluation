import Mathlib.Data.Nat.Gcd
import Mathlib.Data.ZMod.Basic

theorem remainder_of_3_pow_n_mod_8_eq_1 :
  let n := Nat.card { m : ℕ | 1 ≤ m ∧ m ≤ 8 ∧ Nat.gcd m 8 = 1 } in
  3 ^ n % 8 = 1 :=
sorry
