import Mathlib.Data.Nat.Basic
import Mathlib.Data.Finset
import Mathlib.Tactic

theorem num_distinct_non_equilateral_triangles_arith_seq_perimeter_60 :
  (Finset.card
    { (a, b, c) : ℕ × ℕ × ℕ |
      a < b ∧ b < c ∧
      a + b + c = 60 ∧
      (b - a = c - b) ∧
      a ≠ b ∨ b ≠ c ∨ a ≠ c
    }) = 9 :=
sorry
