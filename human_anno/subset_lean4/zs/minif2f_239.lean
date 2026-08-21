import Mathlib.Data.Nat.Prime
import Mathlib.Data.ZMod.Basic

theorem prime_dvd_iff_sq_congr_zero (p n : ℕ) (hp : Nat.Prime p) :
  p ∣ n ↔ n^2 ≡ 0 [MOD p] :=
by
  sorry
