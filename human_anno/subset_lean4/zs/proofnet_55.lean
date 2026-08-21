import Mathlib.Data.Polynomial.Basic
import Mathlib.Data.Polynomial.Cyclotomic
import Mathlib.FieldTheory.Minpoly
import Mathlib.RingTheory.Polynomial.Cyclotomic

open Polynomial

theorem irreducible_sum_x_pow_prime (p : ℕ) (hp : Nat.Prime p) :
  Irreducible (∑ i in Finset.range p, (1 : ℚ) * X ^ i) :=
sorry
