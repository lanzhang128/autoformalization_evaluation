import Mathlib.Data.Real.Basic
import Mathlib.Analysis.NormedSpace.EuclideanDist

open Real

variable {k : Type*} [Fintype k] [DecidableEq k] [NormedAddCommGroup (k → ℝ)] [InnerProductSpace ℝ (k → ℝ)]

theorem exists_c_r_eq_sphere
  (a b : k → ℝ) :
  ∃ (c : k → ℝ) (r : ℝ), 0 < r ∧
    (∀ x : k → ℝ, ‖x - a‖ = 2 * ‖x - b‖ ↔ ‖x - c‖ = r)
    ∧ 3 • c = 4 • b - a
    ∧ 3 * r = 2 * ‖b - a‖ :=
sorry
