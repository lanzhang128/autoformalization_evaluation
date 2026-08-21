import Mathlib.Topology.MetricSpace.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Topology.UniformSpace.UniformConvergence

open Set

theorem exists_uc_not_bdd_on_bdd_set (E : Set ℝ) (hE : BddAbove E ∧ BddBelow E) :
  ∃ f : ℝ → ℝ, UniformContinuous f ∧ ¬ BddAbove (f '' E) :=
sorry
