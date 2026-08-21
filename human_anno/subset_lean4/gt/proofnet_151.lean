import Mathlib

open Filter Set TopologicalSpace
open scoped Topology

theorem exercise_24_2 {f : (Metric.sphere 0 1 : Set ℝ) → ℝ}
  (hf : Continuous f) : ∃ x, f x = f (-x) :=sorry