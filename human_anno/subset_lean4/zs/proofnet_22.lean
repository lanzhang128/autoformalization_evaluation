import Mathlib.Data.Real.Basic
import Mathlib.Data.Real.Sequence
import Mathlib.Topology.Algebra.Order.MonotoneContinuity

open Filter

theorem summable_series_mul_monotone_bounded
  {a b : ℕ → ℝ}
  (ha : Summable a)
  (hb_mono : Monotone b ∨ Antitone b)
  (hb_bdd : BddAbove (Set.range b) ∧ BddBelow (Set.range b)) :
  Summable (λ n => a n * b n) :=
sorry
