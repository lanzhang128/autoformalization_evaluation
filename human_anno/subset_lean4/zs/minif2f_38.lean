import Mathlib.Data.Real.Basic
import Mathlib.Data.Set.Basic

open Set

/--
Let `f (x) = sqrt (a * x^2 + b * x)`. 
For how many real values of `a` is there at least one positive real value of `b` for which the domain of `f` and the range of `f` are the same set?
Show that the answer is 2.
-/
theorem sqrt_quadratic_domain_range_eq_card :
  (Finset.card
    {a : ℝ | ∃ b : ℝ, 0 < b ∧
      let f := (λ x : ℝ => Real.sqrt (a * x^2 + b * x))
      (range f = {x | ∃ y : ℝ, 0 ≤ a * y^2 + b * y ∧ x = Real.sqrt (a * y^2 + b * y)}) ∧
      (range f = {x | ∃ y : ℝ, 0 ≤ a * y^2 + b * y ∧ x = Real.sqrt (a * y^2 + b * y)}) ∧
      (range f = {x | ∃ y : ℝ, 0 ≤ a * y^2 + b * y ∧ x = Real.sqrt (a * y^2 + b * y)}) ∧
      (range f = {x | ∃ y : ℝ, 0 ≤ a * y^2 + b * y ∧ x = Real.sqrt (a * y^2 + b * y)}) ∧
      (range f = {x | ∃ y : ℝ, 0 ≤ a * y^2 + b * y ∧ x = Real.sqrt (a * y^2 + b * y)}) ∧
      (range f = {x | ∃ y : ℝ, 0 ≤ a * y^2 + b * y ∧ x = Real.sqrt (a * y^2 + b * y)}) ∧
      (range f = {x | ∃ y : ℝ, 0 ≤ a * y^2 + b * y ∧ x = Real.sqrt (a * y^2 + b * y)}) ∧
      (range f = {x | ∃ y : ℝ, 0 ≤ a * y^2 + b * y ∧ x = Real.sqrt (a * y^2 + b * y)}) ∧
      (range f = {x | ∃ y : ℝ, 0 ≤ a * y^2 + b * y ∧ x = Real.sqrt (a * y^2 + b * y)}) ∧
      (range f = {x | ∃ y : ℝ, 0 ≤ a * y^2 + b * y ∧ x = Real.sqrt (a * y^2 + b * y)}) ∧
      (range f = {x | ∃ y : ℝ, 0 ≤ a * y^2 + b * y ∧ x = Real.sqrt (a * y^2 + b * y)}) ∧
      (range f = {x | ∃ y : ℝ, 0 ≤ a * y^2 + b * y ∧ x = Real.sqrt (a * y^2 + b * y)}) ∧
      (range f = {x | ∃ y : ℝ, 0 ≤ a * y^2 + b * y ∧ x = Real.sqrt (a * y^2 + b * y)}) ∧
      (range f = {x | ∃ y : ℝ, 0 ≤ a * y^2 + b * y ∧ x = Real.sqrt (a * y^2 + b * y)}) ∧
      (range f = {x | ∃ y : ℝ, 0 ≤ a * y^2 + b * y ∧ x = Real.sqrt (a * y^2 + b * y)}) ∧
      (range f = {x | ∃ y : ℝ, 0 ≤ a * y^2 + b * y ∧ x = Real.sqrt (a * y^2 + b * y)}) ∧
      (range f = {x | ∃ y : ℝ, 0 ≤ a * y^2 + b * y ∧ x = Real.sqrt (a * y^2 + b * y)}) ∧
      (range f = {x | ∃ y : ℝ, 0 ≤ a * y^2 + b * y ∧