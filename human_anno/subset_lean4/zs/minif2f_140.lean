import Mathlib.Data.Real.Basic
import Mathlib.Data.Int.Basic

def f (x : ℝ) : ℝ :=
  if Rational x then |Int.floor x| else (Int.ceil x) ^ 2

theorem sum_f_values :
  f (Real.cbrt (-8)) + f (-Real.pi) + f (Real.sqrt 50) + f (9/2) = 79 :=
sorry
